from pathlib import Path

import pytest

from personadistill.config import load
from personadistill.models import read, write
from personadistill.pipeline import build
from personadistill.privacy.revoke import LEDGER, revoke
from personadistill.runtime.retrieval import retrieve
from personadistill.runtime.style_controller import inspect_style
from personadistill.validation.package import validate


def test_sample_matches_build(skill):
    published = Path(__file__).resolve().parents[1] / "examples/fictional-persona/generated-skill"
    assert validate(published)["valid"]
    assert read(skill / "manifest.json") == read(published / "manifest.json")


def test_style(skill):
    stats = read(skill / "language_patterns.json")["statistics"]
    assert "repetition" in inspect_style("go go go go", stats)["warnings"]
    assert "length" in inspect_style("嗯" * 100, stats)["warnings"]


def test_unmanaged_derivative(skill):
    root = skill.parent
    note = skill / "personal.txt"
    write(note, "untouched")
    from personadistill.models import digest

    ledger = read(root / LEDGER)
    ledger["derived"]["persona-skill/personal.txt"] = digest(note.read_bytes())
    write(root / LEDGER, ledger)
    with pytest.raises(ValueError):
        revoke(root, next(iter(ledger["sources"])), True)
    assert note.exists()


def test_personal_weight(skill, cfg):
    def score(p):
        return retrieve(p, "建筑", 1)[0]["score"]

    other = Path(
        build(
            dict(cfg, workspace=cfg["workspace"].parent / "new/workspace", interlocutor=None),
            [cfg["workspace"].parent / "model.json"],
        )["skill"]
    )
    assert score(skill) == score(other) + 2


def test_reject_external_workspace(cfg, tmp_path):
    file = tmp_path / "config.yaml"
    file.write_text(file.read_text("utf8") + "\nworkspace: ../workspace\n", encoding="utf8")
    with pytest.raises(ValueError):
        load(file)
