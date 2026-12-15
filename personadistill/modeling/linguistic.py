from ..processing.statistics import statistics_for


def language(rows: list, target: str, model: dict) -> dict:
    return {"statistics": statistics_for(rows, target), "interpretation": model["linguistic"]}
