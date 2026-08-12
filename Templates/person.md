<%*
const fullName = ((await tp.system.prompt("Full name", "")) ?? "").replaceAll('"', '\\"');
const parts = fullName.trim().split(/\s+/).filter(Boolean);
const clean = (s) => s.replace(/[^A-Za-z0-9]/g, "");
let suggested = "";
if (parts.length >= 2) suggested = clean(parts[parts.length - 1]) + clean(parts[0]).charAt(0).toUpperCase();
else if (parts.length === 1) suggested = clean(parts[0]);
const shortName = (((await tp.system.prompt("Short name — unique, no spaces (becomes the filename)", suggested)) ?? suggested) || "NewPerson").trim();
const role = ((await tp.system.prompt("Role in case — the nexus, one line (not a generic label)", "")) ?? "").replaceAll('"', '\\"');
const sides = ["us", "opposition", "neutral", "court"];
const side = (await tp.system.suggester(sides, sides, false, "Side")) ?? "neutral";
const dest = "Case/People/" + shortName;
if (tp.file.path(true) !== dest + ".md") await tp.file.move(dest);
-%>
---
type: person
aliases: ["<% fullName %>"]
full_name: "<% fullName %>"
role: "<% role %>"
key: false
side: <% side %>
works_for: ""
counsel: ""
depo_date: 
depo_status: none
at_trial: ""
calling_party: ""
---
> [!info]- Classify
> **Key player:** `INPUT[toggle:key]` · **Side:** `INPUT[inlineSelect(option(us), option(opposition), option(neutral), option(court)):side]` · **Depo status:** `INPUT[inlineSelect(option(none), option(scheduled), option(taken), option(errata-pending)):depo_status]`

Background, credibility notes, employment history…

## Facts mentioning <% shortName %>

```base
filters:
  and:
    - 'note.type == "fact"'
    - file.hasLink(this.file)
views:
  - type: table
    name: Mentions
    order:
      - file.name
      - note.status
      - note.materiality
      - note.source_cite
    sort:
      - column: note.date
        direction: ASC
```

## Facts sourced from <% shortName %>

```base
filters:
  and:
    - 'note.type == "fact"'
    - note.sources.contains(this.file.asLink())
views:
  - type: table
    name: Sourced
    order:
      - file.name
      - note.status
      - note.materiality
      - note.source_cite
```

## Open questions for <% shortName %>

```base
filters:
  and:
    - file.hasTag("task")
    - file.hasTag("question")
    - note.question_for.contains(this.file.asLink())
    - 'note.status != "done"'
views:
  - type: table
    name: Questions
    order:
      - file.name
      - note.criticality
      - note.due
```
