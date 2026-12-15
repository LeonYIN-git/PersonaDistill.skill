"""Check closed package inventory, provenance, temporal and evidence invariants."""

import zipfile
from collections import Counter
from pathlib import Path

from ..modeling.behavior import report
from ..modeling.cognition import cognitive_files
from ..modeling.evidence import validate as validate_model
from ..modeling.linguistic import language
from ..modeling.relationships import social_files
from ..models import ROOT, lines, read
from ..privacy.manifest import inventory
from ..runtime.adapters import ADAPTERS
from ..runtime.retrieval import verified
from .references import index
from .schema import check
from .temporal import temporal

SCHEMAS = {
    "manifest": "manifest",
    "config": "runtime",
    "consent": "consent",
    "data_manifest": "data-manifest",
    "meta": "meta",
    "source_index": "source-index",
    "language_patterns": "language-patterns",
    "examples_index": "examples",
    "session_memory": "session",
}
GUIDES = {
    "gpt": "用开发者消息传入人物指令，用户消息放本轮问题和证据。保留观点中的条件和犹豫，闲聊不用客服开场、分点总结或例行追问。",
    "codex": "加载本地人物 Skill，按需运行可信的 retrieval.py。区分日常聊天与维护请求。聊天时不展示执行日志，不修改人物文件。",
    "deepseek": "系统消息放人物指令，用户消息放检索结果和问题。自然地用中文接话，别替家人朋友补充建议，也不要把推测写成亲历。",
    "claude": "用 system 字段传递指令，用户内容放证据和问题。顺着前几轮的话题自然回应，不必每次复述缘由或分析人物心理。",
    "generic": "把系统提示、历史证据、语气样本、模拟上文和当前问题分开。优先核对时间和说话者，日常聊天只显示自然回复。",
}


def rendered(model: dict) -> dict:
    result = {
        **cognitive_files(model),
        **social_files(model),
        "persona.md": report("历史人物画像", model["persona"]),
    }
    for kind in ("interaction", "emotional"):
        result[kind + "_patterns.md"] = report(
            "互动方式" if kind == "interaction" else "情绪表达",
            [r for r in model["behavior"] if r["kind"] == kind],
        )
    for key in ADAPTERS:
        result["adapters/" + key + ".txt"] = GUIDES[key] + "\n"
    for name in ("SKILL.md", "README.md", "system_prompt.txt"):
        result[name] = (ROOT / "templates/persona-skill" / name).read_text("utf8")
    for name in ("retrieval.py", "style_controller.py"):
        result[name] = (Path(__file__).parents[1] / "runtime" / name).read_text("utf8")
    result["evaluation.md"] = (
        "# 评测说明\n真实模型评测尚未运行（Not Run）。仅在独立评测目录里查看测试题与答案。\n"
    )
    result["corrections.md"] = (
        "# 纠正记录\n在包外记录日期、原回复、期望变化和核查结果。区分口吻偏好、事实修正与检索问题。事实修正须核对原始证据，在新目录重建并复测。\n"
    )
    return result


def validate(root: Path) -> dict:
    manifest = read(root / "manifest.json")
    check("manifest", manifest)
    if inventory(root) != manifest["files"]:
        raise ValueError("manifest inventory or digest mismatch")
    readfile, cfg, sources = verified(root)
    for name, schema in SCHEMAS.items():
        check(schema, readfile(name + ".json"))
    rows = lines(root / "examples_extended.jsonl")
    for m in rows:
        check("message", m)
    lookup = index(rows)
    temporal(rows, cfg["scope"])
    expected = {m["message_id"]: {k: m[k] for k in ("source_file_id", "source_ref")} for m in rows}
    if expected != readfile("source_index.json") or len({m["source_ref"] for m in rows}) != len(
        rows
    ):
        raise ValueError("source index mismatch")
    counts = Counter(m["source_file_id"] for m in rows)
    data = readfile("data_manifest.json")["sources"]
    if (
        set(counts) != sources
        or counts != {x["source_file_id"]: x["messages"] for x in data}
        or any("source_" + x["sha256"][:20] != x["source_file_id"] for x in data)
        or any(not m["source_ref"].startswith(m["source_file_id"] + ":") for m in rows)
    ):
        raise ValueError("invalid provenance")
    examples = lines(root / "examples.jsonl")
    if examples != [m for m in rows if m["speaker_id"] == cfg["target"]]:
        raise ValueError("invalid examples")
    segments = readfile("examples_index.json")
    if Counter(mid for row in segments for mid in row["refs"]) != Counter(lookup.keys()):
        raise ValueError("segment references invalid")
    model = validate_model(readfile("model.json"), rows, cfg)
    if model != readfile("model.json") or readfile("language_patterns.json") != language(
        rows, cfg["target"], model
    ):
        raise ValueError("statistics or model mismatch")
    status = "submitted_for_review" if any(model.values()) else "evidence_insufficient"
    if readfile("meta.json")["semantic_status"] != status:
        raise ValueError("inconsistent modeling status")
    artifacts = rendered(model)
    required = (
        {k + ".json" for k in SCHEMAS}
        | set(artifacts)
        | {"model.json", "examples.jsonl", "examples_extended.jsonl", "data_selection_report.md"}
    )
    if required != set(manifest["files"]) | {"manifest.json"}:
        raise ValueError("unexpected package files")
    for name, value in artifacts.items():
        actual = readfile(name) if name.endswith(".json") else (root / name).read_text("utf8")
        if actual != value:
            raise ValueError("model projection mismatch: " + name)
    return dict(
        valid=True,
        messages=len(rows),
        files=len(required),
        semantic_status=readfile("meta.json")["semantic_status"],
    )


def package(root: Path) -> Path:
    validate(root)
    output = root.with_name(root.name + ".zip")
    if output.exists() or output.is_symlink():
        raise ValueError("archive exists")
    with zipfile.ZipFile(output, "x") as z:
        for name in sorted([*inventory(root), "manifest.json"]):
            z.writestr(
                zipfile.ZipInfo(root.name + "/" + name),
                (root / name).read_bytes(),
                compress_type=zipfile.ZIP_DEFLATED,
            )
    return output
