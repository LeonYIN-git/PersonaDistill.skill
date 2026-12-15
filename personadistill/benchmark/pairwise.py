"""Create blinded review cards and aggregate multiple independent ratings."""

from collections import Counter, defaultdict
from itertools import combinations
from random import Random
from statistics import mean

from ..models import read
from . import RUBRIC


def blind(samples: list, seed: int) -> tuple:
    rng = Random(seed)
    shuffled = samples.copy()
    rng.shuffle(shuffled)
    groups = defaultdict(list)
    key = {}
    cards = []
    for i, s in enumerate(shuffled, 1):
        label = f"R{i:05}"
        key[label] = dict(group=s["group"], case_id=s["case_id"], trial=s["trial"])
        groups[s["case_id"], s["trial"]].append(label)
        cards.append(dict(label=label, query=s["query"], output=s["output"]["text"]))
    pairs = [dict(left=a, right=b) for ids in groups.values() for a, b in combinations(ids, 2)]
    rng.shuffle(pairs)
    return cards, pairs, key


def summarize(ratings: list, key: dict) -> dict:
    rubric = read(RUBRIC)
    by_item = defaultdict(dict)
    scores = defaultdict(list)
    facts = []
    wins = Counter()
    for r in ratings:
        judge = r["judge"]
        if not isinstance(judge, str) or not judge.strip():
            raise ValueError("missing judge")
        if "left" in r:
            a, b = r["left"], r["right"]
            winner = r["winner"]
            if (
                a == b
                or winner not in (a, b, "tie")
                or any(key[a][k] != key[b][k] for k in ("case_id", "trial"))
            ):
                raise ValueError("invalid comparison")
            item = tuple(sorted((a, b)))
            if judge in by_item[item]:
                raise ValueError("duplicate vote")
            by_item[item][judge] = winner
            wins["tie" if winner == "tie" else key[winner]["group"]] += 1
            continue
        label = r["label"]
        group = key[label]["group"]
        if set(r["scores"]) != set(rubric):
            raise ValueError("incomplete rubric")
        for dim, value in r["scores"].items():
            row = by_item[label, dim]
            if type(value) is not int or not 1 <= value <= 5 or judge in row:
                raise ValueError("invalid or duplicate score")
            row[judge] = value
            scores[group + "." + dim].append(value)
        for claim in r["claims"]:
            if (
                not claim["text"]
                or claim["verdict"] not in ("supported", "unsupported", "contradicted", "unknown")
                or not isinstance(claim["refs"], list)
            ):
                raise ValueError("invalid fact audit")
            facts.append(dict(label=label, judge=judge, claim=claim))
    comparisons = [x == y for item in by_item.values() for x, y in combinations(item.values(), 2)]
    return dict(
        means={k: mean(v) for k, v in scores.items()},
        pair_wins=wins,
        claims=facts,
        judge_comparisons=len(comparisons),
        exact_agreement=mean(comparisons) if comparisons else None,
    )
