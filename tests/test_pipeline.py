import json
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

from personadistill.models import read
from personadistill.pipeline import archive, build
from personadistill.runtime.adapters import ADAPTERS
from personadistill.runtime.context_builder import respond
from personadistill.validation.package import validate


def test_no_model(cfg):
    result = build(dict(cfg, anonymize=True))
    assert result["semantic_status"] == "evidence_insufficient"
    skill = Path(result["skill"])
    assert read(skill / "beliefs.json") == [] and read(skill / "config.json")["target"] != "小屿"


def test_cli(skill):
    cmd = [sys.executable, "-m", "personadistill", "validate", "--skill", str(skill)]
    assert json.loads(subprocess.check_output(cmd))["messages"] == 18
    (skill / "beliefs.json").write_text("[]")
    assert subprocess.run(cmd).returncode == 1


def test_zip(skill):
    with zipfile.ZipFile(archive(skill)) as z:
        assert not z.testzip() and len(z.namelist()) == 36
    (skill / "test.jsonl").write_text("[]")
    with pytest.raises(ValueError):
        validate(skill)


@pytest.mark.parametrize("platform", ADAPTERS)
def test_adapters(skill, platform):
    def provider(request):
        body = request.get("input") or request["messages"][-1]["content"]
        assert json.loads(body)["current_input"] == "专业" and "beliefs" in body
        return {"text": "历史模拟", "citations": []}

    assert respond(skill, "专业", provider, platform)["answer"]["text"] == "历史模拟"
    with pytest.raises(ValueError):
        respond(skill, "专业", lambda r: dict(text="bad", citations=["a1"]))
