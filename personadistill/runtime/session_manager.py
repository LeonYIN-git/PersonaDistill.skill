import json
from pathlib import Path


class Session:
    """In-memory by default. Optional sibling store never writes to historical files."""

    def __init__(self, skill: Path, persist: bool = False):
        self.path = None
        self.turns = []
        self.feedback = []
        self.last_question = None
        if persist:
            skill = skill.resolve()
            folder = skill.parent / "sessions"
            if folder.is_symlink() or folder == skill:
                raise ValueError("unsafe session folder")
            folder.mkdir(exist_ok=True)
            from hashlib import sha256

            scope = sha256((skill / "manifest.json").read_bytes()).hexdigest()[:16]
            self.path = folder / (skill.name + "." + scope + ".private.jsonl")
            if self.path.is_symlink():
                raise ValueError("unsafe session path")
            if self.path.exists():
                for line in self.path.read_text("utf8").splitlines():
                    item = json.loads(line)
                    getattr(self, "feedback" if item["kind"] == "feedback" else "turns").append(
                        item["text"]
                    )

    def add(self, text: str, feedback: bool = False) -> None:
        (self.feedback if feedback else self.turns).append(text)
        if self.path:
            if (
                self.path.is_symlink()
                or self.path.parent.is_symlink()
                or (self.path.exists() and self.path.stat().st_nlink != 1)
            ):
                raise ValueError("unsafe session file")
            with self.path.open("a", encoding="utf8") as f:
                f.write(
                    json.dumps(
                        dict(kind="feedback" if feedback else "simulation", text=text),
                        ensure_ascii=False,
                    )
                    + "\n"
                )
