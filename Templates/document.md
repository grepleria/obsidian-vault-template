<%*
const bates = (((await tp.system.prompt("Beginning Bates / doc ID — becomes the filename (e.g. ABC-000123)", "")) ?? "") || "DOC-NEW").trim().replace(/[#^\[\]|\\/:*?"<>\s]/g, "-");
const batesEnd = ((await tp.system.prompt("Ending Bates (blank if single page / unknown)", "")) ?? "").trim();
const title = ((await tp.system.prompt("Short description — e.g. 2008-05-14 Hawkins memo to Lang", "")) ?? "").replaceAll('"', '\\"');
const rawDate = (await tp.system.prompt("Document date — 2008-05-14 · 05/??/2008 · blank = unknown")) ?? "";
const d = tp.user.parseFuzzyDate(rawDate);
const docTypes = ["email", "memo", "letter", "contract", "report", "filing", "photo", "spreadsheet", "other"];
const docType = (await tp.system.suggester(docTypes, docTypes, false, "Document type")) ?? "other";
const dest = "Case/Documents/" + bates;
if (tp.file.path(true) !== dest + ".md") await tp.file.move(dest);
-%>
---
type: document
aliases: ["<% title %>"]
bates_begin: <% bates %>
bates_end: <% batesEnd %>
date: <% d.date %>
date_qualifier: <% d.qualifier %>
date_display: "<% d.display %>"
doc_type: <% docType %>
authors: []
recipients: []
copied_to: []
producing_party: ""
production: ""
privilege: none
privilege_basis: ""
review_status: unreviewed
reviewed_by: ""
depo_exhibit: ""
trial_exhibit: ""
file: "[[<% bates %>.pdf]]"
---
> [!info]- Review coding
> **Review:** `INPUT[inlineSelect(option(unreviewed), option(in-review), option(reviewed), option(hot)):review_status]` · **Privilege:** `INPUT[inlineSelect(option(none), option(attorney-client), option(work-product), option(both)):privilege]`

One-paragraph description. Fill `authors` / `recipients` with `[[ShortName]]` links in the
properties panel; drop the source PDF at `Attachments/Evidence/<% bates %>.pdf`.

## Facts sourced from this document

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
      - note.materiality
      - note.source_cite
    sort:
      - column: note.date
        direction: ASC
```
