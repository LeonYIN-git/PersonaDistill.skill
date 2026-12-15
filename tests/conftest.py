import shutil
from pathlib import Path

import pytest

from personadistill.config import load
from personadistill.pipeline import build, prepare

PROJECT = Path(__file__).resolve().parents[1]


@pytest.fixture
def cfg(tmp_path):
    source = PROJECT / "examples/fictional-persona"
    for f in ["model.json", "config.yaml"]:
        shutil.copyfile(source / f, tmp_path / f)
    shutil.copytree(source / "source", tmp_path / "source")
    return load(tmp_path / "config.yaml")


@pytest.fixture
def prepared(cfg):
    return prepare(cfg)[1]


@pytest.fixture
def skill(cfg, tmp_path):
    return Path(build(cfg, [tmp_path / "model.json"])["skill"])
