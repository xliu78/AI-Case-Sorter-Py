"""Settings -> Image Proc page: detection modes, primer mask, LED and previews.

Pipeline reference: ``sorter/hardware/image_proc.py``.

Every control persists to ``Config`` on change — no separate Save step — and
reprocesses the last-captured frame against it. The line-scan strategy stays
dormant and UI-hidden.

The reason this page listens on the bus: crop and primer
settings belong to the model (case diameter and primer size are cartridge
properties), and the model row has carried them since the WinForms port —
``Model.use_primer_mask``/``hide_primer``/``primer_mask_size`` and
``Model.image_processing``. Nothing read them — the UI tuned the single global
``config.image_proc`` and switching models left it untouched. This page reads
and writes the active model's values, mirroring them into ``config.image_proc``,
which stays the live copy ``run_controller`` reads. See the ``ImageProcSection``
class docstring for how a pristine model row inherits the global.
"""

from __future__ import annotations

from typing import Any

import numpy as np
from PySide6.QtCore import QSignalBlocker, Qt, QTimer, Signal
from PySide6.QtGui import QMouseEvent, QPixmap, QResizeEvent
from PySide6.QtWidgets import (
    QComboBox,
    QDoubleSpinBox,
    QFormLayout,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSizePolicy,
    QSlider,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from ..data.models import DEFAULT_DETECTION_REGION, ImageProcessingConfig, Model
from ..data.repository import ModelRepo
from ..hardware.image_proc import (
    CASE_MIN_DISC_BRIGHTNESS,
    apply_primer_mask,
    crop_headstamp_with_detection,
    detection_strategy,
    disc_brightness,
    overlay_detection,
    region_from_pixels,
    region_to_pixels,
)
from .i18n import tr
from .message_log import ERROR

PRIMER_MODES: tuple[tuple[str, str], ...] = (
    ("None", "none"),
    ("Keep primer area only", "use"),
    ("Hide primer", "hide"),
)
DETECTION_MODES = (("Automatic", "hough"), ("Manual", "manual"), ("Hybrid", "hybrid"))
REGION_FIELDS = (("x", "X"), ("y", "Y"), ("radius", "Radius"))
LED_DEBOUNCE_MS = 500
LED_RECAPTURE_DELAY_MS = 200
MIN_PREVIEW_HEIGHT = 320

# A model row still holding these has never had the page's settings written to
# it, so it inherits whatever the global currently holds instead of resetting it.
_NEW_MODEL = Model()
_UNSET_PRIMER = (_NEW_MODEL.use_primer_mask, _NEW_MODEL.hide_primer, _NEW_MODEL.primer_mask_size)
_UNSET_HOUGH = dict(ImageProcessingConfig().hough)


def primer_mode_of(model: Model) -> str:
    """The page's tri-state primer mode from the model's two legacy booleans."""
    if model.use_primer_mask:
        return "use"
    return "hide" if model.hide_primer else "none"


def _write_primer_to(model: Model, mode: str, radius: int) -> None:
    model.use_primer_mask = mode == "use"
    model.hide_primer = mode == "hide"
    model.primer_mask_size = radius
    # The legacy booleans above are what the model editor and the WinForms
    # manifest read; image_processing is the same values in the newer shape.
    model.image_processing.primer_mode = mode
    model.image_processing.primer_radius = radius


class _FramePreview(QLabel):
    """Keep the source pixmap for resizing and translate clicks to source pixels."""

    source_clicked = Signal(int, int)

    def __init__(self, parent: QWidget) -> None:
        super().__init__(tr("No frame"), parent)
        self._source = QPixmap()
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)
        self.setMinimumSize(1, 1)
        self.setStyleSheet("background-color: #000000; color: #808080;")

    def set_source(self, pixmap: QPixmap) -> None:
        self._source = pixmap
        self._rescale()

    def resizeEvent(self, event: QResizeEvent) -> None:
        super().resizeEvent(event)
        self._rescale()

    def _rescale(self) -> None:
        if not self._source.isNull():
            self.setPixmap(
                self._source.scaled(
                    self.contentsRect().size(),
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
            )

    def mousePressEvent(self, event: QMouseEvent) -> None:
        shown = self.pixmap()
        if event.button() == Qt.MouseButton.LeftButton and not shown.isNull():
            rect = self.contentsRect()
            x = event.position().x() - rect.x() - (rect.width() - shown.width()) // 2
            y = event.position().y() - rect.y() - (rect.height() - shown.height()) // 2
            if 0 <= x < shown.width() and 0 <= y < shown.height():
                self.source_clicked.emit(
                    int(x * self._source.width() / shown.width()),
                    int(y * self._source.height() / shown.height()),
                )
        super().mousePressEvent(event)


class ImageProcSection(QWidget):
    """Detection, primer and LED controls with a before/after preview.

    Crop and primer settings follow the active model. ``sync_from_active_model``
    is the one direction of travel: model row → ``config.image_proc`` → widgets,
    run on ``mode/changed``, on show (the model editor edits the same primer
    fields and posts nothing) and at construction. A model still holding the
    old Hough and primer defaults inherits the global tuning. Detection mode
    and region always come from the active model, with Automatic as the default.

    LED brightness is genuinely global — it is a board setting
    (``serial.init_settings.cameraledlevel``), not a model one.
    """

    def __init__(self, win: Any) -> None:
        super().__init__()
        self._win = win
        self._raw_frame: np.ndarray | None = None
        self._led_pending_value: int | None = None
        self._led_last_sent: int | None = None
        # Set while widgets are being loaded from config, so the change handlers
        # don't write what they just read back out again.
        self._syncing = False

        column = QVBoxLayout(self)
        column.setContentsMargins(0, 0, 0, 0)
        column.setSpacing(8)

        column.addLayout(self._build_detection_row())
        self.region_group = self._build_region_group()
        column.addWidget(self.region_group)
        column.addLayout(self._build_preview_row(), 1)
        column.addWidget(self._build_hough_group())
        column.addWidget(self._build_primer_group())
        column.addWidget(self._build_led_group())

        self._led_timer = QTimer(self)
        self._led_timer.setSingleShot(True)
        self._led_timer.timeout.connect(self._apply_led)

        win.bus.subscribe("mode/changed", lambda _payload: self.sync_from_active_model())
        self.sync_from_active_model()

    # ----- model scope -------------------------------------------------------

    def _active_model(self) -> Model | None:
        """The active model, re-read every time — never a snapshot to write back."""
        model_id = self._win.config.settings.get_active_model_id()
        if model_id is None:  # AI Config mode: the global settings are the scope
            return None
        return ModelRepo(self._win.config.db).get(model_id)

    def sync_from_active_model(self) -> None:
        """Load the active model's settings into the live config, then the widgets."""
        model = self._active_model()
        if model is not None:
            cfg = self._win.config.image_proc
            before = (
                cfg.get("primer_mode"),
                cfg.get("primer_radius"),
                cfg.get("case_min_brightness"),
                dict(cfg.get("hough") or {}),
                cfg.get("strategy"),
                cfg.get("region"),
            )
            if (model.use_primer_mask, model.hide_primer, model.primer_mask_size) != _UNSET_PRIMER:
                cfg["primer_mode"] = primer_mode_of(model)
                cfg["primer_radius"] = int(model.primer_mask_size)
            if model.image_processing.hough != _UNSET_HOUGH:
                cfg["hough"] = {**(cfg.get("hough") or {}), **model.image_processing.hough}
            if model.image_processing.case_min_brightness != ImageProcessingConfig().case_min_brightness:
                cfg["case_min_brightness"] = int(model.image_processing.case_min_brightness)
            cfg["strategy"] = detection_strategy({"strategy": model.image_processing.strategy})
            cfg["region"] = dict(model.image_processing.region)
            after = (
                cfg.get("primer_mode"),
                cfg.get("primer_radius"),
                cfg.get("case_min_brightness"),
                dict(cfg.get("hough") or {}),
                cfg.get("strategy"),
                cfg.get("region"),
            )
            if after != before:
                self._win.config.save()
        self.refresh_from_config()

    def refresh_from_config(self) -> None:
        """Re-read every control from ``config.image_proc`` without writing back."""
        cfg = self._win.config.image_proc
        hough = cfg.get("hough") or {}
        self._syncing = True
        try:
            self.strategy_combo.setCurrentIndex(self.strategy_combo.findData(detection_strategy(cfg)))
            self.dp_spin.setValue(float(hough.get("dp", 2.0)))
            self.min_dist_spin.setValue(int(hough.get("min_dist", 500)))
            self.param1_spin.setValue(int(hough.get("param1", 100)))
            self.param2_spin.setValue(int(hough.get("param2", 60)))
            self.min_radius_spin.setValue(int(hough.get("min_radius", 150)))
            self.max_radius_spin.setValue(int(hough.get("max_radius", 250)))
            self.case_floor_spin.setValue(int(cfg.get("case_min_brightness", CASE_MIN_DISC_BRIGHTNESS)))
            index = self.primer_mode_combo.findData(cfg.get("primer_mode", "hide"))
            self.primer_mode_combo.setCurrentIndex(index if index >= 0 else 2)
            self.primer_radius_spin.setValue(int(cfg.get("primer_radius", 135)))
        finally:
            self._syncing = False
        self._refresh_detection_controls()
        self._reprocess()

    def _store_on_active_model(self) -> None:
        """Mirror what the page just wrote to the config onto the active model."""
        model = self._active_model()
        if model is None:
            return
        cfg = self._win.config.image_proc
        _write_primer_to(model, str(cfg.get("primer_mode", "hide")), int(cfg.get("primer_radius", 135)))
        model.image_processing.strategy = str(cfg.get("strategy", "hough"))
        model.image_processing.region = dict(cfg.get("region") or DEFAULT_DETECTION_REGION)
        model.image_processing.hough = dict(cfg.get("hough") or {})
        model.image_processing.case_min_brightness = int(cfg.get("case_min_brightness", CASE_MIN_DISC_BRIGHTNESS))
        ModelRepo(self._win.config.db).update(model)

    def showEvent(self, event: Any) -> None:
        super().showEvent(event)
        self.raw_preview_label.setMinimumHeight(MIN_PREVIEW_HEIGHT)
        self.processed_preview_label.setMinimumHeight(MIN_PREVIEW_HEIGHT)
        self.sync_from_active_model()

    def hideEvent(self, event: Any) -> None:
        # QStackedWidget includes hidden pages in its minimum size. Release
        # this page's extra height so it doesn't enlarge the other activities.
        self.raw_preview_label.setMinimumHeight(1)
        self.processed_preview_label.setMinimumHeight(1)
        # Qt defers the hidden layout's size update. Refresh the size hints
        # now so the enclosing stack can release the height immediately.
        column = self.layout()
        assert column is not None
        column.activate()
        parent = self.parentWidget()
        if parent is not None and (layout := parent.layout()) is not None:
            layout.invalidate()
            parent.updateGeometry()
        super().hideEvent(event)

    # ----- detection mode and region ---------------------------------------

    def _build_detection_row(self) -> QHBoxLayout:
        row = QHBoxLayout()
        self.strategy_combo = QComboBox(self)
        for label, value in DETECTION_MODES:
            self.strategy_combo.addItem(tr(label), value)
        row.addWidget(QLabel(tr("Detection mode"), self))
        row.addWidget(self.strategy_combo)
        self.capture_button = QPushButton(tr("Capture"), self)
        self.capture_button.setObjectName("action")
        self.capture_button.clicked.connect(self.capture)
        row.addWidget(self.capture_button)
        row.addStretch(1)
        self.strategy_combo.currentIndexChanged.connect(self._on_strategy_changed)
        return row

    def _build_region_group(self) -> QGroupBox:
        box = QGroupBox(tr("Region (source pixels)"), self)
        row = QHBoxLayout(box)
        self.region_spins: dict[str, QSpinBox] = {}
        for key, caption in REGION_FIELDS:
            spin = QSpinBox(box)
            spin.setSingleStep(1)
            spin.setKeyboardTracking(False)
            label = QLabel(tr(caption), box)
            label.setBuddy(spin)
            row.addWidget(label)
            row.addWidget(spin)
            self.region_spins[key] = spin
            spin.valueChanged.connect(lambda _value, key=key: self._on_region_nudged(key))
        row.addStretch()
        return box

    def _refresh_detection_controls(self) -> None:
        strategy = self.strategy_combo.currentData()
        has_region = strategy != "hough"
        self.region_group.setVisible(has_region)
        self.region_group.setEnabled(self._raw_frame is not None)
        hint = tr("Click the raw preview to set the region centre.")
        self.region_group.setToolTip(hint)
        self.raw_preview_label.setToolTip(hint if has_region else "")
        self.raw_preview_label.setCursor(
            Qt.CursorShape.CrossCursor if has_region and self._raw_frame is not None else Qt.CursorShape.ArrowCursor
        )
        for widget in self._hough_controls:
            widget.setVisible(strategy != "manual")
        if self._raw_frame is None:
            return
        height, width = self._raw_frame.shape[:2]
        pixels = region_to_pixels(self._win.config.image_proc, width, height)
        limits = ((0, width - 1), (0, height - 1), (1, min(width, height)))
        for spin, value, (minimum, maximum) in zip(self.region_spins.values(), pixels, limits, strict=True):
            with QSignalBlocker(spin):
                spin.setRange(minimum, maximum)
                spin.setValue(value)

    def _on_strategy_changed(self, _index: int) -> None:
        if not self._syncing:
            self._win.config.image_proc["strategy"] = self.strategy_combo.currentData()
            self._refresh_detection_controls()
            self._save_processing()

    def _on_region_clicked(self, x: int, y: int) -> None:
        if self.strategy_combo.currentData() != "hough":
            self._write_region(x, y, self.region_spins["radius"].value(), keys=("x", "y"))

    def _on_region_nudged(self, key: str) -> None:
        self._write_region(
            self.region_spins["x"].value(),
            self.region_spins["y"].value(),
            self.region_spins["radius"].value(),
            keys=(key,),
        )

    def _write_region(self, x: int, y: int, radius: int, *, keys: tuple[str, ...]) -> None:
        if self._raw_frame is None:
            return
        height, width = self._raw_frame.shape[:2]
        cfg = self._win.config.image_proc
        normalized = region_from_pixels((x, y, radius), width, height)
        # Keep untouched coordinates at their stored precision after a resolution change.
        cfg["region"] = {**(cfg.get("region") or {}), **{key: normalized[key] for key in keys}}
        self._refresh_detection_controls()
        self._save_processing()

    def _save_processing(self) -> None:
        with self._win.config.db.transaction():
            self._win.config.save()
            self._store_on_active_model()
        self._reprocess()

    # ----- Hough group -----------------------------------------------------

    def _build_hough_group(self) -> QGroupBox:
        box = QGroupBox(tr("Configuration"), self)
        grid = QGridLayout(box)
        h = self._win.config.image_proc.get("hough", {})

        self.dp_spin = QDoubleSpinBox(box)
        self.dp_spin.setRange(1, 10)
        self.dp_spin.setSingleStep(0.5)
        self.dp_spin.setValue(float(h.get("dp", 2.0)))

        self.min_dist_spin = QSpinBox(box)
        self.min_dist_spin.setRange(1, 4000)
        self.min_dist_spin.setValue(int(h.get("min_dist", 500)))

        self.param1_spin = QSpinBox(box)
        self.param1_spin.setRange(1, 500)
        self.param1_spin.setValue(int(h.get("param1", 100)))

        self.param2_spin = QSpinBox(box)
        self.param2_spin.setRange(1, 500)
        self.param2_spin.setValue(int(h.get("param2", 60)))

        self.min_radius_spin = QSpinBox(box)
        self.min_radius_spin.setRange(1, 4000)
        self.min_radius_spin.setValue(int(h.get("min_radius", 150)))

        self.max_radius_spin = QSpinBox(box)
        self.max_radius_spin.setRange(1, 4000)
        self.max_radius_spin.setValue(int(h.get("max_radius", 250)))

        self.case_floor_spin = QSpinBox(box)
        self.case_floor_spin.setRange(0, 255)
        self.case_floor_spin.setValue(
            int(self._win.config.image_proc.get("case_min_brightness", CASE_MIN_DISC_BRIGHTNESS))
        )
        self.case_floor_spin.setToolTip(
            tr(
                "End-of-run empty-nest check: a disc darker than this does not\n"
                "count as a case. Capture the EMPTY nest, read its brightness in the\n"
                "status line, set this above it — then capture a case and confirm it\n"
                "reads clear of the floor."
            )
        )

        fields = (
            ("Accumulator scale (dp)", self.dp_spin),
            ("Min center separation (px)", self.min_dist_spin),
            ("Edge strength (param1)", self.param1_spin),
            ("Detection threshold (param2)", self.param2_spin),
            ("Min case radius (px)", self.min_radius_spin),
            ("Max case radius (px)", self.max_radius_spin),
            ("Case brightness floor", self.case_floor_spin),
        )
        self._hough_controls: list[QWidget] = []
        for idx, (label, widget) in enumerate(fields):
            caption = QLabel(tr(label), box)
            grid.addWidget(caption, idx // 3, (idx % 3) * 2)
            grid.addWidget(widget, idx // 3, (idx % 3) * 2 + 1)
            widget.valueChanged.connect(self._on_hough_changed)
            if widget is not self.case_floor_spin:
                self._hough_controls.extend((caption, widget))
        return box

    def _on_hough_changed(self, _value: Any = None) -> None:
        if self._syncing:
            return
        cfg = self._win.config.image_proc
        cfg["hough"] = {
            "dp": float(self.dp_spin.value()),
            "min_dist": int(self.min_dist_spin.value()),
            "param1": float(self.param1_spin.value()),
            "param2": float(self.param2_spin.value()),
            "min_radius": int(self.min_radius_spin.value()),
            "max_radius": int(self.max_radius_spin.value()),
        }
        cfg["case_min_brightness"] = int(self.case_floor_spin.value())
        self._save_processing()

    # ----- Primer group ------------------------------------------------------

    def _build_primer_group(self) -> QGroupBox:
        box = QGroupBox(tr("Primer mask"), self)
        row = QHBoxLayout(box)
        ip = self._win.config.image_proc

        self.primer_mode_combo = QComboBox(box)
        for label, value in PRIMER_MODES:
            self.primer_mode_combo.addItem(tr(label), value)
        saved_mode = ip.get("primer_mode", "hide")
        match = next((i for i, (_l, v) in enumerate(PRIMER_MODES) if v == saved_mode), 2)
        self.primer_mode_combo.setCurrentIndex(match)
        row.addWidget(self.primer_mode_combo)

        row.addWidget(QLabel(tr("Primer radius (px)"), box))
        self.primer_radius_spin = QSpinBox(box)
        self.primer_radius_spin.setRange(1, 240)
        self.primer_radius_spin.setValue(int(ip.get("primer_radius", 135)))
        row.addWidget(self.primer_radius_spin)
        row.addStretch(1)

        self.primer_mode_combo.currentIndexChanged.connect(self._on_primer_changed)
        self.primer_radius_spin.valueChanged.connect(self._on_primer_changed)
        return box

    def _on_primer_changed(self, _value: Any = None) -> None:
        if self._syncing:
            return
        cfg = self._win.config.image_proc
        cfg["primer_mode"] = self.primer_mode_combo.currentData()
        cfg["primer_radius"] = int(self.primer_radius_spin.value())
        self._save_processing()

    # ----- LED group -----------------------------------------------------------

    def _build_led_group(self) -> QGroupBox:
        box = QGroupBox(tr("Camera LED brightness"), self)
        column = QVBoxLayout(box)
        init_settings = self._win.config.serial.get("init_settings", {})
        initial = int(init_settings.get("cameraledlevel", 130))

        self.led_slider = QSlider(Qt.Orientation.Horizontal, box)
        self.led_slider.setRange(1, 255)
        self.led_slider.setValue(initial)
        column.addWidget(self.led_slider)

        row = QFormLayout()
        self.led_value_label = QLabel(str(initial), box)
        row.addRow(tr("Value"), self.led_value_label)
        column.addLayout(row)
        column.addWidget(QLabel(tr("(sends cameraledlevel:N once idle for {delay} ms)", delay=LED_DEBOUNCE_MS), box))

        self.led_slider.valueChanged.connect(self._on_led_changed)
        return box

    def _on_led_changed(self, value: int) -> None:
        self.led_value_label.setText(str(value))
        self._led_pending_value = int(value)
        self._led_timer.stop()
        self._led_timer.start(LED_DEBOUNCE_MS)

    def _apply_led(self) -> None:
        value = self._led_pending_value
        if value is None or value == self._led_last_sent:
            return
        self._led_last_sent = value
        # Persist immediately so a restart picks up the same brightness.
        init_settings = dict(self._win.config.serial.get("init_settings", {}))
        init_settings["cameraledlevel"] = value
        self._win.config.serial["init_settings"] = init_settings
        self._win.config.save()

        broker = self._win.broker
        if broker is None or not getattr(broker, "is_connected", False):
            self._win.set_status(tr("Camera LED level = {value} (saved; not connected).", value=value))
            return
        try:
            broker.send_command(f"cameraledlevel:{value}")
            self._win.set_status(tr("Camera LED level → {value}.", value=value))
            # Give the LED + camera a moment to settle, then show the new brightness.
            QTimer.singleShot(LED_RECAPTURE_DELAY_MS, self, self.capture)
        except Exception as exc:
            self._win.set_status(tr("LED send failed: {error}", error=exc), level=ERROR)

    # ----- preview ----------------------------------------------------------

    def _build_preview_row(self) -> QHBoxLayout:
        row = QHBoxLayout()
        self.raw_preview_label = _FramePreview(self)
        self.raw_preview_label.source_clicked.connect(self._on_region_clicked)
        row.addWidget(self.raw_preview_label, 1)
        arrow = QLabel("→", self)
        row.addWidget(arrow)
        self.processed_preview_label = _FramePreview(self)
        row.addWidget(self.processed_preview_label, 1)
        return row

    def capture(self) -> None:
        self._win.run_worker(
            self._win.camera.capture_frame,
            on_done=self._on_captured,
            on_error=self._on_capture_error,
        )

    def _on_captured(self, frame: np.ndarray | None) -> None:
        if frame is None:
            self._win.set_status(tr("No camera frame available."))
            return
        self._raw_frame = frame
        self._refresh_detection_controls()
        self._reprocess()

    def _on_capture_error(self, exc: Exception) -> None:
        self._win.set_status(tr("Capture failed: {error}", error=exc), level=ERROR)

    def _reprocess(self) -> None:
        """Re-run the pipeline against the last captured frame — no re-capture."""
        if self._raw_frame is None:
            return
        cfg = self._win.config.image_proc
        strategy = detection_strategy(cfg)
        height, width = self._raw_frame.shape[:2]
        region = region_to_pixels(cfg, width, height) if strategy != "hough" else None
        cropped, detection = crop_headstamp_with_detection(self._raw_frame, cfg)
        preview = overlay_detection(self._raw_frame, detection, region)
        disc = region if strategy == "manual" else detection
        if disc is None:
            message = (
                tr("No circle detected in the selected region. Cropping to the region.")
                if strategy == "hybrid"
                else tr("No circle detected within radius bounds.")
            )
            self._win.set_status(message)
        else:
            cx, cy, r = disc
            # The disc brightness is what the end-of-brass flush compares to
            # the case floor — showing it here is how the floor gets tuned.
            brightness = disc_brightness(self._raw_frame, disc)
            floor = int(cfg.get("case_min_brightness", CASE_MIN_DISC_BRIGHTNESS))
            self._win.set_status(
                tr(
                    "Manual region: r={r} px at ({x}, {y}). Disc brightness {brightness} (case floor {floor})."
                    if strategy == "manual"
                    else "Detected circle: r={r} px at ({x}, {y}). Disc brightness {brightness} (case floor {floor}).",
                    r=f"{r:.0f}",
                    x=f"{cx:.0f}",
                    y=f"{cy:.0f}",
                    brightness=f"{brightness:.0f}",
                    floor=floor,
                )
            )

        cropped = apply_primer_mask(cropped, cfg.get("primer_mode", "none"), int(cfg.get("primer_radius", 0)))
        self.raw_preview_label.set_source(QPixmap.fromImage(self._win.frame_to_image(preview)))
        self.processed_preview_label.set_source(QPixmap.fromImage(self._win.frame_to_image(cropped)))


def build_imageproc_section(win: Any) -> ImageProcSection:
    return ImageProcSection(win)
