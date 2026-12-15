import pytest

from personadistill.models import read
from personadistill.validation.leakage import disjoint, no_answers


def test_leaks(prepared):
    held = prepared["test"]
    ref = prepared["reference"]
    with pytest.raises(ValueError):
        disjoint(dict(test=held, reference=ref + [held[0]]))
    with pytest.raises(ValueError):
        no_answers(ref, held, {"note": held[1]["content"]}, "小屿")
    with pytest.raises(ValueError):
        no_answers(ref + held, held, {}, "小屿")


def test_whole_package(skill):
    corpus = "".join(f.read_text("utf8") for f in skill.rglob("*") if f.is_file())
    for answer in [
        "冬令营",
        "两边的野外课",
        "白塔河边",
        "紫色雨靴",
        "红色砂岩",
        "缺失时刻",
        "未知身份",
    ]:
        assert answer not in corpus
    assert len(read(skill / "source_index.json")) == 18
