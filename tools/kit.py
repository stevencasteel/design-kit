"""Index, validate and query this checkout. Python 3.9+, standard library only."""
import argparse
from backlog import render
from collections import Counter
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def records(path):
    for line_no, text in enumerate(read(path).splitlines(), 1):
        try:
            yield json.loads(text)
        except ValueError as error:
            raise ValueError(f"{path}:{line_no}: {error}") from error


def require(condition, message):
    if not condition:
        raise ValueError(message)


def title(path):
    return next(s[2:] for s in read(path).splitlines() if s.startswith("# "))


def index():
    sources = {}
    rules = {}
    sections = []
    for s in records("data/sources.jsonl"):
        key = s["source_id"]
        require(re.fullmatch(r"SRC-\d{4}", key) and key not in sources, f"Invalid or duplicate {key}")
        require(s["title"] and s["access_status"] in ("full","partial","inaccessible"), key)
        sources[key] = s
    for path in sorted((ROOT / "data").glob("[0-9][0-9].jsonl")):
        code = path.stem
        guide = f"guides/{code}.md"
        file = path.relative_to(ROOT).as_posix()
        rows = list(records(file))
        require(rows, f"Empty {file}")
        for row in rows:
            key = row["id"]
            require(re.fullmatch(f"RULE-{code}-[0-9]{{3}}", key) and key not in rules, f"Invalid or duplicate {key}")
            for f in "domain topic principle evidence_type original_confidence original_authority".split():
                require(isinstance(row[f], str) and row[f].strip(), f"{key}: {f}")
            for f in "applies_when symptom diagnostic adjustment verification exceptions tradeoffs source_ids locators review_notes".split():
                require(isinstance(row[f], list) and all(isinstance(x,str) for x in row[f]), f"{key}: {f}")
            require(row["source_ids"] and set(row["source_ids"]) <= sources.keys(), f"{key}: unresolved source")
            rules[key] = row
        sections.append(dict(id=code, title=title(guide), guide=guide, rules=file, count=len(rows)))
    require(sections and sources, "Empty catalog")
    require({s["guide"] for s in sections} == {p.relative_to(ROOT).as_posix() for p in (ROOT/"guides").glob("*.md")}, "Guide and data files differ")
    refs = []
    for p in sorted((ROOT / "reference").glob("*.md")):
        file = p.relative_to(ROOT).as_posix()
        refs.append(dict(title=title(file), path=file))
    seen = set()
    for p in ROOT.rglob("*.md"):
        text = p.read_text(encoding="utf-8")
        for target in re.findall(r'\]\(([^)]+)\)', text):
            if not target.startswith(("http:", "https:", "#")):
                require((p.parent / target.split("#")[0]).is_file(), f"{p}: {target}")
        if p.parent.name == "guides":
            seen.update(re.findall(r"RULE-\d{2}-\d{3}", text))
    require(seen == rules.keys(), f"Guide index mismatch: {seen ^ rules.keys()}")
    historical = json.loads(read("research/historical-leads.json"))
    generated, research = render(records, require, sources, historical)
    manifest = dict(research=research, schema_version=1, start="START.md", format="UTF-8 JSON Lines",
                    rule_key="id", source_key="source_id", join="rule.source_ids[] -> source.source_id",
                    sources="data/sources.jsonl", rule_count=len(rules), source_count=len(sources),
                    source_access=dict(Counter(s["access_status"] for s in sources.values())),
                    disciplines=sections, references=refs, fields="data/README.md")
    return manifest, rules, sources, generated


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("query", nargs="?", help="Rule ID, source ID, or space-separated search terms")
    group = ap.add_mutually_exclusive_group()
    group.add_argument("--build", action="store_true", help="Rebuild manifest.json after edits")
    group.add_argument("--check", action="store_true", help="Validate data, IDs, relative files and manifest")
    ap.add_argument("--domain", help="Two-digit discipline ID")
    ap.add_argument("--limit", type=int, default=5)
    ap.add_argument("--full", action="store_true", help="Return complete rules with joined source details")
    args = ap.parse_args()
    manifest, rules, sources, generated = index()
    if args.build or args.check:
        rendered = json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
        generated["manifest.json"] = rendered
        for path, text in generated.items():
            if args.build:
                (ROOT / path).write_text(text, encoding="utf-8")
            else:
                require(read(path) == text, f"Stale {path}. Run python3 tools/kit.py --build")
        print(f"OK: {len(rules)} rules, {len(sources)} sources, {len(manifest['disciplines'])} disciplines")
        return
    if args.limit < 1:
        ap.error("--limit must be positive")
    if args.domain and args.domain not in {d["id"] for d in manifest["disciplines"]}:
        ap.error("Unknown discipline")
    q = (args.query or "").strip()
    if not q and not args.domain:
        ap.error("Supply a query, --domain, --check or --build")
    if q.upper() in sources:
        print(json.dumps(sources[q.upper()], ensure_ascii=False))
        return
    terms = q.casefold().split()
    matches = []
    for key, row in rules.items():
        if args.domain and key[5:7] != args.domain:
            continue
        fields = [key, row["topic"], " ".join(row["symptom"]), row["principle"], json.dumps(row, ensure_ascii=False)]
        fields = [f.casefold() for f in fields]
        if all(t in fields[-1] for t in terms):
            score = sum(weight for t in terms for weight, field in zip([20,8,5,3,1], fields) if t in field)
            matches.append((-score, key))
    for _, key in sorted(matches)[:args.limit]:
        row = rules[key]
        if args.full or q.upper() == key:
            result = dict(row, sources=[sources[s] for s in row["source_ids"]])
        else:
            result = {f:row[f] for f in ["id","topic","principle","review_notes","source_ids"]}
        print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError) as e:
        sys.exit(str(e))
