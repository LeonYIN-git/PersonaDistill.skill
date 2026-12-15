from personadistill.processing.split_dataset import split
from personadistill.validation.leakage import disjoint


def test_conversations(prepared):
    all_rows = sum(prepared.values(), [])
    assert split(all_rows, 42, [0.8, 0.1, 0.1]) == prepared
    assert list(map(len, prepared.values())) == [18, 2, 4]
    disjoint(prepared)
    assert split(all_rows, 13, [0.8, 0.1, 0.1]) != prepared
