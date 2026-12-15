"""Closed intervals. Reject ambiguous local times instead of guessing DST folds."""

import re
import unicodedata
from datetime import datetime, timezone
from zoneinfo import ZoneInfo


def instant(raw: object, zone: str = "UTC") -> datetime:
    if isinstance(raw, (int, float)) and not isinstance(raw, bool):
        return datetime.fromtimestamp(raw / 1000 if abs(raw) >= 1e11 else raw, timezone.utc)
    value = unicodedata.normalize("NFKC", str(raw)).strip()
    local = re.fullmatch(
        r"(\d{4})(?:年(\d{1,2})月(\d{1,2})日|[-/](\d{1,2})[-/](\d{1,2})(?=\s|上午|下午))\s*(上午|下午)?\s*(\d{1,2}):(\d{2})(?::(\d{2}))?",
        value,
    )
    if local:
        year, month, day, m, d, half, hour, minute, second = local.groups()
        h = int(hour)
        if half:
            if not 1 <= h <= 12:
                raise ValueError("无效的上下午时间")
            h = h % 12 + 12 * (half == "下午")
        value = f"{year}-{int(month or m):02}-{int(day or d):02}T{h:02}:{minute}:{second or '00'}"
    if value.isdigit() and len(value) in (10, 13):
        return instant(int(value))
    if ":" not in value or len(value) < 16 or value[10] not in ("T", " "):
        raise ValueError("missing clock")
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=ZoneInfo(zone))
        if dt.utcoffset() != dt.replace(fold=1).utcoffset():
            raise ValueError("ambiguous local time")
    return dt.astimezone(timezone.utc)


def inside(ts: str, span: dict) -> bool:
    return instant(span["start"]) <= instant(ts) <= instant(span["end"])


def allowed(ts: str, scope: dict) -> bool:
    return inside(ts, scope) and not any(inside(ts, x) for x in scope["exclude"])


def validate_scope(scope: dict) -> None:
    for span in [scope, *scope["exclude"], *scope["core"]]:
        if instant(span["start"]) > instant(span["end"]):
            raise ValueError("reversed period")
