"""Interface language: English source text in, the chosen language out.

``tr("Sorting to slot {slot}…", slot=4)`` looks the English text up in the
active language's table and formats the result. English is the key, so English
mode needs no table and a missing entry simply shows English — never a blank,
never an exception.

**Look up where text is shown, not where it is defined.** UI modules are
imported before the settings are loaded, so a module-level constant stays
English and the widget that shows it calls ``tr(CONSTANT)``.

**Only display text goes through here.** Page and section names used as keys,
combo item data, headstamps, model and template names, serial commands and log
lines keep their stored value; where one string did both jobs, the widget
carries the key as item data or a dict key beside the translated text.

``known`` translates a finished English message written outside ``ui/`` (the
run controller's status lines, a repository's refusal) by matching it against
``EXTERNAL_TEMPLATES``. Anything unrecognised passes through unchanged.

Translated text remembers its English original (``source_text``), so the log
file stays English whatever language the operator reads.

The language is chosen in Settings → Language, stored under
``SETTING_LANGUAGE`` and read once, when the main window is built.
"""

from __future__ import annotations

import re
import string
from functools import lru_cache
from typing import Any

from PySide6.QtCore import QCoreApplication, QLibraryInfo, QTranslator

from .translations_zh import ZH_CN

ENGLISH = "en"
CHINESE = "zh_CN"
DEFAULT_LANGUAGE = ENGLISH
SETTING_LANGUAGE = "ui.language"

# (stored code, the language's own name). Never translated: a reader looks for
# their own language in their own language.
LANGUAGES = ((ENGLISH, "English"), (CHINESE, "简体中文"))

_TABLES: dict[str, dict[str, str]] = {CHINESE: ZH_CN}

# English messages composed outside ui/ (or on a page that is not translated
# itself) that reach the operator through the status bar or a dialog. Written
# as templates; ``known`` matches a finished message against them. The tests
# check each one still exists in the code that writes it.
EXTERNAL_TEMPLATES = (
    # control/run_controller.py
    "Feeding…",
    "Feeding (slot {slot_to_send})…",
    "Priming feed (slot {prime_slot})…",
    "Capturing & cropping…",
    "Classifying…",
    "Sorting to slot {slot}…",
    "Flushing to slot {slot}…",
    "Feeder empty — cancelling the pending feed…",
    "Brass arrived — resuming.",
    "Out of brass — flushing the wheel (slot {slot})…",
    "Out of brass — {flushed} in-flight case(s) flushed to their slots.",
    "Out of brass — waiting for brass. The run resumes when a case reaches the feed sensor.",
    "Stopped mid-flush — cases may remain in the wheel.",
    "Brass still flowing — resuming the run.",
    "Brass detected — feeding it to the camera…",
    "Brass detected — resuming the run.",
    "Serial disconnected",
    "link lost",
    "Feed timeout",
    "Initial feed timeout",
    "Sort timeout",
    "Flush failed",
    "Camera capture failed",
    "Board error",
    "Board error: {detail}",
    "Board error while cancelling the pending feed",
    "The board stopped answering while waiting for brass",
    "Feeder is empty but the camera still reports a case, so the end-of-brass flush cannot finish. "
    "Check the case brightness floor in Settings → Image Processing; cases may remain in the wheel.",
    # serial/note lines, shown in the serial monitor (ui/app.py)
    "probing {port} @ {baud}…",
    "{port} did not handshake",
    "disconnected — {detail}",
    "disconnected — link lost",
    "skipping (Bluetooth/pseudo, connect manually from Settings → Serial): {ports}",
    # data/config.py and data/repository.py
    "Enter a name for the template.",
    "A template named “{name}” already exists.",
    "A model needs at least one sorting template.",
    "Cannot delete the last model in a cartridge. Add another model first.",
    "Cannot delete the active model. Activate another model first.",
    # ml/classifier.py
    "“{name}” has no trained model file yet.\n\nExpected it in:\n{folder}\n\n"
    "Train the model on the Train tab, or — if it came from the Community tab — re-download it, "
    "since an images-only share carries no model file.\n\n"
    "Sorting is stopped rather than falling back to the AI Config server — switch to “Use AI Config” "
    "on the Models tab if that's what you want.",
    "“{name}” points at a trained model file that isn't there:\n\n{path}\n\n"
    "This usually means the data folder was moved or renamed. Put it back, re-download the model, or re-train it.\n\n"
    "Sorting is stopped rather than falling back to the AI Config server — switch to “Use AI Config” "
    "on the Models tab if that's what you want.",
    "“{name}” has no trained model file — train it or re-download it before sorting.",
    "“{name}”: trained model file is missing — {path}",
    "“{name}” was trained with PyTorch {required}, and this machine has {have}.\n\n"
    "PyTorch reads a checkpoint written by its own version or an older one, never a newer one, "
    "so this model cannot be loaded until PyTorch is updated.\n\n"
    "Update it from the PyTorch prompt the app shows when a local model needs it, or switch to a different "
    "model on the Models page.",
    "“{name}” was not trained on this machine, and PyTorch {have} is below the {floor} needed to load it "
    "safely — update PyTorch first.",
    # ui/ai_page.py and ui/community_page.py status lines
    "AI settings saved.",
    "AI settings saved to “{name}”.",
    "That model no longer exists — nothing saved.",
    "'{name}' → slot {value}.",
    "'{name}' unassigned.",
    "Could not add '{name}'.",
    "Added '{name}'.",
    "'{new}' already exists.",
    "Could not rename '{old}'.",
    "Renamed '{old}' to '{new}'.",
    "Removed '{name}'.",
    "Cleared all headstamps.",
    "Loading headstamps from server…",
    "Loaded {added} new headstamp(s) from server.",
    "Capturing & classifying…",
    "No camera frame available — check Settings → Camera.",
    "Signed in to the community.",
    "Signed out.",
)

_language = DEFAULT_LANGUAGE
_qt_translator: QTranslator | None = None


class Translated(str):
    """Translated display text that still knows the English it came from."""

    source: str

    def __new__(cls, text: str, source: str) -> Translated:
        self = super().__new__(cls, text)
        self.source = source
        return self


def source_text(text: str) -> str:
    """The English original of translated text; any other string unchanged."""
    return text.source if isinstance(text, Translated) else text


def normalize_language(value: Any) -> str:
    """A stored setting as a language code; anything unrecognised is English."""
    return value if isinstance(value, str) and value in dict(LANGUAGES) else DEFAULT_LANGUAGE


def language() -> str:
    return _language


def set_language(value: Any) -> str:
    """Make ``value`` the language everything built from now on is shown in."""
    global _language
    _language = normalize_language(value)
    _install_qt_translation(_language)
    return _language


def _install_qt_translation(code: str) -> None:
    """Qt's own text — Yes/Cancel/Close, a text field's context menu."""
    global _qt_translator
    app = QCoreApplication.instance()
    if app is None:
        return
    if _qt_translator is not None:
        app.removeTranslator(_qt_translator)
        _qt_translator = None
    if code == ENGLISH:
        return
    translator = QTranslator(app)
    if translator.load(f"qtbase_{code}", QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath)):
        app.installTranslator(translator)
        _qt_translator = translator


def tr(text: str, /, **values: Any) -> str:
    """``text`` in the active language, then its ``{placeholders}`` filled in."""
    table = _TABLES.get(_language)
    if table is None:
        return text.format(**values) if values else text
    template = table.get(text) or text
    source = text.format(**{key: _source_value(value) for key, value in values.items()}) if values else text
    if template is text:
        # No translation. The values may still be translated text themselves.
        return Translated(text.format(**values) if values else text, source)
    try:
        return Translated(template.format(**values) if values else template, source)
    except (KeyError, IndexError, ValueError):
        return Translated(text.format(**values), source)


def _source_value(value: Any) -> Any:
    return source_text(value) if isinstance(value, str) else value


@lru_cache(maxsize=1)
def _external_patterns() -> tuple[tuple[re.Pattern[str], str], ...]:
    """The templates as patterns, the most literal text first so the closest wins."""
    compiled = []
    for template in EXTERNAL_TEMPLATES:
        pattern, literal = "", 0
        for text, field, _spec, _conversion in string.Formatter().parse(template):
            pattern += re.escape(text)
            literal += len(text)
            if field is not None:
                pattern += f"(?P<{field}>.+)"
        compiled.append((literal, re.compile(pattern, re.DOTALL), template))
    compiled.sort(key=lambda entry: -entry[0])
    return tuple((pattern, template) for _literal, pattern, template in compiled)


def known(text: str) -> str:
    """Translate a finished English message from outside ``ui/``, if it is a known one."""
    if _language not in _TABLES or isinstance(text, Translated):
        return text
    for pattern, template in _external_patterns():
        match = pattern.fullmatch(text)
        if match is not None:
            return tr(template, **match.groupdict())
    return text
