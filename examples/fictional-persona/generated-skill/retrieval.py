"""Portable standard-library retrieval. Run directly inside a trusted skill."""

import argparse
import hashlib
import json
import re
import unicodedata
from collections import Counter
from datetime import datetime
from pathlib import Path


def instant(value: str) -> datetime:
    result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if result.tzinfo is None:
        raise ValueError("截止时间需要包含时区")
    return result


def inside(ts: datetime, period: dict) -> bool:
    return instant(period["start"]) <= ts <= instant(period["end"])


def terms(text: str) -> Counter:
    text = unicodedata.normalize("NFKC", text).casefold()
    pieces = re.findall("[一-鿿]+|[a-z0-9_]+", text)
    words = []
    for p in pieces:
        if "一" <= p[0] <= "鿿":
            words.extend(p)
            words.extend(p[i : i + 2] for i in range(len(p) - 1))
        else:
            words.append(p)
    return Counter(words)


# 只在检索时归一化。保留否定词和原话，不把“没去”改成“去”。
FILLER = re.compile(
    r"你们|我们|咱们|当时|那时候|以前|现在|后来|到底|还是|是不是|有没有|怎么样|怎么|为啥|什么|觉得|还记得|记不记得|[你我这那些的了么吗嘛呢啊呀哦嗯诶吧啦]"
)
SMALL_TALK = re.compile(
    r"(?:你好|您好|早上好|早安|晚安|在不在|在吗|在嘛|嗨|嘿|哈喽|哈哈+|嗯+|好哒|好的|收到|谢谢|谢啦|拜拜|hello|hi|ok|好)[呀啦啊哦呢哇哈嘛吗]*"
)


def compact(text: str) -> str:
    return re.sub(r"[\W_]+", "", unicodedata.normalize("NFKC", text).casefold())


def focus(text: str) -> str:
    """从常见喜好问句取出宾语，避免只因同样含有“喜欢”就命中。"""
    match = re.search(
        r"(?:喜不喜欢|喜欢|喜歡|讨厌|討厭|对(?=.+感兴趣)|對(?=.+感興趣))([一-鿿a-zA-Z0-9 ]{1,24}?)(?:感兴趣|有兴趣|感興趣|有興趣)?(?:了|吗|嗎|么|嘛|呀|啊|呢|吧|的)*$",
        compact(text),
    )
    if not match:
        return ""
    obj = match[1].strip()
    if obj.startswith(
        (
            "什么",
            "什麼",
            "啥",
            "哪",
            "这个",
            "那个",
            "这",
            "那",
            "的",
            "吗",
            "呢",
            "呀",
            "啊",
            "嘛",
            "么",
            "吧",
        )
    ):
        return ""
    return obj if len(obj) > 1 else ""


def topic_terms(text: str) -> Counter:
    if SMALL_TALK.fullmatch(compact(text)):
        return Counter()
    clean = FILLER.sub(" ", unicodedata.normalize("NFKC", text))
    return terms(re.sub(r"^[他她它](?=[一-鿿])", "", clean.strip()))


def resolve_followup(query: str, previous: str | None) -> str:
    """仅为明确的省略式追问补充上一轮用户话题。"""
    if previous and re.fullmatch(
        r"(?:那)?(?:后来|然后|之后|最后|之前|为什么|为啥|结果|再后来|接着)(?:呢|呀|啊|嘛)?",
        compact(query),
    ):
        return previous
    return query


def verified(root: Path):
    def read(name: str):
        return json.loads((root / name).read_text("utf8"))

    manifest = read("manifest.json")
    if manifest["version"] != "1.1.0" or manifest["schema_version"] != "1.0":
        raise ValueError("version mismatch")
    files = manifest["files"]
    required = {
        "config.json",
        "consent.json",
        "examples_extended.jsonl",
        "model.json",
        "source_index.json",
        "examples_index.json",
        "language_patterns.json",
        "data_manifest.json",
        "system_prompt.txt",
    }
    required.update(
        "adapters/" + name + ".txt" for name in ("claude", "gpt", "codex", "deepseek", "generic")
    )
    if not required <= files.keys():
        raise ValueError("incomplete runtime")
    for name, digest in files.items():
        path = root / name
        if (
            root.resolve() not in path.resolve().parents
            or path.is_symlink()
            or hashlib.sha256(path.read_bytes()).hexdigest() != digest
        ):
            raise ValueError("integrity failure: " + name)
    consent = read("consent.json")
    cfg = read("config.json")
    if consent["authorized"] is not True or consent["use"] != "local-simulation":
        raise ValueError("not authorized")
    if cfg["scope"] != manifest["scope"] or cfg["persona_id"] != manifest["persona_id"]:
        raise ValueError("scope mismatch")
    sources = {item["source_file_id"] for item in read("data_manifest.json")["sources"]}
    if sources != set(consent["sources"]):
        raise ValueError("inconsistent source permissions")
    return read, cfg, sources


def retrieve(
    root: Path,
    query: str,
    top_k: int | None = None,
    budget: int | None = None,
    as_of: str | None = None,
    mode: str = "all",
) -> list:
    """Budget counts Unicode characters in the JSON array, including citations."""
    read, cfg, sources = verified(root)
    limit = cfg["top_k"] if top_k is None else top_k
    cap = cfg["budget"] if budget is None else budget
    if limit < 0 or cap < 2:
        raise ValueError("invalid retrieval limits")
    scope = cfg["scope"]
    end = instant(as_of or scope["end"])
    query_terms = terms(query) if mode == "style" else topic_terms(query)
    if not query_terms and mode != "style":
        return []
    phrase = compact(query)
    subject = focus(query) if mode != "style" else ""
    meaningful = any(len(k) > 1 for k in query_terms)

    def eligible(row):
        ts = instant(row["timestamp"])
        return ts <= end and inside(ts, scope) and not any(inside(ts, x) for x in scope["exclude"])

    lookup = read("source_index.json")
    pool = {}
    for line in (root / "examples_extended.jsonl").read_text("utf8").strip().split("\n"):
        m = json.loads(line)
        if m["source_file_id"] not in sources or lookup.get(m["message_id"]) != {
            k: m[k] for k in ("source_ref", "source_file_id")
        }:
            raise ValueError("unauthorized reference")
        if eligible(m):
            pool[m["message_id"]] = m
    # Never cross segment boundaries or retrieve excluded/future neighbours.
    neighbours = {}
    paired = set()
    for segment in read("examples_index.json"):
        refs = [mid for mid in segment["refs"] if mid in pool]
        if any(pool[mid]["speaker_id"] == cfg.get("interlocutor") for mid in refs):
            paired.update(refs)
        for i, mid in enumerate(refs):
            nearby = refs[max(0, i - 1) : i] + refs[i + 1 : i + 3]
            parent = pool[mid].get("reply_to")
            if (
                parent in pool
                and parent != mid
                and pool[parent]["conversation_id"] == pool[mid]["conversation_id"]
                and instant(pool[parent]["timestamp"]) <= instant(pool[mid]["timestamp"])
            ):
                nearby = list(dict.fromkeys([parent, *nearby]))
            neighbours[mid] = nearby
    ranked = []

    def rank(kind, r, body, extra):
        tokens = terms(body + " " + extra)
        if subject:
            anchors = {k for k in terms(subject) if len(k) > 1}
            if anchors and not anchors.intersection(tokens):
                return
        overlap = query_terms & tokens
        # 多字查询按完整词或相邻字对计分，避免“想”等单字使更早的立场压过同主题的新证据。
        hits = sum(
            (4 if len(k) > 1 else 1) * n
            for k, n in overlap.items()
            if len(k) > 1 or not meaningful or mode == "style"
        )
        if mode != "style":
            if not hits or (meaningful and not any(len(k) > 1 for k in overlap)):
                return
            if kind == "message" and SMALL_TALK.fullmatch(compact(body)):
                return
        if kind != "message" and len(query_terms) > 1:
            hits += 2
        if phrase and phrase == compact(body):
            hits += 8
        if mode == "style":
            nearby = " ".join(pool[mid]["content"] for mid in neighbours.get(r["message_id"], []))
            hits += sum((query_terms & terms(nearby)).values())
            if phrase and any(
                compact(pool[mid]["content"]) == phrase and pool[mid]["speaker_id"] != cfg["target"]
                for mid in neighbours.get(r["message_id"], [])
            ):
                hits += 12
        ts = instant(r["timestamp"])
        score = (
            hits
            + 2 * any(inside(ts, x) for x in scope["core"])
            + {"high": 2, "medium": 1}.get(r.get("confidence"), 0)
        )
        if kind != "message":
            score += 3
        if any(mid in paired for mid in r.get("refs", [r.get("message_id")])):
            score += 2
        ranked.append((score, ts, kind, r, body))

    for m in pool.values():
        if mode != "style" or m["speaker_id"] == cfg["target"]:
            rank("message", m, m["content"], m["speaker_id"])
    visible_ids = set()
    if mode == "all":
        for kind, records in read("model.json").items():
            for r in records:
                if (
                    eligible(r)
                    and r["refs"]
                    and set(r["refs"]) <= pool.keys()
                    and r["evidence_type"] != "simulation_feedback"
                ):
                    visible_ids.add(r["record_id"])
                    rank(
                        kind,
                        r,
                        r["statement"],
                        " ".join(r["topics"] + r["entities"] + [r.get("actor", "")]),
                    )
    out = []
    seen = set()
    for score, _, kind, r, body in sorted(ranked, key=lambda t: (t[0], t[1]), reverse=True):
        if len(out) >= limit:
            break
        key = (body, r["timestamp"], r.get("speaker_id"), kind)
        if key in seen:
            continue
        record = dict(r)
        if record.get("reply_to") not in pool and "reply_to" in record:
            record["reply_to"] = None
        if "conflicts" in record:
            record["conflicts_present"] = bool(set(record.pop("conflicts")) & visible_ids)
        candidate = dict(kind=kind, score=score, record=record)
        if kind != "message":
            candidate["evidence"] = [
                {k: pool[mid][k] for k in ("message_id", "speaker_id", "timestamp", "content")}
                for mid in record["refs"]
            ]
        if kind == "message":
            nearby = [
                {k: pool[mid][k] for k in ("message_id", "speaker_id", "timestamp", "content")}
                for mid in neighbours.get(record["message_id"], [])
            ]
            if nearby:
                enriched = dict(candidate, adjacent_turns=nearby)
                if len(json.dumps(out + [enriched], ensure_ascii=False)) <= cap:
                    candidate = enriched
        if len(json.dumps(out + [candidate], ensure_ascii=False)) <= cap:
            out.append(candidate)
            seen.add(key)
    return out


if __name__ == "__main__":
    import sys

    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="从本地人物包检索历史证据或语气样本")
    parser.add_argument("query", help="聊天原句、人物或话题")
    parser.add_argument("--as-of", help="含时区的历史截止时间")
    parser.add_argument("--style", action="store_true", help="仅查看目标人物的语气样本")
    args = parser.parse_args()
    print(
        json.dumps(
            retrieve(
                Path(__file__).resolve().parent,
                args.query,
                as_of=args.as_of,
                mode="style" if args.style else "all",
                top_k=2 if args.style else None,
            ),
            ensure_ascii=False,
        )
    )
