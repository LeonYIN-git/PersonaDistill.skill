"""Bounded archive reader. Members are never extracted to disk."""

import csv
import stat
import zipfile
from pathlib import Path, PureWindowsPath

from ..models import digest
from . import csv_importer, json_importer, jsonl_importer, txt_importer
from .tracememo import mapped

PARSERS = {
    ".json": json_importer,
    ".jsonl": jsonl_importer,
    ".csv": csv_importer,
    ".txt": txt_importer,
}
LIMIT = 32 * 1024 * 1024


def sources(path: Path):
    paths = sorted(path.rglob("*")) if path.is_dir() else [path]
    remaining = LIMIT * 2
    for p in paths:
        if p.is_symlink():
            raise ValueError("symlink input")
        if p.is_dir():
            continue
        if p.stat().st_size > LIMIT:
            raise ValueError("source too large")
        if p.suffix.lower() != ".zip":
            remaining -= p.stat().st_size
            if remaining < 0:
                raise ValueError("input budget exceeded")
            yield p, p.name, p.read_bytes()
            continue
        with zipfile.ZipFile(p) as archive:
            if len(archive.infolist()) > 256:
                raise ValueError("too many members")
            for item in archive.infolist():
                name = item.filename
                win = PureWindowsPath(name)
                if (
                    win.anchor
                    or ".." in win.parts
                    or ":" in name
                    or stat.S_ISLNK(item.external_attr >> 16)
                    or item.flag_bits & 1
                ):
                    raise ValueError("unsafe ZIP path or member")
                if item.is_dir():
                    continue
                remaining -= item.file_size
                if (
                    remaining < 0
                    or item.file_size > LIMIT
                    or item.file_size > 200 * max(item.compress_size, 1)
                ):
                    raise ValueError("ZIP budget exceeded")
                yield p, name, archive.read(item)


def ingest(path: Path, mapping: dict) -> tuple[list, dict]:
    rows = []
    files = {}
    for p, name, data in sources(path):
        kind = Path(name).suffix.lower()
        if kind not in PARSERS:
            raise ValueError(f"unsupported input: {name}")
        sha = digest(data)
        sid = "source_" + sha[:20]
        if sid in files:
            continue
        files[sid] = {"path": str(p), "member": name, "sha256": sha}
        encoding = "utf-16" if data.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig"
        try:
            parsed = PARSERS[kind].parse(data.decode(encoding), mapping)
            for idx, row in enumerate(parsed, 1):
                rows.append(
                    dict(mapped(row, mapping), source_file_id=sid, source_ref=f"{sid}:{idx}")
                )
        except (ValueError, csv.Error) as exc:
            raise ValueError(f"{name}: {exc}") from None
    if not rows:
        raise ValueError("no messages")
    return rows, files
