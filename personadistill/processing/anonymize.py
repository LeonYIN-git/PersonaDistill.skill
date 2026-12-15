from ..models import digest
from ..privacy.scanner import PATTERNS


def alias(category: str, value: str) -> str:
    return category + "_" + digest(value.encode())[:20]


def redact(text: str) -> str:
    for name, pattern in PATTERNS.items():
        text = pattern.sub("[" + name + "]", text)
    return text


def anonymize(rows: list[dict]) -> None:
    for m in rows:
        for field in ("speaker_id", "conversation_id", "message_id", "reply_to"):
            if m[field]:
                m[field] = alias("message_id" if field == "reply_to" else field, m[field])
        m["content"] = redact(m["content"])
        m["message_type"] = redact(m["message_type"])


def safe_id(field: str, value: str) -> str:
    """Preserve ordinary names, but pseudonymize identifiers containing detected secrets."""
    return value if redact(value) == value else alias(field, value)


def preserve_names(rows: list[dict]) -> None:
    for m in rows:
        for field in ("speaker_id", "conversation_id", "message_id", "reply_to"):
            if m[field]:
                m[field] = safe_id("message_id" if field == "reply_to" else field, m[field])
        m["content"] = redact(m["content"])
        m["message_type"] = redact(m["message_type"])


def mask_submission(value):
    if isinstance(value, list):
        return [mask_submission(v) for v in value]
    if isinstance(value, dict):
        return {k: mask_submission(v) for k, v in value.items()}
    return redact(value) if isinstance(value, str) else value
