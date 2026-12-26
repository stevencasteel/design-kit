"""Validate the research queues and render the public reading lists from them."""
from collections import Counter
import json
import re

from catalog import read, records, require

# Queue name -> (record key, field with linked IDs)
QUEUES = {
    "publications": ("id", "lead_ids"),
    "youtube": ("id", "source_ids"),
    "web": ("id", "lead_ids"),
    "leads": ("lead_id", "source_ids"),
}
PRIORITIES = ("high", "medium", "low")
VIDEO_SECTIONS = {
    "unreviewed": "Still to review",
    "partial": "Partial coverage",
    "compilation": "Covered through a compilation",
    "reviewed": "Previously reviewed",
}
BOOKS_INTRO = [
    "# Books and documents",
    "[All queues](README.md) · [Editable records](publications.jsonl)",
    "Read by priority. Access describes the original research pass. Open items still need a direct reading or a "
    "distillation of the missing material. Restricted items are tracked for scope only. Use public documentation and "
    "keep confidential material out of the repository. Full records include editions, substitutes and specific questions.",
]
VIDEOS_INTRO = [
    "# YouTube research",
    "[All queues](README.md) · [Editable records and access notes](youtube.jsonl)",
    "Coverage reflects the original research. A reviewed transcript can support spoken claims while leaving visual "
    "demonstrations unchecked. Check the notes before repeating work. Record timestamps and flag whether you inspected "
    "the footage, captions, or descriptions. Different uploads may cover the same talk.",
]
CELL_ESCAPES = str.maketrans({"|": "&#124;", "<": "&lt;", ">": "&gt;", "[": "&#91;", "]": "&#93;"})


def check_ids(values, location):
    require(isinstance(values, list) and all(isinstance(v, str) and v.strip() for v in values),
            f"{location}: expected an array of nonempty ID strings")
    require(len(values) == len(set(values)), f"{location}: duplicate linked ID")


def load_queue(name, sources):
    key, link_field = QUEUES[name]
    rows, seen = list(records(f"research/{name}.jsonl")), set()
    for row in rows:
        record_id = row.get(key)
        require(isinstance(record_id, str) and record_id.strip(), f"{name}: invalid {key}")
        require(record_id not in seen, f"{name}: duplicate {record_id}")
        seen.add(record_id)
        check_ids(row.get(link_field), f"{name} {record_id} {link_field}")
        if link_field == "source_ids":
            for source in row[link_field]:
                require(source in sources, f"{name} {record_id}: unknown source {source}")
    return rows


def check_leads(rows, leads, historical):
    """Every linked lead must exist or be listed as historical, and every historical link must still be needed."""
    require(isinstance(historical, dict), "historical-leads.json: expected an object")
    for lead, entries in historical.items():
        require(entries, f"Empty historical entry for {lead}")
        check_ids(entries, f"historical-leads.json {lead}")
    exceptions = {(lead, entry) for lead, entries in historical.items() for entry in entries}
    known = {row["lead_id"] for row in leads}
    unknown = {(lead, row["id"]) for row in rows for lead in row["lead_ids"] if lead not in known}
    require(unknown <= exceptions, f"Unknown lead links: {sorted(unknown - exceptions)}")
    require(exceptions <= unknown, f"Remove stale historical lead links: {sorted(exceptions - unknown)}")


def cell(text):
    return " ".join(text.split()).translate(CELL_ESCAPES)


def link(title, url):
    if not url:
        return cell(title)
    require(re.match(r"https?://", url), f"Invalid URL for {title}")
    return f"[{cell(title)}]({url.replace('(', '%28').replace(')', '%29')})"


def section(heading, columns, rows):
    header = "| " + " | ".join(columns) + " |"
    rule = "|---" * len(columns) + "|"
    return [f"## {heading} · {len(rows)}", "\n".join([header, rule, *rows])]


def render_books(books):
    blocks = list(BOOKS_INTRO)
    for book in books:
        require(re.fullmatch(r"PUB-\d{3}", book["id"]), f"Invalid publication ID {book['id']}")
        require(book["value_rank"] in PRIORITIES, f"{book['id']}: unknown priority {book['value_rank']}")
    for rank in PRIORITIES:
        rows = []
        for book in (b for b in books if b["value_rank"] == rank):
            work = f"{link(book['title'], book['publisher_or_library_link'])} · {cell(book['author'])}"
            access = f"{book['access_level'].replace('_', ' ')} · {book['status']}"
            rows.append(f"| {book['id']} | {work} | {access} | {cell(book['remaining_unverified'])} |")
        blocks += section(f"{rank.title()} priority",
                          ["ID", "Work and author", "Access · status", "Remaining work"], rows)
    return "\n\n".join(blocks) + "\n"


def render_videos(videos):
    blocks = list(VIDEOS_INTRO)
    for video in videos:
        require(video["url"].startswith("https://www.youtube.com/"), f"{video['id']}: expected a YouTube URL")
        require(video["status"] in VIDEO_SECTIONS, f"{video['id']}: unknown status {video['status']}")
    for status, heading in VIDEO_SECTIONS.items():
        rows = [f"| {link(v['title'], v['url'])} | {v['kind']} | {', '.join(v['source_ids']) or 'Pending'} |"
                for v in videos if v["status"] == status]
        blocks += section(heading, ["Video or playlist", "Type", "Source records"], rows)
    return "\n\n".join(blocks) + "\n"


def build(sources):
    """Return the generated reading lists by path, and a summary of each queue for the manifest."""
    queues = {name: load_queue(name, sources) for name in QUEUES}
    check_leads(queues["publications"] + queues["web"], queues["leads"], json.loads(read("research/historical-leads.json")))
    files = {
        "research/BOOKS.md": render_books(queues["publications"]),
        "research/YOUTUBE.md": render_videos(queues["youtube"]),
    }
    summary = {name: dict(path=f"research/{name}.jsonl", count=len(rows), status=dict(Counter(r["status"] for r in rows)))
               for name, rows in queues.items()}
    return files, summary
