def parse(text: str, mapping: dict) -> list:
    rows = []
    for i, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        parts = line.split("\t", 3)
        if len(parts) != 4:
            raise ValueError(
                f"line {i}: expected timestamp, conversation, speaker, content (tab separated)"
            )
        rows.append(dict(zip(("timestamp", "conversation_id", "speaker_id", "content"), parts)))
    return rows
