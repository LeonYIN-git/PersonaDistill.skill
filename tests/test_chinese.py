"""完全虚构的中文对话回归样本。"""

import json
import subprocess
import sys

import pytest

from personadistill.importers import ingest
from personadistill.models import write
from personadistill.processing.normalize import normalize
from personadistill.processing.statistics import chat_metrics
from personadistill.processing.temporal_filter import instant
from personadistill.runtime.adapters import ADAPTERS
from personadistill.runtime.context_builder import context, respond
from personadistill.runtime.retrieval import retrieve
from personadistill.runtime.session_manager import Session


def test_zh_headers(tmp_path):
    p = tmp_path / "虚构对话.csv"
    p.write_text(
        "消息ID,会话,发送者,发送时间,消息内容,回复消息ID\n1,甲班,阿青,2025年3月4日 下午2:05,走不走,\n2,甲班,小白,2025/3/4 14:08,等我下[捂脸],1",
        encoding="utf-8-sig",
    )
    rows, bad = normalize(ingest(p, {})[0], "Asia/Shanghai")
    assert not bad and rows[0]["timestamp"] == "2025-03-04T06:05:00+00:00"
    assert rows[1]["reply_to"] == "1" and rows[1]["content"] == "等我下[捂脸]"


def test_ambiguous_sender(tmp_path):
    p = tmp_path / "对话.json"
    write(
        p,
        {
            "消息列表": [
                {"发送人": "小青", "发送者": "小白", "时间": "2025-01-01 09:00", "正文": "来啦"}
            ]
        },
    )
    with pytest.raises(ValueError, match="mapping"):
        ingest(p, {})
    assert ingest(p, {"speaker_id": "发送人"})[0][0]["speaker_id"] == "小青"


@pytest.mark.parametrize(
    "stamp,hour",
    [("2025年1月5日上午12：00", 0), ("2025年1月5日下午12:00", 12), ("2025/01/05 8:00", 8)],
)
def test_clock(stamp, hour):
    assert instant(stamp).hour == hour


@pytest.mark.parametrize(
    "stamp", ["昨天 14:00", "下午三点", "2025年1月2日", "2025年1月2日 下午13:10"]
)
def test_unknown_time(stamp):
    with pytest.raises(ValueError):
        instant(stamp)


def test_colloquial():
    d = chat_metrics(["去不去", "吃饭了吗", "好呀～[捂脸]", "哈哈哈哈", "哈哈😂", "好呀"])
    assert d["question_cue_ratio"] == 2 / 6
    assert d["chat_symbols"] == {"[捂脸]": 1, "😂": 1}
    assert d["final_particles"]["呀"] == 2
    assert d["recurring_fragments"]["哈哈"] == 2
    assert d["laugh_forms"] == {"哈哈哈哈": 1, "哈哈": 1}


@pytest.mark.parametrize(
    "query", ["嗯嗯", "哈哈哈", "在吗？", "晚安呀", "你还喜欢吉他吗？", "你喜欢什么呀"]
)
def test_no_unrelated_memory(skill, query):
    hits = retrieve(skill, query)
    if query == "你喜欢什么呀":
        assert hits
    else:
        assert hits == []


def test_followup(skill):
    session = Session(skill)
    respond(skill, "你以前想学建筑吗", session=session)
    values = context(skill, "那后来呢？", session=session)
    assert values["current_input"] == "那后来呢？"
    assert "城市生态" in str(values["historical_evidence"])
    assert "城市生态" not in str(
        context(skill, "后来呢", as_of="2024-05-01T00:00:00Z", session=session)[
            "historical_evidence"
        ]
    )
    assert not context(skill, "后来呢")["historical_evidence"]


def test_fullwidth(skill):
    assert retrieve(skill, "ＦＩＥＬＤ　ＧＵＩＤＥ") == retrieve(skill, "field guide") != []


def test_zh_style_cli(skill):
    result = subprocess.check_output(
        [
            sys.executable,
            "-m",
            "personadistill",
            "retrieve",
            "--skill",
            str(skill),
            "--query",
            "哈哈",
            "--style",
        ],
        encoding="utf8",
    )
    assert json.loads(result)[0]["record"]["content"] == "哈哈"


@pytest.mark.parametrize("platform", ADAPTERS)
def test_chinese_instruction(skill, platform):
    def fake(request):
        raw = json.dumps(request, ensure_ascii=False)
        assert "先听懂这一句" in raw
        assert (skill / "adapters" / (platform + ".txt")).read_text("utf8").strip() in raw
        return {"text": "好呀", "citations": []}

    assert respond(skill, "去看鸟吗", fake, platform)["answer"]["text"] == "好呀"


def test_musical_instrument_and_interest(skill):
    from personadistill.runtime.retrieval import topic_terms

    assert topic_terms("你喜欢吉他吗")["吉他"] == 1
    assert not retrieve(skill, "你对音乐感兴趣吗")
    assert retrieve(skill, "你对建筑感兴趣吗")


def test_time_specific_sample(skill):
    question = "你以后还是想学建筑吗"
    for at, expected in [("2023-12-01", "b1"), ("2024-05-01", "b2"), ("2025-01-01", "b3")]:
        results = retrieve(skill, question, as_of=at + "T00:00:00Z")
        assert next(h["record"]["record_id"] for h in results if h["kind"] == "beliefs") == expected
