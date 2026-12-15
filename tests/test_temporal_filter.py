import pytest

from personadistill.processing.temporal_filter import allowed, instant, validate_scope
from personadistill.validation.temporal import temporal


def test_zone_and_edges(cfg):
    scope = cfg["scope"]
    assert instant("2023-01-01 08:00:00", "Asia/Shanghai") == instant(scope["start"])
    assert allowed(scope["end"], scope)
    for t in scope["exclude"][0].values():
        assert not allowed(t, scope)
        with pytest.raises(ValueError):
            temporal([dict(timestamp=t)], scope)
    with pytest.raises(ValueError):
        validate_scope(dict(scope, start="2030-01-01T00:00:00Z"))


def test_milliseconds():
    assert instant(1700000000000) == instant("1700000000")
