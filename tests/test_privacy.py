import pytest

from personadistill.models import digest, read, write
from personadistill.pipeline import archive, build
from personadistill.privacy.revoke import LEDGER, revoke
from personadistill.privacy.scanner import scan
from personadistill.processing.anonymize import redact


def test_scan(tmp_path):
    contact = "fictional@example.org 13800000000"
    write(tmp_path / "x.txt", contact)
    assert len(scan(tmp_path)) == 2 and "@" not in redact(contact)


def test_withdrawal(skill, cfg):
    root = skill.parent
    archive_path = archive(skill)
    sid = read(skill / "consent.json")["sources"][0]
    report = revoke(root, sid)
    assert report["dry_run"] and str(archive_path) in report["derived"] and skill.exists()
    revoke(root, sid, True)
    assert not archive_path.exists() and not skill.exists() and cfg["input"].exists()
    with pytest.raises(ValueError, match="revoked"):
        build(cfg)


def test_ledger_traversal(skill):
    root = skill.parent
    ledger = read(root / LEDGER)
    sid = next(iter(ledger["sources"]))
    victim = root.parent / "keep.txt"
    victim.write_bytes(b"keep")
    ledger["derived"]["persona-skill/../../keep.txt"] = digest(b"keep")
    write(root / LEDGER, ledger)
    with pytest.raises(ValueError):
        revoke(root, sid, True)
    assert victim.exists() and skill.exists()


def test_consent(cfg):
    with pytest.raises(ValueError, match="authorization"):
        build(dict(cfg, authorized=False))


def test_natural_default(cfg, tmp_path):
    from personadistill.config import load
    from personadistill.models import lines
    from personadistill.pipeline import prepare

    file = tmp_path / "config.yaml"
    file.write_text(file.read_text("utf8").replace("anonymize: false", ""), encoding="utf8")
    source = tmp_path / "source/chat.jsonl"
    source.write_text(
        source.read_text("utf8").replace("面吧！", "面吧！13800000000"), encoding="utf8"
    )
    cfg = load(file)
    selection = prepare(cfg)[3]
    assert selection["target"] == "小屿"
    rows = lines(cfg["workspace"] / "reference.jsonl")
    assert "阿远" in str(rows) and "面吧！[phone]" in str(rows)
    assert "13800000000" not in str(rows)


def test_stricter_mode(cfg):
    from personadistill.pipeline import prepare

    config, groups, _, selection, _ = prepare(dict(cfg, anonymize=True))
    assert selection["target"] == config["target"] != "小屿"
    assert "小屿" not in {m["speaker_id"] for m in groups["reference"]}
