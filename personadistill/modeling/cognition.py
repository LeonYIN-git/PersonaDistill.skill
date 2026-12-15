from .behavior import report


def cognitive_files(model: dict) -> dict:
    files = {
        k + ".json": model[k]
        for k in (
            "beliefs",
            "preferences",
            "decision_patterns",
            "influence_network",
            "belief_timeline",
        )
    }
    files["decision_patterns.md"] = report("有记录的选择与取舍", model["decision_patterns"])
    return files
