# Design Kit

A field guide for reviewing games, interfaces and visual work with an AI agent. Start with a problem you can observe. Trace it to a likely cause, make a small change and check the result against the same moment.

**[Start a review](START.md)** · [Machine-readable index](manifest.json) · [Books and documents](research/BOOKS.md) · [YouTube](research/YOUTUBE.md) · [Research backlog](research/README.md)

## Use it in a project

Copy the repository into a folder named `design-kit` inside your project. Leave out its nested `.git` directory when copying. For an occasional review, just point your agent to this repository. No dependencies are required to read the guides.

> Read design-kit/START.md and see what needs work here.

That requests findings. To authorize an implementation pass, add “Fix the highest-impact issues you can verify.” The agent should identify what already works, connect each finding to an observed symptom and say which checks still require playtesting or hardware.

## Pick a discipline

| Art and presentation | Play and interaction |
|---|---|
| [01 · Color, value and composition](guides/01.md) | [04 · Controls, feel and camera](guides/04.md) |
| [02 · Characters and creatures](guides/02.md) | [08 · Interface and accessibility](guides/08.md) |
| [03 · Animation](guides/03.md) | [09 · Level design and pacing](guides/09.md) |
| [05 · Environments](guides/05.md) | [10 · Sound and music](guides/10.md) |
| [06 · Lighting and materials](guides/06.md) | [11 · Systems and narrative](guides/11.md) |
| [07 · Visual effects](guides/07.md) | [12 · Performance and reliability](guides/12.md) |

For problems that span disciplines, use the [comparison tests](reference/connections.md). Additional references cover [layout and spacing](reference/layout.md), [theme park design](reference/places.md), [image production](reference/images.md) and [evidence limits](reference/evidence.md).

## Retrieve a specific rule

Agents can read [llms.txt](llms.txt) and [manifest.json](manifest.json), select a discipline and parse only its JSON Lines file. Every rule has a stable ID, symptoms, diagnostic questions, possible changes, verification steps, tradeoffs, exceptions and links to source records through IDs. The [field guide to the data](data/README.md) explains the join.

The optional lookup tool uses Python 3.9+ with no external packages. Run these commands from the repository root.

```sh
python3 tools/kit.py "coyote" --limit 3
python3 tools/kit.py RULE-04-009
python3 tools/kit.py --domain 08 "focus" --full
python3 tools/kit.py SRC-0004
```

Results are JSON Lines. Exact rule IDs return the complete record with its sources. Keyword search matches all supplied terms and returns short records unless you pass `--full`.

## Keep it useful

[Update the research queues](research/README.md) when a book, paper or video becomes available. Add original findings with precise locators and preserve existing IDs. Keep confidential material, full third-party books and transcripts out of the repository. The source catalog includes partial and unavailable references. A citation alone does not establish that someone read the whole work.

After editing Markdown or JSONL, regenerate the indexes, validate and review the diff.

```sh
python3 tools/kit.py --build
python3 tools/kit.py --check
git diff
```

The checks cover file references, rule IDs, source joins, guide coverage and generated indexes. They do not verify external links, interpretation or current platform policies.
