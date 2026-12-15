import pytest

from personadistill.importers import ingest
from personadistill.processing.normalize import normalize


def test_unknown(cfg):
    raw, _ = ingest(cfg["input"], {})
    valid, bad = normalize(raw, "UTC")
    assert len(bad) == 2 and len(valid) == 27
    with pytest.raises(ValueError):
        normalize(raw, "UTC", "error")


def test_ambiguous(cfg):
    row = ingest(cfg["input"], {})[0][0]
    row["timestamp"] = "2024-11-03 01:25:00"
    assert normalize([row], "America/New_York")[1]
