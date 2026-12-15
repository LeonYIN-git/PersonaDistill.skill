"""Console entry point. JSON stdout and diagnostic stderr."""

import argparse
import json
import logging
import sys
import zipfile
from pathlib import Path

import yaml

from . import __version__, pipeline
from .config import load
from .models import ROOT, read
from .privacy.revoke import revoke
from .privacy.scanner import scan
from .runtime.context_builder import respond
from .runtime.retrieval import retrieve
from .validation.package import validate


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="personadistill", description="人物蒸馏 · 从授权对话生成可检索的人物 Skill"
    )
    p.add_argument("--version", action="version", version=__version__)
    p.add_argument("--log-level", choices=["DEBUG", "INFO", "WARNING", "ERROR"], default="WARNING")
    sub = p.add_subparsers(dest="command", required=True, title="可用命令")
    help_text = {
        "inspect": "检查文件、说话者和时间范围",
        "stats": "查看参考集统计",
        "prepare": "清洗、筛选和划分会话",
        "build": "构建独立的人物 Skill",
        "benchmark": "运行模拟评测或导入人工评分",
        "validate": "校验运行包",
        "retrieve": "检索历史证据或中文语气样本",
        "package": "验证后打包",
        "mock": "本地测试平台接口",
    }
    sub.add_parser("init", help="在当前目录创建配置文件")
    for name in ("inspect", "stats"):
        s = sub.add_parser(name, help=help_text[name], description=help_text[name])
        s.add_argument("--input", type=Path, required=True)
        if name == "inspect":
            s.add_argument("--config", type=Path)
            s.add_argument("--timezone", default="Asia/Shanghai")
    for name in ("prepare", "build", "benchmark"):
        s = sub.add_parser(name, help=help_text[name], description=help_text[name])
        s.add_argument("--config", type=Path, required=True)
        if name == "build":
            s.add_argument(
                "--model",
                action="append",
                default=[],
                type=Path,
                help="建模结果 JSON，可依次提供最多三个候选文件",
            )
        if name == "benchmark":
            s.add_argument("--ratings", type=Path)
    for name in ("validate", "retrieve", "package", "mock"):
        s = sub.add_parser(name, help=help_text[name], description=help_text[name])
        s.add_argument("--skill", type=Path, required=True)
        if name in ("retrieve", "mock"):
            s.add_argument("--query", required=True, help="话题、称呼或聊天原句")
            s.add_argument("--as-of", help="含时区的截止时间")
        if name == "retrieve":
            s.add_argument(
                "--style", action="store_true", help="只检索目标人物的接话示例，不作事实依据"
            )
            s.add_argument("--top-k", type=int, help="最多返回几条结果")
            s.add_argument("--budget", type=int, help="返回 JSON 的字符预算")
    sub.add_parser("privacy-scan", help="扫描文本中的隐私线索").add_argument(
        "--path", required=True, type=Path
    )
    s = sub.add_parser("revoke", help="预览或确认撤回本地派生资料")
    s.add_argument("--workspace", type=Path, default=Path("workspace"))
    s.add_argument("--source-id", required=True)
    flags = s.add_mutually_exclusive_group()
    flags.add_argument("--dry-run", action="store_true")
    flags.add_argument("--confirm", action="store_true")
    return p


def dispatch(a: argparse.Namespace):
    cmd = a.command
    logging.info("Running %s", cmd)
    if cmd == "init":
        path = Path("config.yaml")
        with path.open("x", encoding="utf8") as dest:
            dest.write((ROOT / "templates/config.yaml").read_text("utf8"))
        return {"config": str(path), "authorized": False}
    if cmd == "inspect":
        cfg = yaml.safe_load(a.config.read_text("utf8")) if a.config else {}
        return pipeline.inspect(a.input, cfg.get("mapping", {}), cfg.get("timezone", a.timezone))
    if cmd == "stats":
        return {k: read(a.input / (k + ".json")) for k in ("stats", "selection")}
    if cmd == "prepare":
        return pipeline.prepare(load(a.config))[3]
    if cmd == "build":
        return pipeline.build(load(a.config), a.model)
    if cmd == "validate":
        return validate(a.skill)
    if cmd == "package":
        return dict(archive=str(pipeline.archive(a.skill)))
    if cmd == "retrieve":
        return retrieve(
            a.skill,
            a.query,
            a.top_k if a.top_k is not None or not a.style else 2,
            a.budget,
            a.as_of,
            mode="style" if a.style else "all",
        )
    if cmd == "mock":
        return respond(a.skill, a.query, as_of=a.as_of)
    if cmd == "benchmark":
        from .benchmark.evaluate import run

        return run(a.config, ratings=a.ratings)
    if cmd == "privacy-scan":
        if not a.path.exists():
            raise ValueError("path not found")
        return dict(findings=scan(a.path), complete_anonymity="not guaranteed")
    if cmd == "revoke":
        return revoke(a.workspace, a.source_id, a.confirm)


def main() -> int:
    a = parser().parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    logging.basicConfig(level=a.log_level)
    try:
        result = dispatch(a)
        print(
            json.dumps(
                result,
                ensure_ascii=False,
                indent=None if a.command == "retrieve" else 2,
                allow_nan=False,
            )
        )
        return 0
    except (
        ValueError,
        OSError,
        KeyError,
        TypeError,
        AttributeError,
        zipfile.BadZipFile,
        yaml.YAMLError,
        RuntimeError,
    ) as exc:
        print(f"运行失败 · {exc}", file=sys.stderr)
        return 1
