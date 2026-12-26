"""Load and validate the rules, sources and Markdown files of this checkout."""
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

ACCESS_STATUSES = ("full", "partial", "inaccessible")
RULE_TEXT_FIELDS = ("domain", "topic", "principle", "evidence_type", "original_confidence", "original_authority")
RULE_LIST_FIELDS = ("applies_when", "symptom", "diagnostic", "adjustment", "verification", "exceptions",
                    "tradeoffs", "source_ids", "locators", "review_notes")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def records(path):
    """Yield one object per line of a JSON Lines file."""
    for line_no, text in enumerate(read(path).splitlines(), 1):
        try:
            yield json.loads(text)
        except ValueError as error:
            raise ValueError(f"{path}:{line_no}: {error}") from error


def markdown_title(path):
    for line in read(path).splitlines():
        if line.startswith("# "):
            return line[2:]
    raise ValueError(f"{path}: missing a # title")


def load_sources():
    sources = {}
    for source in records("data/sources.jsonl"):
        key = source["source_id"]
        require(re.fullmatch(r"SRC-\d{4}", key) and key not in sources, f"Invalid or duplicate {key}")
        require(source["title"] and source["access_status"] in ACCESS_STATUSES, f"{key}: title or access_status")
        sources[key] = source
    require(sources, "Empty source catalog")
    return sources


def check_rule(rule, sources):
    key = rule["id"]
    for field in RULE_TEXT_FIELDS:
        require(isinstance(rule[field], str) and rule[field].strip(), f"{key}: {field}")
    for field in RULE_LIST_FIELDS:
        require(isinstance(rule[field], list) and all(isinstance(x, str) for x in rule[field]), f"{key}: {field}")
    require(rule["source_ids"] and set(rule["source_ids"]) <= sources.keys(), f"{key}: unresolved source")


def load_rules(sources):
    """Return every rule by ID, and one summary per discipline."""
    rules, disciplines = {}, []
    for path in sorted((ROOT / "data").glob("[0-9][0-9].jsonl")):
        code, file, guide = path.stem, f"data/{path.name}", f"guides/{path.stem}.md"
        rows = list(records(file))
        require(rows, f"Empty {file}")
        for rule in rows:
            key = rule["id"]
            require(re.fullmatch(rf"RULE-{code}-\d{{3}}", key) and key not in rules, f"Invalid or duplicate {key}")
            check_rule(rule, sources)
            rules[key] = rule
        disciplines.append(dict(id=code, title=markdown_title(guide), guide=guide, rules=file, count=len(rows)))
    require(disciplines, "Empty rule catalog")
    return rules, disciplines


def check_markdown(rules, disciplines):
    """Check relative links, and that the guides cite exactly the rules that exist."""
    guides = {f"guides/{path.name}" for path in (ROOT / "guides").glob("*.md")}
    require({d["guide"] for d in disciplines} == guides, "Guide and data files differ")
    cited = set()
    for path in ROOT.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if not target.startswith(("http:", "https:", "#")):
                require((path.parent / target.split("#")[0]).is_file(), f"{path}: {target}")
        if path.parent.name == "guides":
            cited.update(re.findall(r"RULE-\d{2}-\d{3}", text))
    require(cited == rules.keys(), f"Guide index mismatch: {sorted(cited ^ rules.keys())}")


def references():
    files = [f"reference/{path.name}" for path in sorted((ROOT / "reference").glob("*.md"))]
    return [dict(title=markdown_title(file), path=file) for file in files]
