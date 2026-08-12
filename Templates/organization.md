<%*
const fullName = ((await tp.system.prompt("Organization full name", "")) ?? "").replaceAll('"', '\\"');
const dropWords = new Set(["the", "inc", "inc.", "llc", "llp", "ltd", "ltd.", "co", "co.", "corp", "corp."]);
const words = fullName.trim().split(/\s+/).filter(w => w && !dropWords.has(w.toLowerCase()));
const clean = (s) => s.replace(/[^A-Za-z0-9]/g, "");
let suggested = "";
if (words.length >= 3) suggested = words.map(w => clean(w).charAt(0).toUpperCase()).join("");
else suggested = words.map(w => clean(w).charAt(0).toUpperCase() + clean(w).slice(1)).join("").slice(0, 30);
const shortName = (((await tp.system.prompt("Short name — unique, no spaces (becomes the filename)", suggested)) ?? suggested) || "NewOrg").trim();
const role = ((await tp.system.prompt("Role in case — the nexus, one line", "")) ?? "").replaceAll('"', '\\"');
const sides = ["us", "opposition", "neutral", "court"];
const side = (await tp.system.suggester(sides, sides, false, "Side")) ?? "neutral";
const dest = "Case/Organizations/" + shortName;
if (tp.file.path(true) !== dest + ".md") await tp.file.move(dest);
-%>
---
type: organization
aliases: ["<% fullName %>"]
full_name: "<% fullName %>"
role: "<% role %>"
key: false
side: <% side %>
counsel: ""
---
> [!info]- Classify
> **Key player:** `INPUT[toggle:key]` · **Side:** `INPUT[inlineSelect(option(us), option(opposition), option(neutral), option(court)):side]`

Description, corporate relationships, personnel…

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

## People at <% shortName %>

```base
filters:
  and:
    - 'note.type == "person"'
    - note.works_for == this.file.asLink()
views:
  - type: table
    name: People
    order:
      - file.name
      - note.full_name
      - note.role
      - note.key
```
