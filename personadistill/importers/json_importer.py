import json

from .tracememo import lookup


def parse(text: str, mapping: dict) -> list:
    rows = json.loads(text)
    if isinstance(rows, dict):
        if "records" not in mapping and "messages" not in rows and "消息列表" in rows:
            rows = rows["消息列表"]
        else:
            rows = lookup(rows, mapping.get("records", "messages"))
    if not isinstance(rows, list):
        raise ValueError("需要消息数组，或用 mapping.records 指定消息列表路径")
    return rows
