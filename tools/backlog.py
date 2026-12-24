"""Render the public reading lists from the editable JSONL files."""
from collections import Counter
import re


def render(records, require, sources, historical):
    def ids(values, location):
        require(isinstance(values, list) and all(isinstance(v, str) and v.strip() for v in values),
                f"{location}: expected an array of nonempty ID strings")
        require(len(values) == len(set(values)), f"{location}: duplicate linked ID")
        return values

    def load(file):
        rows = list(records("research/" + file + ".jsonl"))
        key = "lead_id" if file == "leads" else "id"
        for row in rows:
            require(isinstance(row.get(key), str) and row[key].strip(), f"{file}: invalid {key}")
            field = "source_ids" if file in ("youtube", "leads") else "lead_ids"
            links = ids(row.get(field), f"{file} {row[key]} {field}")
            if field == "source_ids":
                for source in links:
                    require(source in sources, f"{file} {row[key]}: unknown source {source}")
        require(len({r[key] for r in rows}) == len(rows), "Duplicate IDs in " + file)
        return rows

    def cell(s):
        return " ".join(s.split()).replace("|", "&#124;").replace("<","&lt;").replace(">","&gt;").replace("[","&#91;").replace("]","&#93;")

    def link(title, url):
        if not url:
            return cell(title)
        require(re.match(r"https?://", url), "Invalid URL for " + title)
        return "["+cell(title)+"]("+url.replace("(","%28").replace(")","%29")+")"

    books, videos, web, leads = [load(f) for f in ("publications","youtube","web","leads")]
    lead_ids = {row["lead_id"] for row in leads}
    require(isinstance(historical, dict), "historical-leads.json: expected an object")
    exceptions = set()
    for lead, entries in historical.items():
        require(entries, f"Empty historical entry for {lead}")
        for entry in ids(entries, f"historical-leads.json {lead}"):
            exceptions.add((lead, entry))
    for row in books + web:
        for lead in row["lead_ids"]:
            if lead not in lead_ids:
                pair = (lead, row["id"])
                require(pair in exceptions, f"{row['id']}: unknown lead {lead}")
                exceptions.remove(pair)
    require(not exceptions, f"Remove stale historical lead links: {sorted(exceptions)}")
    b = ["# Books and documents", "[All queues](README.md) · [Editable records](publications.jsonl)",
         "Read by priority. Access describes the original research pass. Open items still need a direct reading or a distillation of the missing material. Restricted items are tracked for scope only. Use public documentation and keep confidential material out of the repository. Full records include editions, substitutes and specific questions."]
    for rank in ["high","medium","low"]:
        part = [x for x in books if x["value_rank"] == rank]
        b.extend([f"## {rank.title()} priority · {len(part)}", "| ID | Work and author | Access · status | Remaining work |\n|---|---|---|---|"])
        for x in part:
            b[-1] += "\n| {} | {} · {} | {} · {} | {} |".format(x["id"],link(x["title"],x["publisher_or_library_link"]),cell(x["author"]),x["access_level"].replace("_"," "),x["status"],cell(x["remaining_unverified"]))
    require(sum(t.count("\n| PUB-") for t in b)==len(books),"Check publication IDs or priorities")
    y = ["# YouTube research", "[All queues](README.md) · [Editable records and access notes](youtube.jsonl)",
         "Coverage reflects the original research. A reviewed transcript can support spoken claims while leaving visual demonstrations unchecked. Check the notes before repeating work. Record timestamps and flag whether you inspected the footage, captions, or descriptions. Different uploads may cover the same talk."]
    for status,heading in [("unreviewed","Still to review"),("partial","Partial coverage"),("compilation","Covered through a compilation"),("reviewed","Previously reviewed")]:
        part = [v for v in videos if v["status"]==status]
        y.extend([f"## {heading} · {len(part)}","| Video or playlist | Type | Source records |\n|---|---|---|"])
        for x in part:
            y[-1]+="\n| {} | {} | {} |".format(link(x["title"],x["url"]),x["kind"],", ".join(x["source_ids"]) or "Pending")
    require(sum(t.count("](https://www.youtube.com/") for t in y)==len(videos),"Check video URLs or statuses")
    files={"research/BOOKS.md":"\n\n".join(b)+"\n","research/YOUTUBE.md":"\n\n".join(y)+"\n"}
    summary = {f:dict(path=f"research/{f}.jsonl",count=len(rs),status=dict(Counter(x["status"] for x in rs))) for f,rs in zip(["publications","youtube","web","leads"],[books,videos,web,leads])}
    return files,summary
