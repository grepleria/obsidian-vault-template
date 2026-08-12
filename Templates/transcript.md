<%*
const people = app.vault.getMarkdownFiles()
  .filter(f => f.path.startsWith("Case/People/") &&
               app.metadataCache.getFileCache(f)?.frontmatter?.type === "person");
let deponent = null;
if (people.length > 0) {
  deponent = await tp.system.suggester(people.map(f => f.basename), people.map(f => f.basename), false, "Deponent");
}
if (!deponent) deponent = ((await tp.system.prompt("Deponent short name", "")) ?? "").trim() || "Witness";
const rawDate = (await tp.system.prompt("Deposition date — YYYY-MM-DD (blank if not yet taken)")) ?? "";
const d = tp.user.parseFuzzyDate(rawDate);
const name = deponent + " Depo";
const dest = "Case/Transcripts/" + name;
if (tp.file.path(true) !== dest + ".md") await tp.file.move(dest);
-%>
---
type: transcript
deponent: "[[<% deponent %>]]"
date: <% d.date %>
volumes: ""
errata_due: 
file: "[[<% deponent %> Depo.pdf]]"
---
Drop the transcript PDF at `Attachments/Evidence/<% deponent %> Depo.pdf`. Cite testimony
in facts as `<% deponent %> Depo 112:14` (page:line) with a `[[<% deponent %> Depo]]` link
in `sources`.

## Facts sourced from this transcript

```base
filters:
  and:
    - 'note.type == "fact"'
    - note.sources.contains(this.file.asLink())
views:
  - type: table
    name: Facts
    order:
      - file.name
      - note.status
      - note.source_cite
    sort:
      - column: note.date
        direction: ASC
```
