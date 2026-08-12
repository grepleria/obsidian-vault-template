<%*
const name = (((await tp.system.prompt("Authority name — e.g. Smith v Jones / 15 USC 78j", "")) ?? "") || "New Authority").replaceAll('"', '\\"');
const citation = ((await tp.system.prompt("Citation", "")) ?? "").replaceAll('"', '\\"');
const kinds = ["case-law", "statute", "regulation", "rule", "secondary"];
const kind = (await tp.system.suggester(kinds, kinds, false, "Authority type")) ?? "case-law";
const jurisdiction = ((await tp.system.prompt("Jurisdiction / court (blank for statutes)", "")) ?? "").replaceAll('"', '\\"');
const fileName = name.replace(/[#^\[\]|\\/:*?"<>]/g, "").trim().slice(0, 60) || "New Authority";
const dest = "Case/Research/" + fileName;
if (tp.file.path(true) !== dest + ".md") await tp.file.move(dest);
-%>
---
type: authority
citation: "<% citation %>"
jurisdiction: "<% jurisdiction %>"
authority_type: <% kind %>
date_verified: 
issues: []
file: ""
---
What this authority stands for; link issues in the properties panel.

## Extracts

```base
filters:
  and:
    - 'note.type == "extract"'
    - note.authority == this.file.asLink()
views:
  - type: table
    name: Extracts
    order:
      - note.order
      - file.name
      - note.criticality
    sort:
      - column: note.order
        direction: ASC
```
