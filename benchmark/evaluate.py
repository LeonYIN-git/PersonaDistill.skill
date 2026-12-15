"""Run the local mock protocol against the configured prepared skill."""

import argparse
import json
from pathlib import Path

from personadistill.benchmark.evaluate import run

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=Path, default=Path(__file__).with_name("benchmark.yaml"))
    print(json.dumps(run(parser.parse_args().config), ensure_ascii=False, indent=2))
