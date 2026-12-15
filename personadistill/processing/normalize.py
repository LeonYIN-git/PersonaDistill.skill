import unicodedata

from ..models import Message, digest
from ..validation.schema import check
from .temporal_filter import instant


def clean(value: object) -> str:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        return ""
    return unicodedata.normalize("NFC", str(value)).strip()


def normalize(
    rows: list[dict], zone: str, missing: str = "quarantine"
) -> tuple[list[Message], list]:
    valid = []
    bad = []
    for row in rows:
        try:
            msg = {k: clean(v) for k, v in row.items()}
            msg["timestamp"] = instant(row["timestamp"], zone).isoformat()
            msg["conversation_id"] = msg["conversation_id"] or msg["source_file_id"]
            msg["message_type"] = msg["message_type"] or "text"
            msg["reply_to"] = msg["reply_to"] or None
            if msg["message_id"].startswith("auto_"):
                msg["message_id"] = "provided_" + msg["message_id"]
            if msg["reply_to"] and msg["reply_to"].startswith("auto_"):
                msg["reply_to"] = "provided_" + msg["reply_to"]
            if not msg["message_id"]:
                msg["message_id"] = "auto_" + digest(msg["source_ref"].encode())[:24]
            if msg["speaker_id"].casefold() in ("unknown", "未知", "null", "?"):
                raise ValueError("unknown speaker")
            check("message", msg)
            valid.append(msg)
        except (ValueError, OverflowError, OSError) as exc:
            if missing == "error":
                raise ValueError(f"{row['source_ref']}: invalid record") from exc
            bad.append(
                {
                    "source_ref": row["source_ref"],
                    "reason": str(exc)
                    if str(exc).startswith("message ")
                    else "时间或说话者缺失、无效或有歧义",
                }
            )
    return valid, bad
