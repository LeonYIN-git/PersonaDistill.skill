from personadistill.processing.segment import segment


def test_thresholds(prepared):
    rows = prepared["reference"]
    assert len(segment(rows)) == 8
    assert len(segment(rows, max_burst=1)) == 10
    assert len(segment(rows, max_turns=1)) == 16
    assert len(segment(rows, gap_minutes=0)) == 17
