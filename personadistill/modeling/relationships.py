from .behavior import report


def social_files(model: dict) -> dict:
    return {
        "social_network.json": model["social_network"],
        "relationship_memory.md": report("共同经历与互动", model["relationships"]),
    }
