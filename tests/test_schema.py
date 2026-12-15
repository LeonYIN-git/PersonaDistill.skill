import pytest

from personadistill.models import ROOT
from personadistill.validation.schema import check, validator


def test_draft():
    for f in (ROOT / "schemas").glob("*.schema.json"):
        validator(f.name.split(".")[0])


@pytest.mark.parametrize("value", [{}, dict(speaker_id="甲")])
def test_missing(value):
    with pytest.raises(ValueError):
        check("message", value)


def test_naive_time(prepared):
    with pytest.raises(ValueError):
        check("message", dict(prepared["test"][0], timestamp="2024-01-01T12:00:00"))
