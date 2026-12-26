"""Interface language: the lookup, the Chinese table, and the app running in Chinese."""

from __future__ import annotations

import ast
import logging
import string
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import pytest

from sorter.ui import i18n
from sorter.ui.i18n import CHINESE, ENGLISH, SETTING_LANGUAGE, known, set_language, source_text, tr
from sorter.ui.translations_zh import ZH_CN

from .conftest import seed_model

SOURCE_ROOT = Path(i18n.__file__).resolve().parents[1]
UI_ROOT = SOURCE_ROOT / "ui"


@pytest.fixture(autouse=True)
def _english_afterwards(qapp) -> Iterator[None]:
    """The language is process-wide: a Chinese one must not leak into other tests."""
    set_language(ENGLISH)
    yield
    set_language(ENGLISH)


@pytest.fixture
def chinese_window(window_factory, config):
    _store(config, CHINESE)
    return window_factory(config)


def _store(config: Any, value: Any) -> None:
    from sorter.data.repository import SettingsRepo

    SettingsRepo(config.db).set(SETTING_LANGUAGE, value)


def _stored(config: Any) -> Any:
    from sorter.data.repository import SettingsRepo

    return SettingsRepo(config.db).get(SETTING_LANGUAGE)


def _select_language(window: Any, code: str) -> None:
    window.language_combo.setCurrentIndex(window.language_combo.findData(code))


def _fields(template: str) -> set[str]:
    return {field for _text, field, _spec, _conv in string.Formatter().parse(template) if field is not None}


def _has_chinese(text: str) -> bool:
    return any("\u4e00" <= char <= "\u9fff" for char in text)


# ----- the lookup -----------------------------------------------------------


def test_english_returns_the_source_text_itself():
    assert tr("Save") == "Save"
    assert tr("Saved as {label}.", label="WIN") == "Saved as WIN."


def test_a_missing_entry_falls_back_to_formatted_english():
    set_language(CHINESE)
    assert tr("No such text") == "No such text"
    assert tr("No such text for {name}", name="WIN") == "No such text for WIN"


@pytest.mark.parametrize("entry", ["", "坏的 {other}", "坏的 {"])
def test_a_broken_entry_falls_back_to_english(monkeypatch, entry):
    monkeypatch.setitem(ZH_CN, "Hello {name}", entry)
    set_language(CHINESE)
    assert tr("Hello {name}", name="WIN") == "Hello WIN"


def test_braces_in_a_value_are_not_a_placeholder():
    set_language(CHINESE)
    assert "{x}" in tr("Saved as {label}.", label="{x}")


@pytest.mark.parametrize("value", [None, "", "fr", "zh", "ZH_CN", 3, True, [], {}, ["zh_CN"], {"zh_CN": 1}])
def test_a_bad_stored_value_means_english(value):
    assert set_language(value) == ENGLISH
    assert tr("Save") == "Save"


def test_known_translates_an_outside_message_and_passes_the_rest_through():
    assert known("Sorting to slot 4…") == "Sorting to slot 4…"
    set_language(CHINESE)
    assert known("Sorting to slot 4…") == "正在送往槽位 4…"
    assert known("something nobody wrote a template for") == "something nobody wrote a template for"


def test_translated_text_remembers_its_english():
    set_language(CHINESE)
    error = tr("Run error: {error}", error=known("Feed timeout"))
    assert _has_chinese(error)
    assert source_text(error) == "Run error: Feed timeout"
    assert source_text("plain") == "plain"


# ----- the table ------------------------------------------------------------


def _strings_in(path: Path) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return {node.value for node in ast.walk(tree) if isinstance(node, ast.Constant) and isinstance(node.value, str)}


def _literal_keys(node: ast.expr) -> list[str]:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [node.value]
    if isinstance(node, ast.IfExp):
        return _literal_keys(node.body) + _literal_keys(node.orelse)
    return []


def _tr_calls() -> Iterator[tuple[str, ast.Call]]:
    for path in sorted(UI_ROOT.glob("*.py")):
        if path.name == "i18n.py":
            continue
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "tr":
                yield path.name, node


def test_every_entry_keeps_the_placeholders_of_its_key():
    assert {key for key, value in ZH_CN.items() if _fields(key) != _fields(value)} == set()


def test_every_entry_keeps_a_trailing_ellipsis():
    """The message log takes a trailing … to mean "still in progress"."""
    assert [key for key, value in ZH_CN.items() if key.endswith("…") != value.endswith("…")] == []


def test_no_entry_is_blank():
    assert [key for key, value in ZH_CN.items() if not value.strip()] == []


def test_every_entry_is_used_by_the_source():
    used: set[str] = set()
    for path in SOURCE_ROOT.rglob("*.py"):
        if path.name != "translations_zh.py":
            used |= _strings_in(path)
    assert sorted(set(ZH_CN) - used) == []


def test_every_literal_the_ui_looks_up_has_an_entry():
    missing = [(name, key) for name, call in _tr_calls() for key in _literal_keys(call.args[0]) if key not in ZH_CN]
    assert missing == []


def test_every_constant_the_ui_looks_up_has_an_entry():
    """``tr(SOME_TEXT)``: the module's constant is what has to be in the table."""
    import importlib

    missing = []
    for name, call in _tr_calls():
        if isinstance(call.args[0], ast.Name):
            value = getattr(importlib.import_module(f"sorter.ui.{name[:-3]}"), call.args[0].id, None)
            if isinstance(value, str) and value not in ZH_CN:
                missing.append((name, call.args[0].id))
    assert missing == []


def test_every_lookup_passes_the_values_its_text_needs():
    wrong = []
    for name, call in _tr_calls():
        passed = {keyword.arg for keyword in call.keywords}
        for key in _literal_keys(call.args[0]):
            if _fields(key) != passed:
                wrong.append((name, key))
    assert wrong == []


def _template_pieces(path: Path) -> set[str]:
    """Every string in a file, with an f-string's values blanked to ``{}``."""
    pieces = set()
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if isinstance(node, ast.JoinedStr):
            pieces.add("".join(str(v.value) if isinstance(v, ast.Constant) else "{}" for v in node.values))
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            pieces.add(node.value)
    return pieces


# Assembled from more than one string in the source, so no single literal
# matches; test_checkpoint_problems_are_recognised and the serial ones below
# go through the code instead.
_ASSEMBLED = ("Sorting is stopped rather than", "PyTorch", "skipping (", "disconnected — link lost")


def test_every_outside_template_still_exists_in_the_code_that_writes_it():
    pieces: set[str] = set()
    for path in SOURCE_ROOT.rglob("*.py"):
        if path.name not in ("i18n.py", "translations_zh.py"):
            pieces |= _template_pieces(path)
    gone = []
    for template in i18n.EXTERNAL_TEMPLATES:
        assert template in ZH_CN
        if any(mark in template for mark in _ASSEMBLED):
            continue
        blanked = "".join(
            text + ("{}" if field is not None else "")
            for text, field, _spec, _conv in string.Formatter().parse(template)
        )
        if blanked not in pieces:
            gone.append(template)
    assert gone == []


def test_checkpoint_problems_are_recognised(config):
    from sorter.data.repository import ModelRepo
    from sorter.ml import classifier

    model_id = seed_model(config, {"WIN": 1}, name="Range brass")
    set_language(CHINESE)
    problem = classifier.checkpoint_problem(config.db)
    assert problem is not None
    assert _has_chinese(known(problem)) and "Range brass" in known(problem)

    model = ModelRepo(config.db).get(model_id)
    assert model is not None
    model.model_path = "/nowhere/model.pth"
    ModelRepo(config.db).update(model)
    problem = classifier.checkpoint_problem(config.db)
    assert problem is not None
    assert _has_chinese(known(problem)) and "/nowhere/model.pth" in known(problem)


# ----- choosing the language ------------------------------------------------


def test_a_new_and_an_existing_database_start_in_english(window):
    from sorter.ui.app import LANGUAGE_SECTION_TEXT

    assert i18n.language() == ENGLISH
    assert window.language_combo.currentData() == ENGLISH
    assert window.sidebar_buttons["Sort"].text() == "Sort"
    assert LANGUAGE_SECTION_TEXT in [window.settings_list.item(i).text() for i in range(window.settings_list.count())]


def test_the_choice_is_saved_and_applied_at_the_next_start(window_factory, config):
    window = window_factory(config)
    assert window.language_note.isHidden()
    _select_language(window, CHINESE)

    assert _stored(config) == CHINESE
    assert not window.language_note.isHidden()
    assert "next time you start" in window.language_note.text() and "下次启动" in window.language_note.text()
    # Nothing on screen, nor anything opened from now on, changes yet.
    assert window.sidebar_buttons["Sort"].text() == "Sort"
    assert tr("Save") == "Save"

    restarted = window_factory(config)
    assert restarted.sidebar_buttons["Sort"].text() == "分拣"
    assert restarted.language_combo.currentData() == CHINESE
    assert restarted.language_note.isHidden()

    _select_language(restarted, ENGLISH)
    assert not restarted.language_note.isHidden()
    assert window_factory(config).sidebar_buttons["Sort"].text() == "Sort"


def test_choosing_the_running_language_again_needs_no_restart(window):
    _select_language(window, CHINESE)
    _select_language(window, ENGLISH)
    assert window.language_note.isHidden()


@pytest.mark.parametrize("value", ["klingon", 7, ["zh_CN"], None])
def test_the_app_starts_in_english_on_a_damaged_setting(window_factory, config, value):
    _store(config, value)
    window = window_factory(config)
    assert i18n.language() == ENGLISH
    assert window.language_combo.currentData() == ENGLISH


def test_a_setting_that_is_not_even_json_means_english(window_factory, config):
    _store(config, CHINESE)
    with config.db.transaction() as conn:
        conn.execute("UPDATE settings SET value = '{broken' WHERE key = ?", (SETTING_LANGUAGE,))
    assert window_factory(config).sidebar_buttons["Sort"].text() == "Sort"


def test_the_option_is_labelled_in_both_languages_whichever_is_active(chinese_window):
    from sorter.ui.app import SETTINGS_SECTIONS

    row = SETTINGS_SECTIONS.index("Language")
    assert chinese_window.settings_list.item(row).text() == "Language / 语言"
    combo = chinese_window.language_combo
    assert [combo.itemText(i) for i in range(combo.count())] == ["English", "简体中文"]


def test_qts_own_buttons_follow_the_language(qapp):
    from PySide6.QtWidgets import QMessageBox

    buttons = QMessageBox.StandardButton
    kinds = (buttons.Yes, buttons.Cancel, buttons.Ok, buttons.Close)

    def texts() -> list[str]:
        box = QMessageBox()
        return [box.addButton(kind).text() for kind in kinds]

    english = texts()
    set_language(CHINESE)
    assert all(_has_chinese(text) for text in texts())
    set_language(ENGLISH)
    assert texts() == english


# ----- the app in Chinese ---------------------------------------------------


def test_navigation_still_goes_by_the_english_names(chinese_window):
    for name, button in chinese_window.sidebar_buttons.items():
        chinese_window.go_to_activity(name)
        assert chinese_window.pages.currentWidget() is chinese_window._pages_by_name[name]
        assert _has_chinese(button.text()), name


def test_settings_sections_and_f1_go_by_key(chinese_window):
    from sorter.ui.app import SETTINGS_SECTIONS

    for index, name in enumerate(SETTINGS_SECTIONS):
        chinese_window._open_settings_section(name)
        assert chinese_window.settings_list.currentRow() == index
        assert chinese_window.settings_pages.currentIndex() == index
        assert _has_chinese(chinese_window.settings_list.item(index).text())
    chinese_window._open_settings_section("Serial")
    chinese_window.open_help()
    assert chinese_window.help_view._current_topic == "serial"


def test_a_layout_saved_in_english_restores_in_chinese(window_factory, config):
    from sorter.ui.app import DOCK_HOMES

    english = window_factory(config)
    names = {getattr(english, attr).objectName() for attr, _area in DOCK_HOMES}
    english.reveal_dock(english.serial_dock)
    english.reveal_dock(english.history_dock)
    english.close()

    _store(config, CHINESE)
    chinese = window_factory(config)
    assert {getattr(chinese, attr).objectName() for attr, _area in DOCK_HOMES} == names
    assert not chinese.serial_dock.isClosed()
    assert not chinese.history_dock.isClosed()
    assert chinese.catch_all_dock.isClosed()
    assert chinese.serial_dock.windowTitle() == "串口监视器"


def test_clear_slots_confirms_in_chinese_and_clears(window_factory, config):
    seed_model(config, {"WIN": 1, "FC": 2})
    _store(config, CHINESE)
    window = window_factory(config)
    asked: list[tuple[str, str]] = []

    def _confirm(title: str, text: str) -> bool:
        asked.append((title, text))
        return len(asked) > 1

    window.confirm = _confirm
    window.clear_slots()
    assert config.slot_for_headstamp("WIN") == 1
    window.clear_slots()
    assert config.slot_for_headstamp("WIN") == 0
    title, text = asked[0]
    assert title == "清空槽位"
    assert "“Default”" in text and _has_chinese(text)


def test_the_run_button_follows_the_state(chinese_window):
    from sorter.ui.app import RUN_TOGGLE_KEY

    button = chinese_window.action_buttons[RUN_TOGGLE_KEY]
    assert button.text() == "开始"

    chinese_window._is_running = True
    chinese_window._update_run_buttons()
    assert button.text() == "停止"
    assert button.isEnabled() and button.objectName() == "danger"
    chinese_window._is_running = False
    chinese_window._update_run_buttons()
    assert button.text() == "开始"
    assert button.objectName() == "action"


def test_detection_mode_stores_its_value(chinese_window, config):
    from sorter.ui.app import SETTINGS_SECTIONS

    section = chinese_window.settings_pages.widget(SETTINGS_SECTIONS.index("Image Processing"))
    combo = section.strategy_combo
    assert [combo.itemText(i) for i in range(combo.count())] == ["自动", "手动", "混合"]
    combo.setCurrentIndex(combo.findText("手动"))
    assert config.image_proc["strategy"] == "manual"


def test_the_template_combo_shows_names_as_they_are(window_factory, config):
    seed_model(config, {"WIN": 1})
    config.create_slot_template("Range brass", copy_current=False)
    _store(config, CHINESE)
    window = window_factory(config)
    combo = window.template_combo
    assert {"Default", "Range brass"} <= {combo.itemText(i) for i in range(combo.count())}
    combo.setCurrentIndex(combo.findText("Range brass"))
    window._on_template_selected(combo.currentIndex())
    active = config.active_slot_template()
    assert active is not None and active.name == "Range brass"


def test_store_images_and_theme_save_their_keys(chinese_window, config):
    combo = chinese_window.store_images_combo
    chinese_window.notify = lambda *_args: None
    chinese_window.confirm = lambda *_args: True
    combo.setCurrentIndex(combo.findText("全部图像"))
    assert config.run_store_images == "all"
    chinese_window.theme_combo.setCurrentIndex(chinese_window.theme_combo.findText("浅色"))
    assert chinese_window.theme_name == "Light"
    assert chinese_window.theme_list.currentItem().text() == "浅色"


# English words that are also in the table: as a name, each must survive.
_DATA_NAMES = ("Sort", "Manual", "None", "All", "Light", "Start")


def test_names_that_look_like_interface_text_are_never_translated(window_factory, config):
    from PySide6.QtWidgets import QLabel

    from sorter.data.repository import CartridgeRepo

    CartridgeRepo(config.db).create("All images")
    seed_model(config, {name: index + 1 for index, name in enumerate(_DATA_NAMES)}, name="Model")
    _store(config, CHINESE)
    window = window_factory(config)

    cards = " ".join(label.text() for label in window.slot_grid.findChildren(QLabel))
    for name in _DATA_NAMES:
        assert name in cards
    page = window.models_page
    page.refresh()
    names = [page.tree.topLevelItem(i).text(0) for i in range(page.tree.topLevelItemCount())]
    assert "Model" in names
    combo = page.cartridge_combo
    assert "All images" in [combo.itemText(i) for i in range(combo.count())]


def test_models_filters_work_on_keys(window_factory, config):
    seed_model(config, {}, name="Mine")
    _store(config, CHINESE)
    page = window_factory(config).models_page

    def _shown() -> list[str]:
        return [page.tree.topLevelItem(i).text(0) for i in range(page.tree.topLevelItemCount())]

    page.type_combo.setCurrentIndex(page.type_combo.findText("标准"))
    assert "Mine" in _shown()
    page.type_combo.setCurrentIndex(page.type_combo.findText("社区"))
    assert "Mine" not in _shown()
    page.type_combo.setCurrentIndex(page.type_combo.findText("全部"))
    assert "Mine" in _shown()


def test_the_message_log_reads_chinese_and_the_log_file_english(chinese_window, caplog):
    with caplog.at_level(logging.DEBUG, logger="sorter.ui.app"):
        chinese_window.bus.post("run/error", "Feed timeout")
        chinese_window.bus.drain()
    assert chinese_window.status_log.entries()[-1].text == "运行错误：供料超时"
    assert "Run error: Feed timeout" in caplog.text
    assert not _has_chinese(caplog.text)


def test_serial_traffic_is_shown_as_the_board_sent_it(chinese_window):
    monitor = chinese_window.serial_monitor
    chinese_window.bus.post("serial/rx", "Feed timeout")
    chinese_window.bus.post("serial/note", "disconnected — link lost")
    chinese_window.bus.drain()
    lines = [record[2] for record in monitor._lines]
    assert "Feed timeout" in lines
    assert "已断开 — 连接中断" in lines
    assert "disconnected — link lost" in monitor.dump()
    assert not _has_chinese(monitor.dump())


def test_the_page_stack_is_never_wider_than_the_smallest_window(chinese_window):
    """Chinese text must not widen a page past what 1024x768 leaves it."""
    chinese_window.resize(1024, 768)
    chinese_window.show()
    for name in ("Sort", "Train", "Models", "Settings"):
        chinese_window.go_to_activity(name)
        page = chinese_window.pages.currentWidget()
        assert page.minimumSizeHint().width() <= chinese_window.width(), name
