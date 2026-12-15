from personadistill.processing.statistics import statistics_for


def test_chinese_metrics(prepared):
    stats = statistics_for(prepared["reference"], "小屿")
    assert stats["target_count"] == 10 and stats["total"] == 18 and stats["consecutive"] == 2
    assert stats["words"]["哈"] == 4 and stats["laughter_ratio"] == 0.2
    assert stats["particles"]["呀"] >= 2 and stats["mixed_ratio"] == 0.1


def test_median(prepared):
    rows = prepared["reference"][:2]
    for m, t in zip(rows, ["好？", "谢谢啦。"]):
        m.update(speaker_id="甲", content=t)
    data = statistics_for(rows, "甲")
    assert data["median_chars"] == data["mean_chars"] == 3 and data["question_ratio"] == 0.5
