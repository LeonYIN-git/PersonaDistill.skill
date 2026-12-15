"""Invalidate the whole local derived workspace on source withdrawal."""

from pathlib import Path

from ..models import digest, read, write

LEDGER = ".personadistill.json"


def guard(root: Path) -> None:
    if root.name != "workspace" or root.is_symlink() or root.absolute() != root.resolve():
        raise ValueError("unsafe workspace")
    if (root / LEDGER).is_symlink() or (
        (root / LEDGER).exists() and (root / LEDGER).stat().st_nlink != 1
    ):
        raise ValueError("unsafe ledger")


def record(root: Path, files: dict, paths: list[Path]) -> None:
    guard(root)
    entries = {p.relative_to(root).as_posix(): digest(p.read_bytes()) for p in paths}
    write(root / LEDGER, dict(sources=files, derived=entries))


def revoke(root: Path, sid: str, confirm: bool = False) -> dict:
    root = root.absolute()
    guard(root)
    ledger = read(root / LEDGER)
    if sid not in ledger["sources"]:
        raise ValueError("unknown source")
    allowed = {
        "reference.jsonl",
        "development.jsonl",
        "test.jsonl",
        "stats.json",
        "quarantine.json",
        "model-review.json",
        "selection.json",
        "persona-skill.zip",
    }
    from ..modeling.evidence import KINDS
    from ..validation.package import SCHEMAS, rendered

    skill_files = (
        {k + ".json" for k in SCHEMAS}
        | set(rendered({k: [] for k in KINDS}))
        | {"model.json", "examples.jsonl", "examples_extended.jsonl", "data_selection_report.md"}
    )
    allowed.update("persona-skill/" + name for name in skill_files)
    affected = []
    for name, sha in ledger["derived"].items():
        p = root / name
        if (
            name not in allowed
            or root not in p.resolve().parents
            or p.resolve() != p.absolute()
            or p.is_symlink()
            or not p.is_file()
            or digest(p.read_bytes()) != sha
        ):
            raise ValueError("unsafe or modified derivative: " + name)
        affected.append(p)
    marker = root / ".revoked.json"
    if marker.is_symlink() or marker.exists() and marker.stat().st_nlink != 1:
        raise ValueError("unsafe revocation register")
    result = dict(
        source=sid,
        original_retained=ledger["sources"][sid],
        derived=[str(p) for p in affected] + [str(root / LEDGER)],
        dry_run=not confirm,
        limitations="All tracked derivatives invalidated. Originals, sessions, external copies, benchmark outputs and agent submissions require separate review.",
    )
    if confirm:
        previous = read(marker) if marker.exists() else []
        write(marker, sorted(set(previous + [sid])))
        for p in affected:
            p.unlink()
        (root / LEDGER).unlink()
        for d in (root / "persona-skill/adapters", root / "persona-skill"):
            if d.is_dir() and not d.is_symlink() and not any(d.iterdir()):
                d.rmdir()
    return result
