<%*
const entityTypes = ["event", "place", "physical-evidence", "pleading", "proceeding", "other-discovery", "demonstrative", "other"];
const entityType = (await tp.system.suggester(entityTypes, entityTypes, false, "Entity type")) ?? "other";
const fullName = ((await tp.system.prompt("Full name — e.g. Deposition of Linda Collins / The Glock G32", "")) ?? "").replaceAll('"', '\\"');
const suggested = fullName.replace(/[^A-Za-z0-9 ]/g, "").split(/\s+/).filter(Boolean)
  .map(w => w.charAt(0).toUpperCase() + w.slice(1)).join("").slice(0, 30);
const shortName = (((await tp.system.prompt("Short name — becomes the filename", suggested)) ?? suggested) || "NewEntity").trim();
const role = ((await tp.system.prompt("Role in case — one line", "")) ?? "").replaceAll('"', '\\"');
const dest = "Case/Entities/" + shortName;
if (tp.file.path(true) !== dest + ".md") await tp.file.move(dest);
-%>
---
type: entity
entity_type: <% entityType %>
aliases: ["<% fullName %>"]
full_name: "<% fullName %>"
role: "<% role %>"
key: false
---
> [!info]- Classify
> **Key:** `INPUT[toggle:key]` · **Type:** `INPUT[inlineSelect(option(event), option(place), option(physical-evidence), option(pleading), option(proceeding), option(other-discovery), option(demonstrative), option(other)):entity_type]`

Description. Add type-specific properties as needed (see Case/CONVENTIONS.md):
events `begin`/`end` · discovery `service_date`/`response_date`/`response_received` ·
proceedings `subpoena_served` · demonstratives `production_status`/`estimated_cost`/`mission`.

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
      - note.source_cite
    sort:
      - column: note.date
        direction: ASC
```
