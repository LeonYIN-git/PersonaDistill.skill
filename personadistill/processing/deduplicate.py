from collections import defaultdict

from ..models import Message
from .temporal_filter import instant


def deduplicate(messages: list[Message]) -> tuple[list[Message], int]:
    """Preserve within-file multiplicity for ID-less records in overlapping exports."""
    ids = {}
    counts = defaultdict(int)
    seen = set()
    result = []
    for m in messages:
        mid = m["message_id"]
        fp = tuple(
            m[k]
            for k in (
                "conversation_id",
                "speaker_id",
                "timestamp",
                "content",
                "message_type",
                "reply_to",
            )
        )
        if mid in ids:
            if ids[mid] != fp:
                raise ValueError(f"conflicting message_id: {mid}")
            continue
        ids[mid] = fp
        if mid.startswith("auto_"):
            key = (m["source_file_id"], fp)
            counts[key] += 1
            token = (fp, counts[key])
            if token in seen:
                continue
            seen.add(token)
        result.append(m)
    return sorted(result, key=lambda m: instant(m["timestamp"])), len(messages) - len(result)
