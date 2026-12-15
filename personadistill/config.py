import math
from pathlib import Path
from zoneinfo import ZoneInfo

import yaml

from .models import ROOT
from .processing.temporal_filter import validate_scope
from .validation.schema import check


def load(file: Path) -> dict:
    raw = yaml.safe_load(file.read_text("utf8"))
    if not isinstance(raw, dict):
        raise ValueError("expected YAML mapping")
    cfg = yaml.safe_load((ROOT / "templates/config.yaml").read_text("utf8"))
    cfg.update(raw)
    check("config", cfg)
    if (
        not {"scope", "target", "input", "authorized"} <= raw.keys()
        or cfg["target"] == "replace-me"
    ):
        raise ValueError("confirm target, scope, input and authorization")
    validate_scope(cfg["scope"])
    ZoneInfo(cfg["timezone"])
    if not math.isclose(sum(cfg["ratios"]), 1) or not cfg["ratios"][0]:
        raise ValueError("invalid split ratios")
    root = file.resolve().parent
    inp = (root / cfg["input"]).resolve()
    work = root / cfg["workspace"]
    if (
        work.is_symlink()
        or root not in work.resolve().parents
        or work.resolve().name != "workspace"
        or work.resolve() != work.absolute()
    ):
        raise ValueError("use a private project subdirectory named workspace")
    if inp == work or inp in work.parents or work in inp.parents:
        raise ValueError("separate input and workspace")
    cfg.update(input=inp, workspace=work)
    return cfg
