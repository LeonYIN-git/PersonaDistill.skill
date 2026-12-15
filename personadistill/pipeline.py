"""Build only from the reference partition. Staging keeps partial skills out of delivery."""

from pathlib import Path
from tempfile import TemporaryDirectory

from . import SPEC, __version__
from .importers import ingest
from .modeling.evidence import submit
from .modeling.linguistic import language
from .models import digest, read, write
from .privacy.consent import consent
from .privacy.manifest import manifest, provenance
from .privacy.revoke import LEDGER, guard, record
from .processing.anonymize import alias, anonymize, preserve_names, safe_id
from .processing.deduplicate import deduplicate
from .processing.normalize import clean, normalize
from .processing.segment import segment
from .processing.split_dataset import split
from .processing.statistics import statistics_for
from .processing.temporal_filter import allowed, inside, instant
from .validation.leakage import disjoint, no_answers
from .validation.package import rendered, validate


def inspect(path: Path, mapping: dict, zone: str) -> dict:
    raw, files = ingest(path, mapping)
    rows, bad = normalize(raw, zone)
    return dict(
        sources=list(files),
        total=len(raw),
        speakers=sorted({m["speaker_id"] for m in rows}),
        range_utc=[
            fn((m["timestamp"] for m in rows), key=instant, default=None) for fn in (min, max)
        ],
        quarantine=bad,
    )


def prepare(config: dict) -> tuple:
    cfg = config.copy()
    consent(cfg, [])
    root = cfg["workspace"]
    guard(root)
    if (root / ".revoked.json").is_symlink():
        raise ValueError("unsafe revocation register")
    raw, files = ingest(cfg["input"], cfg["mapping"])
    if (root / ".revoked.json").exists() and files.keys() & set(read(root / ".revoked.json")):
        raise ValueError("revoked source still present")
    good, bad = normalize(raw, cfg["timezone"], cfg["missing"])
    unique, duplicates = deduplicate(good)
    valid = [m for m in unique if allowed(m["timestamp"], cfg["scope"])]
    sets = split(valid, cfg["seed"], cfg["ratios"])
    if cfg["anonymize"]:
        anonymize(valid)
    else:
        preserve_names(valid)
    for field in ("target", "interlocutor"):
        if cfg[field]:
            cfg[field] = (alias if cfg["anonymize"] else safe_id)("speaker_id", clean(cfg[field]))
    other = cfg["interlocutor"]
    if other and (
        other == cfg["target"] or not any(m["speaker_id"] == other for m in sets["reference"])
    ):
        raise ValueError("interlocutor must be a distinct reference speaker")
    disjoint(sets)
    no_answers(sets["reference"], sets["test"] + sets["development"], {}, cfg["target"])
    stats = statistics_for(sets["reference"], cfg["target"])
    selection = dict(
        target=cfg["target"],
        total=len(raw),
        missing_rate=len(bad) / len(raw),
        quarantined=len(bad),
        duplicates=duplicates,
        filtered=len(unique) - len(valid),
        counts={k: len(v) for k, v in sets.items()},
        seed=cfg["seed"],
        ratios=cfg["ratios"],
        segmentation={k: cfg[k] for k in ("gap_minutes", "max_turns", "max_burst")},
    )
    outputs = {k + ".jsonl": v for k, v in sets.items()}
    outputs.update({"stats.json": stats, "selection.json": selection, "quarantine.json": bad})
    ledger = read(root / LEDGER)["derived"] if (root / LEDGER).exists() else {}
    for name in [*outputs, "model-review.json"]:
        p = root / name
        if p.is_symlink() or (
            p.exists() and (p.stat().st_nlink != 1 or digest(p.read_bytes()) != ledger.get(name))
        ):
            raise ValueError("unmanaged workspace file: " + name)
    if (root / "persona-skill").exists() or (root / "persona-skill.zip").exists():
        raise ValueError(
            "existing build: select another workspace or move previous skill and archive"
        )
    for name, value in outputs.items():
        write(root / name, value)
    paths = [root / k for k in outputs]
    review = root / "model-review.json"
    if review.exists():
        paths.append(review)
    record(root, files, paths)
    return cfg, sets, files, selection, paths


def build(config: dict, models: tuple = ()) -> dict:
    cfg, sets, files, selection, paths = prepare(config)
    root = cfg["workspace"]
    ref = sets["reference"]
    target = cfg["target"]
    try:
        model = submit(list(models), ref, cfg, root)
        no_answers(ref, sets["test"] + sets["development"], model, target)
    except ValueError as exc:
        write(root / "model-review.json", dict(status="incomplete", error=str(exc)))
        raise
    finally:
        if (root / "model-review.json").exists():
            record(root, files, paths + [root / "model-review.json"])
    runtime = {k: cfg[k] for k in ("persona_id", "platform", "scope", "target", "interlocutor")}
    runtime.update(top_k=6, budget=5000)
    data = provenance(ref, files)
    status = "submitted_for_review" if any(model.values()) else "evidence_insufficient"
    artifacts = rendered(model)
    artifacts.update(
        {
            "config.json": runtime,
            "model.json": model,
            "meta.json": dict(
                version=__version__,
                schema_version=SPEC,
                semantic_status=status,
                semantic_review="unverified",
            ),
            "consent.json": consent(cfg, [s["source_file_id"] for s in data["sources"]]),
            "data_manifest.json": data,
            "session_memory.json": dict(simulation=[], feedback=[]),
            "language_patterns.json": language(ref, target, model),
            "examples_extended.jsonl": ref,
            "examples.jsonl": [m for m in ref if m["speaker_id"] == target],
            "examples_index.json": segment(ref, **selection["segmentation"]),
            "source_index.json": {
                m["message_id"]: {k: m[k] for k in ("source_file_id", "source_ref")} for m in ref
            },
            "data_selection_report.md": selection_report(selection, ref, cfg, model),
        }
    )
    final = root / "persona-skill"
    with TemporaryDirectory(dir=root) as temp:
        stage = Path(temp) / "skill"
        for name, value in artifacts.items():
            write(stage / name, value)
        write(stage / "manifest.json", manifest(stage, cfg))
        result = validate(stage)
        stage.rename(final)
    record(
        root,
        files,
        paths + [root / "model-review.json"] + [p for p in final.rglob("*") if p.is_file()],
    )
    return dict(result, skill=str(final))


def archive(skill: Path) -> Path:
    from .validation.package import package

    path = package(skill)
    root = skill.parent
    if skill.name == "persona-skill" and (root / LEDGER).is_file():
        guard(root.absolute())
        ledger = read(root / LEDGER)
        ledger["derived"][path.name] = digest(path.read_bytes())
        write(root / LEDGER, ledger)
    return path


def selection_report(summary: dict, ref: list, cfg: dict, model: dict) -> str:
    """中文选材报告只展示统计，保留集的原句和编号留在工作区。"""
    from collections import Counter

    scope = cfg["scope"]
    core = sum(any(inside(m["timestamp"], span) for span in scope["core"]) for m in ref)
    counts = summary["counts"]
    segment_cfg = summary["segmentation"]
    speakers = Counter(m["speaker_id"] for m in ref)
    records = [r for group in model.values() for r in group]
    out = [
        "# 资料筛选报告",
        "",
        f"历史范围为 {scope['start']} 至 {scope['end']}，含首尾。排除时段优先。",
        f"导入 {summary['total']} 条，隔离 {summary['quarantined']} 条，去重 {summary['duplicates']} 条，按时间排除 {summary['filtered']} 条。",
        f"按完整会话划分，随机种子为 {summary['seed']}。参考集 {len(ref)} 条，开发集 {counts['development']} 条，测试集 {counts['test']} 条。",
        f"参考集共 {len(set(m['conversation_id'] for m in ref))} 个会话。分段阈值为间隔 {segment_cfg['gap_minutes']} 分钟、最多 {segment_cfg['max_turns']} 轮、同一人最多连发 {segment_cfg['max_burst']} 条。",
        "",
        "## 参考集中的说话者",
        "",
    ]
    out.extend(
        f"- {speaker} · {count} 条（{count / len(ref):.1%}）" for speaker, count in speakers.items()
    )
    out += [
        "",
        f"核心时期覆盖 {core} 条参考消息。" if scope["core"] else "未单独指定核心时期。",
        f"结构化记录 {len(records)} 条，其中 {sum(bool(r['conflicts']) for r in records)} 条标有冲突。引用只能证明记录存在，含义需要人工核对。",
        "",
    ]
    return "\n".join(out)
