def disjoint(groups: dict) -> None:
    for field in ("conversation_id", "message_id", "source_ref"):
        seen = set()
        for rows in groups.values():
            keys = {m[field] for m in rows}
            if seen & keys:
                raise ValueError("dataset leakage: " + field)
            seen.update(keys)


def no_answers(runtime: list[dict], held: list[dict], model: dict, target: str) -> None:
    """Conservatively reject exact held-out target replies and long embedded copies."""
    import json

    texts = {m["content"].strip().casefold() for m in runtime}
    body = json.dumps(model, ensure_ascii=False).casefold()
    long_texts = "\0".join(texts)
    for m in held:
        if m["speaker_id"] != target:
            continue
        answer = m["content"].strip().casefold()
        if (
            answer in texts
            or json.dumps(answer, ensure_ascii=False) in body
            or (
                len(answer) >= 8
                and (answer in long_texts or json.dumps(answer, ensure_ascii=False)[1:-1] in body)
            )
        ):
            raise ValueError("held-out answer collision")
