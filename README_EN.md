# PersonaDistill.skill

![License](https://img.shields.io/badge/License-MIT-blue)
![Language](https://img.shields.io/badge/Language-中文%20%7C%20English-blue)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)
![Framework](https://img.shields.io/badge/Framework-Agent%20Skill-purple)

**Distill the patterns. Preserve the memories.**  
*Beyond linguistic imitation.*

[简体中文](README.md) · [User guide](docs/getting-started.md) · [PersonaSpec 1.0](docs/personaspec.md) · [Results](docs/benchmark-results.md)

V1.1.0 · LeonYIN-git · MIT · Python 3.10+

A reply can sound familiar because of who asked, what happened earlier and what the speaker believed at the time. PersonaDistill builds a portable historical profile from authorized conversations. It preserves uncertainty and changes of mind. Deterministic where possible. Generative where necessary. Verifiable by design.

## Start with an agent

Open [PROMPT.md](PROMPT.md) in a file-capable agent with this full project. Quick checks supplied files, asks only for missing authorization, speaker, dates and platform, then prepares, builds and verifies. Guided adds selection, evidence and runtime previews. Advanced accepts YAML, CLI options and agent-authored JSON. Switch modes without repeating confirmed choices.

For private work use a separate local folder. Names, nicknames and neighboring dialogue are preserved by default. Set interlocutor to prioritize exchanges with a particular speaker. Detected contact details are masked. Set anonymize to true for hashed identifiers. Review all identifiable details before any transfer.

## Chinese conversation support

The default guide, generated skill and system instructions use Simplified Chinese. A fictional speaker who initially wanted to study architecture later expressed doubts about late nights and then preferred urban ecology despite a teacher’s advice. The same query retrieves evidence for each of these stages at the corresponding cutoff. These are reference records, not model outputs.

Chinese column names and local dates are supported. Style examples preserve short replies, laughter, code switching and emoji. Historical retrieval suppresses greetings and uses adjacent turns and explicit reply references. The in-memory conversation can carry the previous question into a brief follow-up. Use --style to see tone examples separately.

## Quick start

Use a clean checkout or extracted project and an activated Python 3.10+ virtual environment. The commands below use only the fictional example. Install dependencies once. Core operation is offline.

```bash
python -m pip install ".[dev]"
personadistill retrieve --skill examples/fictional-persona/generated-skill --query "你以后还是想学建筑吗" --as-of 2024-05-01T00:00:00Z
personadistill retrieve --skill examples/fictional-persona/generated-skill --query "一起去看鸟？" --style
personadistill inspect --input examples/fictional-persona/source
personadistill prepare --config examples/fictional-persona/config.yaml
personadistill stats --input examples/fictional-persona/workspace
personadistill build --config examples/fictional-persona/config.yaml --model examples/fictional-persona/model.json
personadistill validate --skill examples/fictional-persona/workspace/persona-skill
personadistill retrieve --skill examples/fictional-persona/workspace/persona-skill --query "建筑" --as-of 2024-05-01T00:00:00Z
personadistill mock --skill examples/fictional-persona/workspace/persona-skill --query "一起去看鸟？"
personadistill privacy-scan --path examples/fictional-persona/workspace/persona-skill
personadistill package --skill examples/fictional-persona/workspace/persona-skill
personadistill benchmark --config benchmark/benchmark.yaml
python -m pytest -q
```

The new runtime is examples/fictional-persona/workspace/persona-skill. Existing builds and benchmark runs are protected. Use a fresh workspace for another run. For immediate inspection open [the prebuilt skill](examples/fictional-persona/generated-skill/README.md).

For your own data run personadistill init in an empty private folder. Edit config.yaml and confirm authorization. Follow [data preparation](docs/data-preparation.md) and the [CLI reference](docs/cli-reference.md). A capable agent can submit dated records using [the modeling protocol](references/persona-modeling.md). Without --model the builder produces searchable history, calculated statistics and explicitly empty semantic sections.

## How it works

| Layer | What runs |
| --- | --- |
| Import and preparation | JSON, JSONL, CSV, tabbed TXT and bounded ZIP. Normalize, isolate incomplete rows, deduplicate, filter dates and split whole conversations. |
| Cognitive Modeling | Check dated beliefs, conditions, preferences, trade-offs, outside influences, changes and relationships against reference IDs. Review semantic meaning separately. |
| PersonaSpec | Validate schemas, source pointers, statistics, allowed files and SHA-256 hashes. Keep test answers outside the generated runtime. |
| Runtime | Rank local keyword matches, cited passages and shared context. Keep session history and feedback separate. |
| Cross-Model Compatibility | GPT, DeepSeek, Claude, Codex and Generic request formats share one evidence layer. Mock and callable interfaces work locally. Live integrations are untested. |

See [architecture](docs/architecture.md), [runtime](docs/runtime-guide.md), [evaluation](docs/evaluation-methodology.md) and [limitations](docs/limitations.md). No built-in paid provider, vector search or multimedia extraction.

## Verification

91 local tests passed. The fictional build selected 18 reference messages and verified 36 files. A–E Mock produced 30 responses and 60 blind pairs. Human scoring and real LLM benchmark are **Not Run**. No fidelity ranking is claimed.

## Privacy and ethics

Use authorized material only. Software cannot prove authorization or fully anonymize personal stories. Withdrawal invalidates tracked local derivatives only. Distributed copies need separate action. Simulation cannot speak for a real person’s present thoughts or feelings. See [data governance](docs/data-governance.md).

## Acknowledgements and license

Thanks to [前任.skill](https://github.com/therealXiaomanChu/ex-skill) for the related persona-skill exploration and [TraceMemo](https://github.com/Wxw-Gu/TraceMemo) for local conversation export. For WeChat, consider its [JSON or CSV export](https://github.com/Wxw-Gu/TraceMemo/blob/main/docs/user-guide/export.md). Mapping is tested with synthetic data only. Real exports await verification.

[MIT License](LICENSE) · Copyright 2026 LeonYIN-git
