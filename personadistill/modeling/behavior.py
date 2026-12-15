def report(title: str, records: list[dict]) -> str:
    lines = ["# " + title, ""]
    labels = {
        "conditions": "适用条件",
        "limitations": "局限",
        "factors": "考虑因素",
        "conflicts": "冲突记录",
    }
    for r in records:
        lines.append(f"- {r['statement']} [{', '.join(r['refs'])}]")
        for key in ("conditions", "limitations", "factors", "conflicts"):
            if r.get(key):
                lines.append(f"  - {labels[key]} — {'、'.join(r[key])}")
    return "\n".join(lines if records else lines + ["暂无足够证据（evidence_insufficient）"]) + "\n"
