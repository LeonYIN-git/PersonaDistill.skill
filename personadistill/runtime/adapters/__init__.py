from . import claude, codex, deepseek, generic, gpt

ADAPTERS = {m.__name__.split(".")[-1]: m.adapt for m in (gpt, deepseek, claude, codex, generic)}


class MockProvider:
    """Offline plumbing check only."""

    def __call__(self, request: dict, **params) -> dict:
        return {"text": "[Mock] 仅测试接口，未生成真实模型回复。", "citations": []}
