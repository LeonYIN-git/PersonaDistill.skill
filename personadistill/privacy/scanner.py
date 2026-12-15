import re
from pathlib import Path

PATTERNS = {
    "email": re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}"),
    "phone": re.compile(r"(?<!\d)(?:\+?86[- ]?)?1[3-9]\d{9}(?!\d)"),
    "identity": re.compile(r"(?<!\d)\d{17}[0-9Xx](?!\d)"),
    "key": re.compile(r"\b(?:sk-|ghp_)[\w-]{16,}"),
}


def scan(path: Path) -> list:
    findings = []
    for f in sorted(path.rglob("*")) if path.is_dir() else [path]:
        if (
            f.is_symlink()
            or not f.is_file()
            or f.name != ".env"
            and f.suffix.lower()
            not in (".json", ".jsonl", ".txt", ".md", ".csv", ".yaml", ".yml", ".env")
        ):
            continue
        with f.open(encoding="utf8", errors="replace") as handle:
            for i, line in enumerate(handle, 1):
                for name, pattern in PATTERNS.items():
                    if pattern.search(line):
                        findings.append(dict(path=str(f), line=i, kind=name))
    return findings
