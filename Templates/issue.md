<%*
const label = ((await tp.system.prompt("Issue name — e.g. Scienter (Fraud, Element 2)", "")) ?? "").replaceAll('"', '\\"');
const clean = (s) => s.replace(/[^A-Za-z0-9 ]/g, "");
const suggested = clean(label).split(/\s+/).filter(Boolean)
  .map(w => w.charAt(0).toUpperCase() + w.slice(1)).join("").slice(0, 24);
const shortName = (((await tp.system.prompt("Short name — one word, becomes the filename", suggested)) ?? suggested) || "NewIssue").trim();
const issueFiles = app.vault.getMarkdownFiles()
  .filter(f => f.path.startsWith("Case/Issues/") && f.basename !== "Issues" && f.basename !== shortName);
const parentLabels = ["— top-level issue —"].concat(issueFiles.map(f => f.basename));
const parentValues = [null].concat(issueFiles.map(f => f.basename));
const parent = await tp.system.suggester(parentLabels, parentValues, false, "Parent issue");
const outline = ((await tp.system.prompt("Outline number — zero-padded so it sorts: 01, 01.02, 01.02.01", "")) ?? "").trim();
const kinds = ["legal element", "persuasive theme"];
const kind = (await tp.system.suggester(kinds, kinds, false, "Kind")) ?? "legal element";
const parentValue = parent ? '"[[' + parent + ']]"' : '""';
const legalValue = kind === "legal element" ? "true" : "false";
const dest = "Case/Issues/" + shortName;
if (tp.file.path(true) !== dest + ".md") await tp.file.move(dest);
-%>
---
type: issue
aliases: ["<% label %>"]
parent: <% parentValue %>
outline: "<% outline %>"
important: false
legal: <% legalValue %>
msj: false
burden: ""
descendants: []
---
> [!info]- Classify
> **Important:** `INPUT[toggle:important]` · **MSJ candidate:** `INPUT[toggle:msj]` · **Legal element:** `INPUT[toggle:legal]`

Element statement / jury-instruction language, or the persuasive theme in one paragraph.

## Facts on this issue (and sub-issues)

```base
filters:
  and:
    - 'note.type == "fact"'
    - or:
        - note.issues.contains(this.file.asLink())
        - note.issues.containsAny(this.file.properties.descendants)
views:
  - type: table
    name: All
    order:
      - file.name
      - note.status
      - note.materiality
      - note.key
      - note.source_cite
    sort:
      - column: note.date
        direction: ASC
  - type: table
    name: Undisputed + material (SJ)
    filters:
      and:
        - 'note.status == "undisputed"'
        - 'note.materiality == "material"'
    order:
      - file.name
      - note.source_cite
  - type: table
    name: Disputed
    filters:
      or:
        - 'note.status == "disputed-by-us"'
        - 'note.status == "disputed-by-opposition"'
    order:
      - file.name
      - note.status
      - note.source_cite
  - type: table
    name: Prospective (wish list)
    filters:
      and:
        - 'note.status == "prospective"'
    order:
      - file.name
      - note.potential_sources
```

<!-- The descendants list is materialized by tools/maintain_rollups.py (run it after
     changing the issue tree). Link facts to the MOST SPECIFIC issue; roll-up happens
     here. If the containsAny clause errors on your Obsidian version, delete that line —
     direct links still work. -->

## Sub-issues

```base
filters:
  and:
    - 'note.type == "issue"'
    - note.parent == this.file.asLink()
views:
  - type: table
    name: Children
    order:
      - note.outline
      - file.name
      - note.important
    sort:
      - column: note.outline
        direction: ASC
```
