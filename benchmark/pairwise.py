"""Import blind reviewer judgments for a completed local run."""

import argparse
import json
from pathlib import Path

from personadistill.benchmark.evaluate import run

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=Path, default=Path(__file__).with_name("benchmark.yaml"))
    parser.add_argument("--ratings", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(run(args.config, ratings=args.ratings), ensure_ascii=False, indent=2))
