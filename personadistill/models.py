"""Shared UTF-8 serialization and packaged resource lookup."""

import hashlib
import json
from pathlib import Path
from typing import Any, TypedDict

ROOT = Path(__file__).resolve().parent
if not (ROOT / "schemas").is_dir():
    ROOT = ROOT.parent


class Message(TypedDict):
    message_id: str
    conversation_id: str
    speaker_id: str
    timestamp: str
    message_type: str
    content: str
    reply_to: str | None
    source_ref: str
    source_file_id: str


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read(path: Path) -> Any:
    return json.loads(path.read_text("utf8"))


def lines(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text("utf8").split("\n") if line]


def write(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix == ".jsonl":
        value = "".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in value)
    elif not isinstance(value, str):
        value = (
            json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n"
        )
    path.write_text(value, encoding="utf8", newline="\n")
