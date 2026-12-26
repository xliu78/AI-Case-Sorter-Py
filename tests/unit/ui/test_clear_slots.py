"""The Sort page's Clear slots button."""

from __future__ import annotations

import threading

import pytest

pytest.importorskip("PySide6")

from PySide6.QtWidgets import QMessageBox

from .conftest import drain_until, seed_model


@pytest.fixture
def seeded(window_factory, config):
    """A window on a model with two routed headstamps, answering Yes to any question."""
    seed_model(config, {"WIN": 1, "FC": 2})
    window = window_factory(config)
    window.asked = []
    window.confirm = lambda title, text: bool(window.asked.append(text)) or True
    return window


def slots(config) -> dict[str, int]:
    return {h["name"]: h["slot"] for h in config.headstamps}


def test_accepting_clears_the_cards_and_keeps_the_counts(seeded, config) -> None:
    for slot in (1, 1, 2):
        seeded.bus.post("run/result", {"ok": True, "slot": slot, "label": "WIN", "reason": "routed"})
    seeded.bus.drain()
    assert "WIN" in seeded.slot_grid.cards[1].names_label.text()

    seeded.clear_slots_button.click()

    assert slots(config) == {"WIN": 0, "FC": 0}
    assert "WIN" not in seeded.slot_grid.cards[1].names_label.text()
    assert "FC" not in seeded.slot_grid.cards[2].names_label.text()
    assert [seeded.slot_grid.cards[n].count_label.text() for n in (1, 2)] == ["2", "1"]
    assert seeded.master_count_label.text() == "3"


def test_cancelling_changes_nothing(seeded, config) -> None:
    seeded.confirm = lambda _title, _text: False
    events: list = []
    seeded.bus.subscribe("run/assignment_changed", events.append)

    seeded.clear_slots_button.click()
    seeded.bus.drain()

    assert slots(config) == {"WIN": 1, "FC": 2}
    assert config.active_slot_template().assignments["headstamps"] == {"WIN": 1, "FC": 2}
    assert events == []


def test_the_question_names_the_active_template(seeded, config) -> None:
    config.rename_slot_template(config.active_slot_template().id, "Match prep")

    seeded.clear_slots_button.click()

    assert len(seeded.asked) == 1
    assert "“Match prep”" in seeded.asked[0]


def test_cancel_is_the_default_answer(window, monkeypatch) -> None:
    calls = []

    def question(*args):
        calls.append(args)
        return QMessageBox.StandardButton.Cancel

    monkeypatch.setattr(QMessageBox, "question", question)

    assert window.confirm("Clear slots", "Sure?") is False
    buttons = QMessageBox.StandardButton
    assert calls[0][3:] == (buttons.Yes | buttons.Cancel, buttons.Cancel)


def test_package_mode_clears_only_the_package_layout(seeded, config) -> None:
    config.set_package_slot_headstamp(3, "WIN", True)
    seeded.package_check.setChecked(True)
    assert "WIN" in seeded.slot_grid.cards[3].names_label.text()

    seeded.clear_slots_button.click()

    assert config.capture_slot_assignments("package") == {"slots": {}}
    assert "WIN" not in seeded.slot_grid.cards[3].names_label.text()
    assert slots(config) == {"WIN": 1, "FC": 2}


def test_the_catch_all_panel_follows(seeded, config) -> None:
    """Cases tallied while unassigned come back to the ranking once cleared."""
    view = seeded.catch_all_view
    config.set_headstamp_slot("FC", 0)
    seeded.bus.post("run/assignment_changed", None)
    seeded.bus.post("run/result", {"ok": True, "slot": 0, "label": "FC", "reason": "unassigned"})
    seeded.bus.drain()
    assert config.assign_label_to_empty_slot("FC") == 2
    seeded.bus.post("run/assignment_changed", None)
    seeded.bus.drain()
    assert view.table.rowCount() == 0

    seeded.clear_slots_button.click()
    seeded.bus.drain()

    assert view.table.rowCount() == 1
    assert view.tally.catch_all_total == 1


def test_a_run_disables_the_button_and_the_handler(seeded, config) -> None:
    notices: list[str] = []
    seeded.notify = lambda title, _text: notices.append(title)
    seeded.bus.post("run/started", None)
    seeded.bus.drain()

    assert not seeded.clear_slots_button.isEnabled()
    seeded.clear_slots()
    assert notices == ["Sorting in progress"]
    assert seeded.asked == []
    assert slots(config) == {"WIN": 1, "FC": 2}

    seeded.bus.post("run/stopped", None)
    seeded.bus.drain()
    assert seeded.clear_slots_button.isEnabled()


@pytest.mark.parametrize("fails", [False, True])
def test_a_manual_feed_disables_it_until_the_last_cycle_ends(seeded, config, monkeypatch, fails) -> None:
    releases = [threading.Event(), threading.Event()]
    pending = iter(releases)

    class Controller:
        def cycle_once(self) -> dict:
            next(pending).wait(5)
            if fails:
                raise RuntimeError("board gone")
            return {"ok": False}

        def stop(self) -> None:
            pass

    controller = Controller()
    monkeypatch.setattr(seeded, "_ready_to_sort", lambda: controller)
    notices: list[str] = []
    seeded.notify = lambda title, _text: notices.append(title)

    seeded.manual_feed()
    seeded.manual_feed()

    assert not seeded.clear_slots_button.isEnabled()
    seeded.clear_slots()
    assert notices == ["Sorting in progress"]
    assert slots(config) == {"WIN": 1, "FC": 2}

    releases[0].set()
    assert drain_until(seeded, lambda: seeded._manual_feeds == 1)
    assert not seeded.clear_slots_button.isEnabled()
    releases[1].set()
    assert drain_until(seeded, lambda: seeded._manual_feeds == 0)
    assert seeded.clear_slots_button.isEnabled()


def test_the_button_does_not_widen_the_sort_page(seeded, qapp) -> None:
    """The page's minimum width is what puts Start behind a horizontal scrollbar."""
    seeded.show()
    page = seeded._pages_by_name["Sort"]

    def minimum_width() -> int:
        qapp.processEvents()
        return page.minimumSizeHint().width()

    shown = minimum_width()
    assert seeded.clear_slots_button.isVisible()
    assert seeded.clear_slots_button.width() >= seeded.clear_slots_button.sizeHint().width()
    seeded.clear_slots_button.hide()

    assert shown <= minimum_width()


def test_the_slot_buttons_are_in_view_at_the_default_window_size(seeded, qapp) -> None:
    """No horizontal scrolling to reach them, whatever the widest page needs."""
    seeded.resize(1024, 768)  # what run_app opens at
    seeded.show()
    qapp.processEvents()

    for button in (seeded.assign_by_headstamp_button, seeded.clear_slots_button):
        assert button.visibleRegion().boundingRect() == button.rect(), button.text()
