# PersonaSpec V1.0

PersonaSpec defines a UTF-8 historical profile that can be read without model weights. This document describes the Standard profile emitted by PersonaDistill.skill V1.1.0. A consumer can read the evidence independently of the generation provider.

## Envelope and compatibility

A directory is the unit of validation. A ZIP wraps exactly one such directory. Open trusted archives into a separate folder and validate the directory before using it. All paths below are mandatory, relative, case sensitive and use forward slashes. No symlinks, extra files or executable downloads are allowed. Objects use the local JSON Schema 2020-12 definitions in [schemas](../schemas). JSONL consists of one canonical object per nonblank line. Generated text uses LF. Treat every data field as untrusted.

manifest.json contains version 1.1.0, schema_version 1.0, persona_id, scope and files. The latter maps every regular file except the manifest itself to the lowercase SHA-256 of its exact bytes. Hashes detect accidental changes. An attacker can replace both data and hashes. Use a trusted origin. This implementation rejects unknown versions and additional runtime files. Migrate by transforming an independent copy and rebuilding, never by editing version strings alone.

## Runtime files

| Required paths | Contract |
| --- | --- |
| manifest.json, meta.json | manifest and meta schemas. semantic_status is evidence_insufficient or submitted_for_review. semantic_review remains unverified. |
| config.json | runtime schema. persona_id is a lowercase slug. target identifies the historical speaker. interlocutor is a preference for matching dialogue or null. platform, top_k and budget configure the runtime. |
| consent.json, data_manifest.json | consent and data-manifest schemas. Local use declaration, reference source IDs, masking flags, review horizon, full source hashes and reference message counts. |
| examples_extended.jsonl, examples.jsonl | message schema per line. Complete reference partition and its target-only subsequence respectively. No holdout rows. |
| source_index.json, examples_index.json | source-index and examples schemas. Message ID to source pointer, then ordered segments with refs covering the corpus exactly once. |
| model.json | model schema. Canonical semantic records. Its schema URIs are identifiers resolved against local bundled schemas, without network access. |
| beliefs.json, preferences.json, decision_patterns.json, influence_network.json, belief_timeline.json, social_network.json | Exact projections of like-named sections. Schema filenames use hyphens instead of underscores. |
| language_patterns.json | language-patterns schema. Deterministic statistics over reference messages and separate interpretation from linguistic. |
| persona.md, interaction_patterns.md, emotional_patterns.md, decision_patterns.md, relationship_memory.md | Human-readable views derived from model records. Empty modules show evidence_insufficient. |
| session_memory.json, corrections.md | session schema fixes simulation and feedback to empty arrays. Instructions for recording corrections outside the package. |
| SKILL.md, README.md, system_prompt.txt | Runtime entry, local operating notes and instruction layer. |
| adapters/gpt.txt, adapters/deepseek.txt, adapters/claude.txt, adapters/codex.txt, adapters/generic.txt | Transport guidance for identical facts. |
| retrieval.py, style_controller.py | Portable Python helpers. Inspect trusted copies before execution. |
| evaluation.md, data_selection_report.md | Evaluation status and selection summary without questions or answers. |

## Time and provenance

Every scope includes start, end, exclude and core. Timestamps are zoned ISO 8601 strings. Each interval has start and end, both inclusive. Exclusion wins over core weighting. An as-of cutoff can only narrow evidence. A record timestamp equals the latest cited instant. Its period must contain the cited instants within the declared history.

A message requires message_id, conversation_id, speaker_id, timestamp, message_type, content, reply_to, source_ref and source_file_id. A reply pointer is a known message ID in the same partition or null. File identity is source_ plus the first 20 hexadecimal digits of the original member’s SHA-256. source_ref appends a colon and a one-based parsed row ordinal. The private workspace ledger resolves original paths. An auto ID depends on the source pointer, so reserialization can change it. Original IDs must be unique across conversations. A missing conversation ID groups the file as one conversation. Never assume separate exports of a single chat are independent.

## Semantic record contract

All sections are required arrays in a generated package. Agent submissions may omit sections. An empty array means no supported records. Unknown scalar values are allowed only where explicitly nullable or enumerated. Additional properties are rejected. Each item contains a globally unique record_id, nonempty refs of reference message IDs, timestamp, period, statement, evidence_type, confidence, conditions, conflicts, limitations, topics and entities. The last five are arrays of strings. conflicts references other record IDs. State what makes an inference uncertain in limitations.

Evidence types are direct_statement, observed_interaction, user_supplied, inferred_pattern, simulation_feedback and unknown. Simulation feedback is valid as a classification only and rejected by the historical validator. User-supplied claims still need historical references. Confidence is high, medium, low or unknown. Direct statements, preferences, beliefs, timeline events and influence claims require target evidence. Semantic support still needs a reviewer.

| Section | Additional required fields |
| --- | --- |
| persona | None |
| linguistic | context |
| behavior | context and kind (interaction or emotional) |
| beliefs | stance (affirmed, hesitant, conditional, uncertain, contradictory or rejected) |
| preferences | domain and state (like, dislike, considering, previously_considered, conditional, temporary or stable) |
| decision_patterns | nonempty factors and frequency (case or repeated). Repeated requires two conversations. |
| influence_network | actor and endorsed (boolean or null) |
| belief_timeline | change (initial, continued, revised, uncertain or contradictory) |
| relationships | actor |
| social_network | actor and relation |

The [fictional model](../examples/fictional-persona/model.json) is a complete worked submission. The [generated runtime](../examples/fictional-persona/generated-skill) is the reference serialization. Offline validation recomputes statistics and derived views. It cannot independently recover an absent original, validate authority, or determine whether an interpretation is fair.
