def adapt(instruction: str, payload: str) -> dict:
    return {
        "messages": [
            {"role": "system", "content": instruction},
            {"role": "user", "content": payload},
        ]
    }
