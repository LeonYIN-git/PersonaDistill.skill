import pytest

from personadistill.processing.deduplicate import deduplicate


def test_preserve_multiplicity(prepared):
    a, b = [m for m in prepared["reference"] if m["content"] == "哈哈"]
    assert deduplicate([a, b, a])[1] == 1
    with pytest.raises(ValueError):
        deduplicate([a, dict(a, content="changed")])
    x, y, z = [dict(a, message_id="auto_" + str(i), source_file_id=str(i // 2)) for i in range(3)]
    assert deduplicate([x, y, z])[0] == [x, y]
