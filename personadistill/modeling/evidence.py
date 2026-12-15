"""Validate agent-authored records, with at most two corrected submissions."""

from ..models import read, write
from ..processing.anonymize import mask_submission
from ..validation.references import index, references
from ..validation.schema import check

KINDS = "persona linguistic beliefs preferences decision_patterns influence_network belief_timeline behavior relationships social_network".split()


def validate(groups: dict, rows: list[dict], cfg: dict) -> dict:
    if not isinstance(groups, dict) or set(groups) - set(KINDS):
        raise ValueError("invalid model sections")
    full = {k: groups.get(k, []) for k in KINDS}
    for k, v in full.items():
        check(k.replace("_", "-"), v)
    check("model", full)
    references(full, index(rows), cfg["scope"], cfg["target"])
    return full


def submit(paths: list, rows: list, cfg: dict, work) -> dict:
    if len(paths) > 3:
        raise ValueError("at most three submissions")
    errors = []
    for path in paths or [None]:
        try:
            result = validate(mask_submission(read(path)) if path else {}, rows, cfg)
        except ValueError as exc:
            errors.append(str(exc))
            write(work / "model-review.json", dict(status="incomplete", errors=errors))
        else:
            write(work / "model-review.json", dict(status="structurally_valid", errors=errors))
            return result
    raise ValueError("incomplete modeling: " + " | ".join(errors))
