import json


def parse(text: str, mapping: dict) -> list:
    rows = []
    for i, line in enumerate(text.split("\n"), 1):
        if line.strip():
            try:
                rows.append(json.loads(line))
            except ValueError:
                raise ValueError(f"invalid JSON line {i}") from None
    return rows
