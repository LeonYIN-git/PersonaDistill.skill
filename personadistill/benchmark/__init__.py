"""Offline benchmark harness and rubric locator."""

from ..models import ROOT

RUBRIC = (
    ROOT / ("benchmark_data" if (ROOT / "benchmark_data").exists() else "benchmark") / "rubric.json"
)
