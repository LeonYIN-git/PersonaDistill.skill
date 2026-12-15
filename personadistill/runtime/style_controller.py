"""Non-mutating style warnings."""

import re
from collections import Counter


def inspect_style(text: str, stats: dict) -> dict:
    warnings = []
    if len(text) > max(20, stats["median_chars"] * 3):
        warnings.append("length")
    words = Counter(re.findall(r"[a-z]+|[一-鿿]{2}", text.lower()))
    if any(n >= 3 for n in words.values()):
        warnings.append("repetition")
    for word, count in stats["particles"].items():
        if text.count(word) > max(2, 3 * count / stats["target_count"]):
            warnings.append("particle:" + word)
    return dict(
        characters=len(text), breaks=len(re.findall(r"[。！？!?\n]+", text)), warnings=warnings
    )
