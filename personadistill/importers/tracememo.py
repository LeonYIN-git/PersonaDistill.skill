"""用户映射优先，其次是规范字段和常见中文表头。无厂商格式假设。"""

LABELS = {
    "message_id": ("消息ID", "消息编号", "消息id"),
    "conversation_id": ("会话ID", "会话编号", "会话id", "会话"),
    "speaker_id": ("发送者", "发言人", "发送人", "说话者"),
    "timestamp": ("时间戳", "发送时间", "时间"),
    "message_type": ("消息类型", "类型"),
    "content": ("消息内容", "正文", "内容", "消息正文"),
    "reply_to": ("回复消息ID", "引用消息ID", "回复编号"),
}
FIELDS = tuple(LABELS)


def lookup(row: dict, path: str):
    for part in path.split("."):
        if not isinstance(row, dict):
            return None
        row = row.get(part)
    return row


def mapped(row: dict, mapping: dict) -> dict:
    if set(mapping) - set(FIELDS) - {"records"}:
        raise ValueError("未知映射字段，请核对 mapping")
    if not isinstance(row, dict):
        raise ValueError("每条消息应为一个对象")
    result = {}
    for key, aliases in LABELS.items():
        if key in mapping or key in row:
            result[key] = lookup(row, mapping.get(key, key))
            continue
        values = [row[a] for a in aliases if a in row and row[a] not in ("", None)]
        if len(values) > 1 and any(v != values[0] for v in values):
            raise ValueError(f"{key} 有多个候选值，请用 mapping 指定列名")
        result[key] = values[0] if values else None
    return result
