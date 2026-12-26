"""Index, validate and query this checkout. Python 3.9+, standard library only."""
import argparse
from collections import Counter
import json
import sys

import backlog
from catalog import ROOT, check_markdown, load_rules, load_sources, read, references, require

SUMMARY_FIELDS = ("id", "topic", "principle", "review_notes", "source_ids")
# How much a search term counts in the ID, topic, symptoms, principle and whole record
SEARCH_WEIGHTS = (20, 8, 5, 3, 1)


def render_files(rules, sources, disciplines):
    """Validate the whole kit and return every generated file by path."""
    check_markdown(rules, disciplines)
    files, research = backlog.build(sources)
    manifest = dict(
        research=research, schema_version=1, start="START.md", format="UTF-8 JSON Lines",
        rule_key="id", source_key="source_id", join="rule.source_ids[] -> source.source_id",
        sources="data/sources.jsonl", rule_count=len(rules), source_count=len(sources),
        source_access=dict(Counter(s["access_status"] for s in sources.values())),
        disciplines=disciplines, references=references(), fields="data/README.md")
    files["manifest.json"] = json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
    return files


def write_files(files):
    for path, text in files.items():
        (ROOT / path).write_text(text, encoding="utf-8")


def check_files(files):
    for path, text in files.items():
        require(read(path) == text, f"Stale {path}. Run python3 tools/kit.py --build")


def search(rules, query, domain=None):
    """Return the rules that contain every term, best match first."""
    terms = query.casefold().split()
    matches = []
    for key, rule in rules.items():
        if domain and key[5:7] != domain:
            continue
        fields = [key, rule["topic"], " ".join(rule["symptom"]), rule["principle"], json.dumps(rule, ensure_ascii=False)]
        fields = [field.casefold() for field in fields]
        if all(term in fields[-1] for term in terms):
            score = sum(weight for term in terms for weight, field in zip(SEARCH_WEIGHTS, fields) if term in field)
            matches.append((-score, key))
    return [rules[key] for _, key in sorted(matches)]


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?", help="Rule ID, source ID, or space-separated search terms")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--build", action="store_true", help="Rebuild the manifest and reading lists after edits")
    group.add_argument("--check", action="store_true", help="Validate data, IDs, relative links and generated files")
    parser.add_argument("--domain", help="Two-digit discipline ID")
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--full", action="store_true", help="Return complete rules with joined source details")
    args = parser.parse_args()
    args.query = (args.query or "").strip()
    if args.limit < 1:
        parser.error("--limit must be positive")
    if not (args.build or args.check or args.query or args.domain):
        parser.error("Supply a query, --domain, --check or --build")
    return args


def main():
    args = parse_args()
    sources = load_sources()
    rules, disciplines = load_rules(sources)
    if args.build or args.check:
        files = render_files(rules, sources, disciplines)
        (write_files if args.build else check_files)(files)
        print(f"OK: {len(rules)} rules, {len(sources)} sources, {len(disciplines)} disciplines")
        return
    require(not args.domain or args.domain in {d["id"] for d in disciplines}, f"Unknown discipline {args.domain}")
    record_id = args.query.upper()
    if record_id in sources:
        print(json.dumps(sources[record_id], ensure_ascii=False))
        return
    for rule in search(rules, args.query, args.domain)[:args.limit]:
        if args.full or record_id == rule["id"]:
            result = dict(rule, sources=[sources[s] for s in rule["source_ids"]])
        else:
            result = {field: rule[field] for field in SUMMARY_FIELDS}
        print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError) as error:
        sys.exit(f"{type(error).__name__}: {error}" if isinstance(error, KeyError) else str(error))
