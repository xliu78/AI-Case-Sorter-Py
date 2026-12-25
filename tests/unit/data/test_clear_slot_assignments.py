"""``Config.clear_slot_assignments``: every slot emptied, for one mode, atomically."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest

from sorter.data.config import Config
from sorter.data.db import Database
from sorter.data.repository import HeadstampParentRepo, ModelRepo, SettingsRepo


@pytest.fixture
def cfg(tmp_path: Path):
    """A model with a standard layout (one parent routed) and a package layout."""
    db = Database(tmp_path / "clear.db")
    db.ensure_initialized()
    model_id = ModelRepo(db).list()[0].id
    SettingsRepo(db).set_active_model_id(model_id)
    config = Config(db).load()
    for name, slot in {"WIN": 1, "FC": 2, "CBC": 0}.items():
        config.add_headstamp(name, slot)
    parent = HeadstampParentRepo(db).add(model_id, "Federal")
    config.set_parent_slot(parent.id, 3)
    config.set_package_slot_headstamp(1, "WIN", True)
    config.set_package_slot_headstamp(2, "WIN", True)
    yield config
    db.close()


STANDARD = {"headstamps": {"WIN": 1, "FC": 2}, "parents": {"Federal": 3}}
STANDARD_EMPTY: dict[str, Any] = {"headstamps": {}, "parents": {}}
PACKAGE = {"slots": {"1": ["WIN"], "2": ["WIN"]}}
PACKAGE_EMPTY: dict[str, Any] = {"slots": {}}


def _state(cfg: Config, mode: str) -> tuple[dict, dict]:
    """The live layout and the active template's copy of it."""
    return cfg.capture_slot_assignments(mode), cfg.active_slot_template(mode).assignments


def test_standard_mode_clears_headstamps_parents_and_the_template_only(cfg: Config) -> None:
    cfg.clear_slot_assignments()

    assert _state(cfg, "standard") == (STANDARD_EMPTY, STANDARD_EMPTY)
    assert {h["name"]: h["slot"] for h in cfg.headstamps} == {"WIN": 0, "FC": 0, "CBC": 0}
    assert [p["slot"] for p in cfg.parents_with_slots()] == [0]
    assert _state(cfg, "package") == (PACKAGE, PACKAGE)


def test_package_mode_clears_the_package_map_only(cfg: Config) -> None:
    cfg.set_run_package_mode(True)

    cfg.clear_slot_assignments()

    assert _state(cfg, "package") == (PACKAGE_EMPTY, PACKAGE_EMPTY)
    assert _state(cfg, "standard") == (STANDARD, STANDARD)


def test_an_explicit_mode_wins_over_the_active_one(cfg: Config) -> None:
    cfg.clear_slot_assignments("package")

    assert _state(cfg, "package") == (PACKAGE_EMPTY, PACKAGE_EMPTY)
    assert _state(cfg, "standard") == (STANDARD, STANDARD)


def test_ai_config_mode_clears_its_own_headstamps(cfg: Config) -> None:
    model_id = cfg.settings.get_active_model_id()
    assert model_id is not None
    cfg.settings.clear_active_model()
    cfg.add_headstamp("PMC", 4)

    cfg.clear_slot_assignments()

    assert cfg.headstamps == [{"name": "PMC", "slot": 0}]
    cfg.settings.set_active_model_id(model_id)
    assert _state(cfg, "standard") == (STANDARD, STANDARD)


def test_other_templates_keep_their_layout(cfg: Config) -> None:
    original = cfg.active_slot_template()
    cfg.create_slot_template("Match prep")

    cfg.clear_slot_assignments()

    assert cfg.active_slot_template().name == "Match prep"
    assert _state(cfg, "standard") == (STANDARD_EMPTY, STANDARD_EMPTY)
    cfg.activate_slot_template(original.id)
    assert _state(cfg, "standard") == (STANDARD, STANDARD)


def test_the_template_is_synced_once(cfg: Config, monkeypatch) -> None:
    writes = []
    update = cfg.templates_repo.update_assignments
    monkeypatch.setattr(cfg.templates_repo, "update_assignments", lambda *args: (writes.append(args), update(*args)))

    cfg.clear_slot_assignments()

    assert len(writes) == 1


@pytest.mark.parametrize("mode", ["standard", "package"])
def test_a_failure_leaves_everything_as_it_was(cfg: Config, monkeypatch, mode: str) -> None:
    """The template write is the last step, so every slot is already cleared when it fails."""

    def fail(*_args: Any) -> None:
        assert cfg.capture_slot_assignments(mode) in (STANDARD_EMPTY, PACKAGE_EMPTY)
        raise RuntimeError("disk full")

    monkeypatch.setattr(cfg.templates_repo, "update_assignments", fail)

    with pytest.raises(RuntimeError, match="disk full"):
        cfg.clear_slot_assignments(mode)

    assert _state(cfg, "standard") == (STANDARD, STANDARD)
    assert _state(cfg, "package") == (PACKAGE, PACKAGE)


def test_an_unknown_mode_is_refused(cfg: Config) -> None:
    with pytest.raises(ValueError):
        cfg.clear_slot_assignments("batch")
