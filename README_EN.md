# PersonaDistill.skill · Persona Distillation

> "So, do you still feel the same way?"

**Over eight months, 37,000 messages, and countless beautiful memories.**

![License](https://img.shields.io/badge/License-MIT-blue)
![Language](https://img.shields.io/badge/Language-中文%20%7C%20English-blue)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)
![Framework](https://img.shields.io/badge/Framework-Agent%20Skill-purple)
![Version](https://img.shields.io/badge/Version-1.1.0-blue)

While revisiting old conversations, I noticed something rather interesting.

There were certain questions I had asked the same person more than once.

Questions about interests, the future, and decisions that had yet to be made. When the same topics came up again some time later, the answers were not necessarily the same.

What if, one day, I entrusted these conversations to AI? Could it understand the connections between those answers, rather than merely imitate the way someone speaks?

PersonaDistill was born from this thought.

[Try It Out](#try-it-out) · [User Guide](docs/getting-started.md) · [Privacy](#on-privacy) · [简体中文](README.md)

## Latest Development Update

> **2026.12.16 — Preliminary Real-Model Testing with DeepSeek**

PersonaDistill has begun preliminary persona simulation testing in a real large language model environment.

During initial testing with DeepSeek, the generated Persona Skill exhibited a degree of perceived similarity in linguistic style and conversational experience that exceeded the developer's expectations.

Some responses carried a sense of familiarity that I had not experienced in quite some time.

This marks an important step towards moving PersonaDistill beyond its engineering prototype and exploring its application in real language model environments. It also provides further motivation to investigate historical evidence retrieval, cognitive modelling, and consistency in persona expression.

These preliminary findings remain qualitative observations made by the developer. They have not yet been validated through systematic quantitative evaluation, independent blind human assessment, or comprehensive cross-model experiments.

To protect personal privacy, the original conversation records, persona profiles, and complete testing transcripts are not publicly available.

The next phase of development will focus on:

- Real-world large language model evaluation
- Historical belief consistency
- Cross-model comparative experiments
- Independent blind human assessment

## Who Would You Like to Talk to Again?

It could be anyone.

- Someone you once loved.
- A friend you haven't spoken to in years.
- Someone who accompanied you through part of your life.
- A version of yourself from another time.
- A fictional character.

**PersonaDistill.skill** is an open-source AI persona distillation framework that transforms authorised historical conversation records into interactive Persona Agent Skills.

It draws upon the way someone once spoke to you, their linguistic habits, the experiences you shared, and the different answers they gave at different moments in time.

You can continue the conversation, or pause at any moment and ask:

> "What did they actually say about this back then?"

## Beyond Linguistic Imitation

A person cannot be defined by a handful of catchphrases, personality labels, or fixed beliefs.

Our thoughts evolve over time. We make different choices under different circumstances, and we may hold interests and preferences that appear contradictory.

If AI merely learns how someone speaks without understanding the historical context behind their expressions, what it reconstructs may be little more than the surface of their language.

PersonaDistill seeks to go beyond linguistic imitation by exploring evidence-based modelling of historical human expressions.

## Revisiting an Old Conversation

*The following conversation is entirely fictional. It illustrates the design philosophy of PersonaDistill and does not represent any real individual or authentic private messages.*

### Talking About the Future

> **Me** — What do you want to study in the future?
>
> **Them** — Architecture, probably
>
> **Them** — I've always found design interesting

Some time later, the same topic comes up again.

> **Me** — Are you still planning to study architecture?
>
> **Them** — Probably
>
> **Them** — But I've also been looking into urban planning recently
>
> **Them** — I haven't completely decided yet

Later, they express some thoughts about their future career.

> **Them** — I still want to do something I enjoy
>
> **Them** — But I have to think about getting a job afterwards too

### What If I Asked Again Today?

> Have you considered any other directions?

If the model were given nothing more than the statement *"They like architecture,"* it might generate a negative answer on their behalf.

However, the historical conversations reveal something more nuanced than a simple persona label.

Someone can enjoy architecture while also being interested in urban planning. They can aspire to pursue a passion while remaining concerned about their future employment prospects.

These thoughts are not necessarily contradictory.

I want a Persona Skill to retrieve relevant historical expressions and distinguish the time and context in which they appeared, rather than make assumptions based on a handful of static labels.

As for what decision they eventually made, if the historical records provide no answer, the model should not invent one.

This is why PersonaDistill introduces cognitive modelling and historical evidence retrieval.

**The same person, at different moments in time, may have different answers.**

## Core Capabilities

### 01 · Linguistic Style Distillation

Analyse linguistic characteristics within historical conversation records, including:

- Vocabulary and frequently used expressions
- Tone and punctuation
- Message length and sentence structure
- Conversational rhythm
- Context-dependent communication patterns

The objective is not simply to remember what someone said, but to understand how they typically expressed themselves.

### 02 · Cognitive Modelling

Organise historically expressed beliefs, interests, preferences, decisions, and considerations into structured persona profiles.

Distinguish between:

- Explicitly expressed beliefs
- Context-dependent attitudes
- Previously considered alternatives
- Changes in preferences over time
- Inferences lacking sufficient supporting evidence

Cognitive modelling refers to the modelling of documented historical expressions, not the reconstruction of a person's actual thoughts or consciousness.

### 03 · Temporal Anchoring

Associate historical beliefs and expressions with their corresponding temporal context.

Support evidence retrieval within a specified historical time boundary, helping prevent information from later periods from being incorrectly introduced into earlier conversations.

People change, and their past expressions belong to particular moments in time.

### 04 · Evidence-Based Retrieval

When a conversation involves specific historical beliefs, preferences, or shared experiences, the system can retrieve relevant historical records to provide supporting evidence.

When sufficient evidence is unavailable, uncertainty should be preserved rather than replaced with fabricated memories.

### 05 · Cross-Model Adaptation

Reduce the dependence of Persona Skills on any particular large language model through structured persona profiles and model-specific adapters.

The project provides adaptation formats for:

- GPT
- DeepSeek
- Claude
- Codex
- Generic language models

The objective is to make it possible to return to the same historical conversation and retrieve the same evidence, even when using a different language model.

Actual cross-model consistency remains subject to further experimental evaluation.

## Engineering Architecture

PersonaDistill V1.1.0 adopts a modular software architecture that separates data processing, persona modelling, runtime retrieval, privacy management, and evaluation.

```text
PersonaDistill.skill/
├── PROMPT.md
├── SKILL.md
├── personadistill/
│   ├── importers/
│   ├── processing/
│   ├── modeling/
│   ├── runtime/
│   ├── validation/
│   ├── privacy/
│   └── benchmark/
├── schemas/
├── references/
├── templates/
├── benchmark/
├── tests/
├── examples/
├── docs/
├── pyproject.toml
├── IMPLEMENTATION_REPORT.md
├── CHANGELOG.md
└── LICENSE
```

### System Workflow

```mermaid
flowchart TD
    A[Authorised Historical Conversations] --> B[Data Cleaning and Normalisation]
    B --> C[Historical Conversation Analysis]
    C --> D[Linguistic Style Distillation]
    C --> E[Cognitive Modelling]
    C --> F[Temporal and Historical Evidence]
    D --> G[PersonaSpec Profile]
    E --> G
    F --> G
    G --> H[Persona Skill]
    H --> I[Historical Evidence Retrieval]
    H --> J[Cross-Model Adaptation]
    I --> K[Persona Conversation]
    J --> K
```

By combining structured persona profiles, standalone retrieval scripts, and model-specific adapters, the project establishes a foundation for the reuse, maintenance, and portability of Persona Skills.

Semantic interpretation is performed by a capable AI agent or a human reviewer, while the Python framework handles data processing, structured output, retrieval, validation, and other deterministic operations.

## Try It Out

You can start with the [fictional persona example](examples/fictional-persona/README.md) included in this repository.

The example contains no authentic private conversation records. Its historical retrieval demonstration requires no API key.

```bash
python3 examples/fictional-persona/generated-skill/retrieval.py "你以后还是想学建筑吗" --as-of 2024-05-01T00:00:00Z
```

The example query means:

> "Do you still want to study architecture in the future?"

This command demonstrates how relevant historical expressions and their supporting evidence can be retrieved within a specified temporal boundary.

Before using your own conversation records, please ensure that you have appropriate authorisation and refer to the [User Guide](docs/getting-started.md) to prepare your materials.

### Technical Documentation

- [System Architecture](docs/architecture.md)
- [PersonaSpec Specification](docs/personaspec.md)
- [CLI Reference](docs/cli-reference.md)
- [Evaluation Methodology](docs/evaluation-methodology.md)
- [Benchmark Results](docs/benchmark-results.md)
- [Implementation Report](IMPLEMENTATION_REPORT.md)
- [Known Limitations](docs/limitations.md)

## On Privacy

**Memories deserve to be preserved. Privacy deserves to be respected.**

PersonaDistill should only be used with appropriately authorised historical materials.

Before publishing or sharing a generated persona profile, carefully review names, nicknames, contact information, shared experiences, and any other details that could potentially identify a real individual.

The technical demonstrations included in the current repository use fictional personas and fictional conversation data, rather than the authentic private messages associated with the project's original inspiration.

A Persona Skill models limited historical expressions. It does not represent someone's present thoughts, feelings, or intentions.

Do not use this project for impersonation, deception, harassment, or stalking.

Anonymisation cannot guarantee the complete elimination of re-identification risks. Users remain responsible for the collection, processing, storage, and disclosure of personal data.

## Current Development Status

PersonaDistill remains an early-stage, experimental open-source project.

The project has established foundational workflows for data processing, persona profile generation, historical evidence retrieval, automated testing, and evaluation.

Evaluation using real large language models, human blind assessments, and large-scale conversation datasets remains an important direction for future research.

### Research Questions

The project aims to investigate:

- Can historical evidence retrieval reduce factual hallucinations in persona simulations?
- Can cognitive modelling improve the consistency of historically expressed beliefs?
- Can temporal anchoring reduce the incorrect mixing of information from different historical periods?
- Can a structured persona profile be transferred effectively across different language models?

Developers and researchers interested in AI persona modelling, digital memory, Agent Skills, and related technologies are welcome to participate in discussions and contribute to the project.

## Acknowledgements & Licence

Thanks to [前任.skill](https://github.com/therealXiaomanChu/ex-skill) for its exploration of persona style distillation and for providing early inspiration for this project.

Thanks also to [TraceMemo（迹忆）](https://github.com/Wxw-Gu/TraceMemo) for its contributions to historical WeChat conversation export.

Third-party projects remain subject to their respective licences.

[V1.1.0 · Python 3.10+](pyproject.toml) · [MIT License](LICENSE) · [LeonYIN-git](https://github.com/LeonYIN-git)

---

## A Final Note

Over eight months, 37,000 messages, and countless beautiful memories.

Perhaps these are the traces that the time we once shared has left behind in the digital world.

Human memory is a peculiar thing. I can barely remember the mathematical formulas I learnt in class, yet I still remember the breeze of that summer, the conversations that seemed insignificant at the time, and countless moments that once felt entirely ordinary.

Back then, I thought there would always be more time. Only later did I realise that those ordinary moments were perhaps the most precious parts of the story.

PersonaDistill began with a deeply personal thought.

If I were to entrust those old conversations to AI, how many details of the past could it reconstruct?

From linguistic patterns to personal beliefs, from shared memories to cognitive modelling, an idea born out of emotion gradually evolved, through countless iterations, into an exercise in engineering and reason.

Of course, 37,000 messages may constitute a substantial dataset, but they can never define an entire person.

An algorithm can retrieve the words that were once spoken, but it can never answer the questions that were left unanswered.

Technology can preserve memories, but it cannot turn back time.

Perhaps the meaning of this project lies not in bringing someone back, but in exploring how humanity's most intricate, delicate, and easily faded memories might be preserved through technology.

There will be other summers. The wind will continue to wander through familiar streets.

But the summer that once belonged to us now has a timestamp of its own.

**Distill the patterns. Preserve the memories.**
