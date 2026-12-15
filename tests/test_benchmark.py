import json
from pathlib import Path

import pytest
import yaml

from personadistill.benchmark.evaluate import run
from personadistill.models import lines, read, write


def test_benchmark(skill, tmp_path):
    source = Path(__file__).resolve().parents[1] / "benchmark"
    config = yaml.safe_load((source / "benchmark.yaml").read_text("utf8"))
    config.update(
        skill=str(skill),
        test=str(skill.parent / "test.jsonl"),
        cases=str(source / "datasets/questions.json"),
        output="run",
    )
    path = tmp_path / "bench.yaml"
    path.write_text(yaml.safe_dump(config))
    result = run(path)
    assert result["samples"] == 30 and result["pairs"] == 60 and result["real_llm"] == "Not Run"
    folder = tmp_path / "run"
    contexts = lines(folder / "contexts.jsonl")
    assert "冬令营" not in str(contexts)
    assert {r["group"] for r in contexts} == set("ABCDE")
    assert json.loads(contexts[12]["request"]["input"])["cognitive"]
    pair = lines(folder / "pairs.jsonl")[0]
    rubric = read(folder / "rubric.json")
    assert len(rubric) == 9 and "group" not in lines(folder / "blind.jsonl")[0]
    votes = [
        dict(
            judge=j,
            label=pair["left"],
            scores=dict.fromkeys(rubric, 3),
            claims=[dict(text="example", refs=[], verdict="unknown")],
        )
        for j in ("x", "y")
    ]
    votes.append(dict(judge="x", **pair, winner="tie"))
    p = tmp_path / "ratings.jsonl"
    write(p, votes)
    summary = run(path, ratings=p)
    assert summary["exact_agreement"] == 1 and summary["pair_wins"]["tie"] == 1
    write(p, votes + [votes[0]])
    with pytest.raises(ValueError):
        run(path, ratings=p)
