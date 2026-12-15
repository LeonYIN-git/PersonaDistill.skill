from itertools import groupby

from ..models import Message
from .temporal_filter import instant


def segment(
    rows: list[Message], gap_minutes: int = 30, max_turns: int = 12, max_burst: int = 8
) -> list[dict]:
    output = []
    ordered = sorted(rows, key=lambda m: (m["conversation_id"], instant(m["timestamp"])))
    for _, group in groupby(ordered, key=lambda m: m["conversation_id"]):
        prior = None
        turns = burst = 0
        for m in group:
            switch = prior and m["speaker_id"] != prior["speaker_id"]
            if (
                not prior
                or (instant(m["timestamp"]) - instant(prior["timestamp"])).total_seconds()
                > gap_minutes * 60
                or (switch and turns >= max_turns)
                or (not switch and burst >= max_burst)
            ):
                output.append({"segment_id": f"seg_{len(output) + 1}", "refs": []})
                turns = burst = 1
            elif switch:
                turns += 1
                burst = 1
            else:
                burst += 1
            output[-1]["refs"].append(m["message_id"])
            prior = m
    return output
