def adapt(instruction: str, payload: str) -> dict:
    return {"instructions": instruction, "input": payload, "tools": []}
