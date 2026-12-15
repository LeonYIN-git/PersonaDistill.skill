import json
import subprocess
import sys

import pytest

from personadistill.models import read, write
from personadistill.privacy.manifest import inventory
from personadistill.runtime.retrieval import retrieve


def test_chinese_budget(skill):
    results = retrieve(skill, "林老师建议", 2, 1200)
    assert (
        "林老师" in str(results)
        and len(results) <= 2
        and len(json.dumps(results, ensure_ascii=False)) <= 1200
    )
    assert not retrieve(skill, "建筑", budget=2)
    assert not retrieve(skill, "建筑", top_k=0)
    with pytest.raises(ValueError):
        retrieve(skill, "建筑", budget=-1)


def test_cutoff_and_core(skill):
    hits = retrieve(skill, "建筑", 30, 20000)
    assert any(h["kind"] == "belief_timeline" for h in hits)
    old = retrieve(skill, "建筑", as_of="2023-12-01T00:00:00Z")
    assert "城市生态" not in str(old) and old
    assert not retrieve(skill, "建筑", as_of="2022-01-01T00:00:00Z")
    assert not retrieve(skill, "紫色雨靴")
    p = skill / "config.json"
    cfg = read(p)
    cfg["scope"]["core"] = []
    write(p, cfg)
    write(
        skill / "manifest.json",
        dict(read(skill / "manifest.json"), scope=cfg["scope"], files=inventory(skill)),
    )
    other = retrieve(skill, "建筑", 30, 20000)

    def score(xs):
        return next(h["score"] for h in xs if h["record"].get("record_id") == "b3")

    assert score(hits) - score(other) == 2


def test_standalone(skill):
    out = subprocess.check_output(
        [sys.executable, "-I", str(skill / "retrieval.py"), "建筑"], encoding="utf8"
    )
    assert json.loads(out) == retrieve(skill, "建筑")


def test_authorization(skill):
    p = skill / "consent.json"
    write(p, dict(read(p), sources=[]))
    write(skill / "manifest.json", dict(read(skill / "manifest.json"), files=inventory(skill)))
    with pytest.raises(ValueError):
        retrieve(skill, "建筑")


def test_cli_budget(skill):
    result = subprocess.check_output(
        [
            sys.executable,
            "-m",
            "personadistill",
            "retrieve",
            "--skill",
            str(skill),
            "--query",
            "建筑",
            "--budget",
            "600",
        ],
        encoding="utf8",
    )
    assert len(result.rstrip()) <= 600 and json.loads(result)


def test_voice_and_neighbours(skill):
    from personadistill.runtime.context_builder import context

    hits = retrieve(skill, "一起去看鸟", mode="messages")
    assert "field guide" in str(hits[0]["adjacent_turns"])
    old = retrieve(skill, "一起去看鸟", as_of="2025-03-01T07:01:15Z", mode="messages")
    assert "field guide" not in str(old)
    assert context(skill, "zzzz")["linguistic_examples"]
    assert not context(skill, "zzzz")["historical_evidence"]


def test_standalone_style(skill):
    result = subprocess.check_output(
        [sys.executable, "-I", str(skill / "retrieval.py"), "今天怎么样", "--style"],
        encoding="utf8",
    )
    rows = json.loads(result)
    assert rows and all(h["record"]["speaker_id"] == "小屿" for h in rows)
