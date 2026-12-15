"""Character metrics count Unicode code points, never model tokens."""

import re
import statistics
import unicodedata
from collections import Counter

from ..models import Message
from .temporal_filter import instant

PARTICLES = "啊呀吧呢嘛啦哦诶嗯哎呗吗哇噢哟咯欸嘞哈喔哒呐"
ENDING = re.compile(r"([" + PARTICLES + r"]{1,4})[。！？!?…~～.，,\s]*$")
QUESTION = re.compile(
    r"[?？]|[吗嗎][呀啊]?[。~～…！!\s]*$|(?:怎么|怎麼|为啥|為啥|为什么|為什麼|哪儿|哪裡|哪里|几点|幾點|啥时候|什么时候|要不要|有没有|有沒有|能不能|可不可以|是不是|去不去|行不行|好不好|在不在)"
)
LAUGH = re.compile(r"哈{2,}|嘿{2,}|嘻{2,}|呵{2,}|(?:ha){2,}", re.I)
EMOTE = re.compile(r"\[[\u3400-\u9fffA-Za-z0-9]{1,10}\]|[\U0001F300-\U0001FAFF\u2600-\u27BF]")


def chat_metrics(texts: list[str]) -> dict:
    """按消息计算中文口语线索。只记录形式，不从笑声和标点推断情绪。"""
    endings = Counter()
    phrases = Counter()
    symbols = Counter()
    for t in texts:
        symbols.update(EMOTE.findall(t))
        plain = EMOTE.sub(" ", t)
        match = ENDING.search(LAUGH.sub(" ", plain))
        if match:
            endings[match[1]] += 1
        # 在单条消息内只计一次，避免“哈哈哈哈哈”放大频次。
        phrases.update(
            {
                run[i : i + size]
                for run in re.findall("[一-鿿]+", plain)
                for size in (2, 3, 4)
                for i in range(len(run) - size + 1)
            }
        )
    return dict(
        final_particles=endings,
        chat_symbols=symbols,
        recurring_fragments=dict(
            sorted(((k, v) for k, v in phrases.items() if v >= 2), key=lambda x: (-x[1], x[0]))[:30]
        ),
        question_cue_ratio=sum(bool(QUESTION.search(EMOTE.sub(" ", t))) for t in texts)
        / len(texts),
        unpunctuated_ratio=sum(not bool(re.search(r"[。！？!?…~～.，,]$", t)) for t in texts)
        / len(texts),
        laugh_forms=Counter(form for t in texts for form in LAUGH.findall(t)),
    )


def statistics_for(rows: list[Message], target: str) -> dict:
    subset = [m for m in rows if m["speaker_id"] == target]
    texts = [m["content"] for m in subset]
    n = len(texts)
    if not n:
        raise ValueError("target absent from reference")
    lengths = list(map(len, texts))
    chars = "".join(texts)
    previous = {}
    consecutive = 0
    for m in rows:
        c = m["conversation_id"]
        consecutive += previous.get(c) == m["speaker_id"] == target
        previous[c] = m["speaker_id"]
    return dict(
        **chat_metrics(texts),
        total=len(rows),
        speakers=Counter(m["speaker_id"] for m in rows),
        target_count=n,
        mean_chars=statistics.mean(lengths),
        median_chars=statistics.median(lengths),
        lengths=Counter(map(str, lengths)),
        short_ratio=sum(x <= 8 for x in lengths) / n,
        question_ratio=sum(bool(re.search("[?？]", x)) for x in texts) / n,
        punctuation=Counter(x for x in chars if unicodedata.category(x).startswith("P")),
        particles=Counter(x for x in chars if x in PARTICLES and x != "哈"),
        words=Counter(re.findall(r"[a-z]+|[一-鿿]|\d+", " ".join(texts).lower())),
        hours_utc=Counter(str(instant(m["timestamp"]).hour) for m in subset),
        consecutive=consecutive,
        mixed_ratio=sum(
            bool(
                re.search("[一-鿿]", x) and re.search("[a-zA-Z]", unicodedata.normalize("NFKC", x))
            )
            for x in texts
        )
        / n,
        laughter_ratio=sum(bool(LAUGH.search(x)) for x in texts) / n,
    )
