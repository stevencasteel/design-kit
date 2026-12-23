# Reading a rule

[Start](../START.md) · [Scope corrections](../reference/evidence.md)

Each line in a numbered file is one JSON object. Match the middle digits of a rule ID to the file. Use a text search for the full ID inside that file. Read the entire matching line, especially `applies_when`, `review_notes`, `exceptions` and `tradeoffs`. For a cross-reference to a different discipline, use that rule’s own middle digits.

Use `symptom` and `diagnostic` to test a cause before trying `adjustment`. Use `verification` to plan a comparison. For provenance, match `source_ids` to `source_id` in [sources.jsonl](sources.jsonl). The rule’s `locators` identify relevant passages. The catalog distinguishes inspected material from metadata. Do not load the whole catalog for one question.

The original authority, evidence type and confidence are editorial labels from the supplied library. They do not override a project brief, live evidence or a primary source. This folder contains data only. No scripts or dependencies are needed.

| File | Discipline | Records |
|---|---|---:|
| [01](01.jsonl) | Color, value, composition and graphic design | 26 |
| [02](02.jsonl) | Character, creature and crowd design | 24 |
| [03](03.jsonl) | Animation and motion | 28 |
| [04](04.jsonl) | Controls, game feel and camera | 27 |
| [05](05.jsonl) | Environments, architecture and worldbuilding | 28 |
| [06](06.jsonl) | Lighting, rendering and materials | 26 |
| [07](07.jsonl) | Visual effects and combat readability | 25 |
| [08](08.jsonl) | Interface, typography and accessibility | 30 |
| [09](09.jsonl) | Level design, guidance and pacing | 29 |
| [10](10.jsonl) | Sound, music and feedback | 26 |
| [11](11.jsonl) | Gameplay systems, player motivation and narrative | 28 |
| [12](12.jsonl) | Performance, reliability and persistence | 28 |

## Field contract

Each rule has a string `id` in the form RULE-DD-NNN. DD selects the discipline. Identifiers stay fixed when content is revised. Do not reuse deleted IDs.

| Fields | Type | Use |
|---|---|---|
| domain, topic, principle | string | Identify the discipline, search term and advice. |
| applies_when, symptom, diagnostic | arrays of strings | Confirm relevance to an observed condition. |
| adjustment, verification, exceptions, tradeoffs, review_notes | arrays of strings | Evaluate a change and identify constraints. |
| source_ids, locators | arrays of strings | Join by ID. Locators are prose and may mention several sources. Do not assume positional correspondence. |
| original_authority, evidence_type, original_confidence | string | Preserve the original research assessment. |

Sources use `source_id` in the form SRC-NNNN. `canonical_url` and `inspected_url` may be null or different. Read `material_reviewed` and `locators` alongside `access_status` (full, partial or inaccessible). The status refers to that catalog record. An accessible article about a book does not mean the book itself was available. Some sources are background reading without a linked rule.
