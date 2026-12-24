# Research backlog

[Books and documents](BOOKS.md) · [YouTube](YOUTUBE.md) · [Source catalog](../data/sources.jsonl) · [Public alternatives](../reference/evidence.md)

The queues overlap. One talk can have a publication entry, a video, a failed link and a research lead. Count distinct works before allocating research time. These files record prior access, not a live availability check. Skip accessibility and mobile topics unless the user asks for them.

| Queue | Editable file | What to do |
|---|---|---|
| Books, papers, talks and standards | [publications.jsonl](publications.jsonl) | Start with high-priority open items. Check the edition, missing chapters and material already covered. Keep restricted records out of public extraction work. |
| Videos and playlists | [youtube.jsonl](youtube.jsonl) | Start with unreviewed videos, then partial records. Distinguish a transcript from a visual demonstration. Expand playlists with one record per relevant episode. |
| Unresolved links outside YouTube | [web.jsonl](web.jsonl) | Find the current publisher page or an equivalent public source. Check the actual content after redirects. |
| Original research assignments | [leads.jsonl](leads.jsonl) | Match lead IDs to earlier findings. Target missing claims and locators. Some leads are broad discovery topics. |

## Distill a work

1. Claim one stable ID in the working notes for your task. Check for related records by author, title, lead ID or video ID.
2. Use lawfully available material. Record exactly what you inspected, with edition and pages or timestamps. Label missing portions and distinguish an alternative source from the original.
3. Add or update a record in the source catalog. Summarize the transferable idea in your own words. Identify its limits, an observable symptom and a repeatable test. Revise the relevant numbered rule file and guide when the finding changes advice.
4. Keep access history intact. Add a short `resolution` note with date, coverage, source IDs and affected rules. Mark completed publication or web entries `resolved`, leads `supported` and videos `reviewed`. A working link alone is insufficient.
5. Run the build and check commands in the [project README](../README.md). The two reading lists and manifest are generated. Edit the JSONL files first.

Each line is one JSON object. Use the next unused PUB or URL number for new items. YouTube IDs use the platform identifier prefixed with YT-. Leave unavailable texts and restricted documents as citations. Avoid private sharing links and access tokens.
