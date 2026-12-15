from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import pytest

from personadistill.importers import ingest
from personadistill.models import write
from personadistill.processing.normalize import normalize


@pytest.mark.parametrize(
    "ext,text",
    [
        ("csv", "speaker_id,timestamp,content\n甲,1700000000,早呀"),
        ("txt", "1700000000\tchat\t甲\t早呀"),
        ("json", '[{"speaker_id":"甲","timestamp":1700000000,"content":"早呀"}]'),
        ("jsonl", '{"speaker_id":"甲","timestamp":1700000000,"content":"早呀"}'),
    ],
)
def test_sources(tmp_path, ext, text):
    path = tmp_path / ("file." + ext)
    path.write_bytes(text.encode("utf-16"))
    records, files = ingest(path, {})
    rows, bad = normalize(records, "UTC")
    assert not bad and len(files) == 1
    assert rows[0]["content"] == "早呀" and rows[0]["message_id"].startswith("auto_")


def test_synthetic_tracememo_mapping(tmp_path):
    path = tmp_path / "synthetic.json"
    write(
        path,
        {
            "export": {
                "rows": [
                    dict(
                        who={"name": "甲"},
                        when=1700000000000,
                        body="好",
                        key=9,
                        parent=5,
                        room=3,
                        kind="quote",
                    )
                ]
            }
        },
    )
    mapping = dict(
        records="export.rows",
        speaker_id="who.name",
        timestamp="when",
        content="body",
        message_id="key",
        reply_to="parent",
        conversation_id="room",
        message_type="kind",
    )
    rows, _ = normalize(ingest(path, mapping)[0], "UTC")
    assert (rows[0]["reply_to"], rows[0]["speaker_id"], rows[0]["message_type"]) == (
        "5",
        "甲",
        "quote",
    )


@pytest.mark.parametrize("name", ["../items.txt", "C:\\items.txt", "a\\..\\items.txt", "/a.json"])
def test_zip_traversal(tmp_path, name):
    p = tmp_path / "test.zip"
    with ZipFile(p, "w") as z:
        z.writestr(name, "hello")
    with pytest.raises(ValueError, match="unsafe"):
        ingest(p, {})


def test_zip_budget(tmp_path):
    p = tmp_path / "test.zip"
    with ZipFile(p, "w", compression=ZIP_DEFLATED) as z:
        z.writestr("a.txt", "a" * 100000)
    with pytest.raises(ValueError, match="budget"):
        ingest(p, {})


def test_zip_ok_and_symlink(tmp_path):
    p = tmp_path / "test.zip"
    with ZipFile(p, "w") as z:
        z.writestr("folder/a.txt", "1700000000\troom\t甲\t你好")
    assert len(ingest(p, {})[0]) == 1 and not (tmp_path / "folder").exists()
    info = ZipInfo("b.txt")
    info.external_attr = 0o120777 << 16
    with ZipFile(p, "a") as z:
        z.writestr(info, "target")
    with pytest.raises(ValueError):
        ingest(p, {})


@pytest.mark.parametrize("name", ["bad.csv", "bad.jsonl", "bad.json", "bad.txt", "bad.html"])
def test_invalid(tmp_path, name):
    p = tmp_path / name
    p.write_text("bad")
    with pytest.raises(ValueError):
        ingest(p, {})
