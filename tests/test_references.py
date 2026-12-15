import pytest

from personadistill.models import read, write
from personadistill.pipeline import build


@pytest.mark.parametrize(
    "bad",
    [
        dict(refs=["missing"]),
        dict(refs=["a1"]),
        dict(conflicts=["x"]),
        dict(evidence_type="simulation_feedback"),
        dict(confidence="certain"),
        dict(timestamp="2023-01-01T00:00:00Z"),
    ],
)
def test_invalid_repaired(cfg, tmp_path, bad):
    path = tmp_path / "model.json"
    model = read(path)
    model["beliefs"][0].update(bad)
    invalid = tmp_path / "invalid.json"
    write(invalid, model)
    with pytest.raises(ValueError, match="incomplete"):
        build(cfg, [invalid])
    assert not (cfg["workspace"] / "persona-skill").exists()
    assert read(cfg["workspace"] / "model-review.json")["status"] == "incomplete"
    assert build(cfg, [invalid, path])["valid"]
