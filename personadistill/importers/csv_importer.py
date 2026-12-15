import csv
import io


def parse(text: str, mapping: dict) -> list:
    reader = csv.DictReader(io.StringIO(text, newline=""), strict=True)
    if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames):
        raise ValueError("missing or duplicate CSV headers")
    rows = list(reader)
    if any(None in r for r in rows):
        raise ValueError("extra CSV columns")
    return rows
