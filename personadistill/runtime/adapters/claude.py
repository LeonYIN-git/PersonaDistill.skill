def adapt(instruction: str, payload: str) -> dict:
    return {"system": instruction, "messages": [{"role": "user", "content": payload}]}
