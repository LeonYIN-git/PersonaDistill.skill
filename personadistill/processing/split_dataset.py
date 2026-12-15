from random import Random

from ..models import Message


def split(rows: list[Message], seed: int, ratios: list[float]) -> dict:
    ids = sorted({m["conversation_id"] for m in rows})
    Random(seed).shuffle(ids)
    a = max(1, round(len(ids) * ratios[0]))
    b = max(a, round(len(ids) * sum(ratios[:2])))
    labels = {
        c: "reference" if i < a else "development" if i < b else "test" for i, c in enumerate(ids)
    }
    sets = {key: [] for key in ("reference", "development", "test")}
    for m in rows:
        sets[labels[m["conversation_id"]]].append(m)
    for group in sets.values():
        known = {m["message_id"] for m in group}
        for m in group:
            if m["reply_to"] not in known:
                m["reply_to"] = None
    return sets
