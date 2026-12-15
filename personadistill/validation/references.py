from ..processing.temporal_filter import allowed, inside, instant


def index(rows: list[dict]) -> dict:
    lookup = {m["message_id"]: m for m in rows}
    if len(lookup) != len(rows):
        raise ValueError("duplicate message ID")
    for m in rows:
        if m["reply_to"] is not None and m["reply_to"] not in lookup:
            raise ValueError("invalid reply reference")
    return lookup


def references(groups: dict, lookup: dict, scope: dict, target: str) -> None:
    records = [r for group in groups.values() for r in group]
    ids = {r["record_id"] for r in records}
    if len(ids) != len(records) or ids.intersection(lookup):
        raise ValueError("duplicate record ID")
    for kind, items in groups.items():
        for r in items:
            if set(r["refs"]) - lookup.keys() or set(r["conflicts"]) - ids:
                raise ValueError(f"{r['record_id']}: unknown reference")
            cited = [lookup[mid] for mid in r["refs"]]
            if r["evidence_type"] == "simulation_feedback":
                raise ValueError("feedback cannot become history")
            if r["evidence_type"] == "direct_statement" or kind in (
                "beliefs",
                "preferences",
                "influence_network",
                "belief_timeline",
            ):
                if not any(m["speaker_id"] == target for m in cited):
                    raise ValueError("missing target evidence")
            if instant(r["timestamp"]) != max(
                instant(m["timestamp"]) for m in cited
            ) or not allowed(r["timestamp"], scope):
                raise ValueError("invalid evidence timestamp")
            span = r["period"]
            if not all(inside(m["timestamp"], span) for m in cited) or not all(
                inside(t, scope) for t in span.values()
            ):
                raise ValueError("invalid evidence period")
            if r.get("frequency") == "repeated" and len({m["conversation_id"] for m in cited}) < 2:
                raise ValueError("repeated pattern needs multiple conversations")
