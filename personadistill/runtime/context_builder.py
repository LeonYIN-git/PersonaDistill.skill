import json
from collections.abc import Callable
from pathlib import Path

from .adapters import ADAPTERS, MockProvider
from .retrieval import resolve_followup, retrieve, verified
from .style_controller import inspect_style


def context(root: Path, query: str, as_of: str | None = None, session=None) -> dict:
    _, cfg, _ = verified(root)
    previous = getattr(session, "last_question", None)
    topic = resolve_followup(query, previous)
    history = retrieve(root, topic, as_of=as_of)
    style = retrieve(root, query, 2, 1200, as_of, "style")
    return dict(
        historical_evidence=history,
        linguistic_examples=style,
        session_context=session.turns[-6:] if session else [],
        current_input=query,
        as_of=as_of or cfg["scope"]["end"],
        target=cfg["target"],
        interlocutor=cfg["interlocutor"],
    )


def respond(
    root: Path,
    query: str,
    provider: Callable | None = None,
    platform: str | None = None,
    as_of: str | None = None,
    session=None,
) -> dict:
    payload = context(root, query, as_of, session)
    read, cfg, _ = verified(root)
    instruction = (root / "system_prompt.txt").read_text("utf8")
    platform = platform or cfg["platform"]
    adapter = ADAPTERS[platform]
    instruction += (
        "\n"
        + (root / "adapters" / (platform + ".txt")).read_text("utf8")
        + "\n本次为程序接口调用，只返回 text 与 citations 组成的 JSON 对象。"
    )
    request = adapter(instruction, json.dumps(payload, ensure_ascii=False))
    answer = (provider or MockProvider())(request)
    ids = {
        mid
        for hit in payload["historical_evidence"]
        for mid in hit["record"].get("refs", [hit["record"].get("message_id")])
    }
    ids.update(
        m["message_id"]
        for hit in payload["historical_evidence"]
        for m in hit.get("adjacent_turns", [])
    )
    if (
        not isinstance(answer, dict)
        or not isinstance(answer.get("text"), str)
        or not answer["text"].strip()
        or not isinstance(answer.get("citations"), list)
        or not all(isinstance(mid, str) for mid in answer["citations"])
        or set(answer["citations"]) - ids
    ):
        raise ValueError("invalid provider output or citation")
    if session:
        session.last_question = resolve_followup(query, session.last_question)
        session.add(query)
        session.add(answer["text"])
    return dict(
        answer=answer,
        style=inspect_style(answer["text"], read("language_patterns.json")["statistics"]),
        semantic_review="unverified",
    )
