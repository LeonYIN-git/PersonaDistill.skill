def adapt(instruction: str, payload: str) -> dict:
    return {
        "messages": [
            {"role": "developer", "content": instruction},
            {"role": "user", "content": payload},
        ]
    }
