from collections import Counter
from pathlib import Path

from .. import SPEC, __version__
from ..models import digest


def provenance(rows: list, files: dict) -> dict:
    counts = Counter(m["source_file_id"] for m in rows)
    return dict(
        sources=[
            dict(source_file_id=k, sha256=files[k]["sha256"], messages=v)
            for k, v in sorted(counts.items())
        ]
    )


def inventory(root: Path) -> dict:
    files = {}
    for path in root.rglob("*"):
        if path.is_symlink():
            raise ValueError("symlinks not allowed")
        if path.is_file() and path != root / "manifest.json":
            files[path.relative_to(root).as_posix()] = digest(path.read_bytes())
    return files


def manifest(root: Path, cfg: dict) -> dict:
    return dict(
        version=__version__,
        schema_version=SPEC,
        persona_id=cfg["persona_id"],
        scope=cfg["scope"],
        files=inventory(root),
    )
