# Base-Build Plugins → Litigation Module UX

**Date:** 2026-08-12
**Scope:** the eighteen plugins in the base build, examined for how each improves the user
experience of the CaseMap replacement designed in
[obsidian-replacement-plan.md](obsidian-replacement-plan.md). Statuses verified online
2026-08-11/12 (see Appendix E for the ones covered there; new verifications cited inline).

**Headline consequence for the plan:** the base build is richer than the branch's
`community-plugins.json` — Templater, Buttons, fast-text-color, and vault-operator are
already present. Meta Bind's button actions (`templaterCreateNote`, `updateMetadata`,
`runTemplaterFile`, `command`) + Templater cover everything the plan used QuickAdd for, so
**QuickAdd drops from "add" to "optional"**, and the module's interactive layer is built
entirely from plugins you already ship. Plan §7/§14/§15 have been updated accordingly.

## Role map

| Plugin | Litigation-module role | Where it appears | Phase |
|---|---|---|---|
| **obsidian-meta-bind-plugin** | The "Detail Dialog" layer: inline selects/toggles bound to frontmatter; button decks | Every record template; Case Home | 1 |
| **templater-obsidian** | The capture & convention engine: templates, prompt chains, user scripts, auto-IDs | All templates; capture commands | 1 |
| tasknotes | Questions spreadsheet + deadlines + time tracking | `TaskNotes/`, question views | 1 |
| dataview | Inline link-counts; report materialization | Dashboards; `Case/Reports/` | 1/4 |
| pdf-plus | Highlight→fact citations (`Bates at pageLabel`); page links; region embeds | Evidence review | 2 |
| folder-notes | Folders behave like CaseMap spreadsheet tabs (click folder → dashboard) | `Case/*` folders | 1 |
| floating-toc | Navigation inside long artifacts (chronology reports, transcripts, briefs) | Reports, transcripts | 2 |
| custom-attachment-location | Evidence filing rules (attachments land in the right place, named predictably) | Vault-wide | 2 |
| obsidian-excalidraw-plugin | Demonstratives: relationship maps, scene diagrams, timeline graphics | `Case/Reports/`, trial prep | 3 |
| fast-text-color | Issue/evaluation color-coding inside prose (transcript digests, witness outlines) | Review + trial prep notes | 3 |
| obsidian-chat-view | Message evidence (SMS/DM exports) rendered as legible chat transcripts | Evidence notes | 2 |
| msg-handler | Interim in-vault viewer/search for `.msg` email evidence | `Attachments/Evidence/` | 2 (interim) |
| obsidian-paste-as-html | High-fidelity capture of formatted web/reference content | Research notes | — |
| file-order | Manual ordering of report/binder sections (⚠ renames with numeric prefixes) | `Case/Reports/`, trial notebook | 4 |
| buttons | Legacy-simple buttons; `swap`/`calculate`/inline-Templater niches | Where Meta Bind is overkill | opt |
| emoji-shortcodes | Fast glyph entry in prose and report headings | Everywhere (minor) | — |
| post-webhook | Outbound cadence (What's-New push) + two-way n8n automation | Automation | 4/5 |
| vault-operator | The MCP door: Claude-driven extraction, lint, roll-ups, report generation | Automation | 3/5 |

---

## The two you flagged

### Meta Bind — the record's control surface

CaseMap's Detail dialog and pick-list discipline come back as **inline input fields inside
each record template**, bound two-way to the frontmatter that Bases filters on. The fact
template gains a control strip under the title:

```markdown
> [!info]- Classify
> **Status:** `INPUT[inlineSelect(option(undisputed), option(disputed-by-us), option(disputed-by-opposition), option(prospective), option(unsure)):status]`
> **Materiality:** `INPUT[inlineSelect(option(material), option(background), option(unsure)):materiality]`
> **Key:** `INPUT[toggle:key]` · **Date:** `INPUT[date:date]`
> **My eval:** `INPUT[inlineSelect(option(heavily-for-us), option(for-us), option(neutral), option(against-us), option(heavily-against-us)):eval_wde]`
```

This is the vocabulary-enforcement mechanism §11 of the plan called for: a paralegal never
types `Disputed by opp.` free-hand, so the Bases views never silently miss a record. Two
further uses:

- **Suggester inputs for relations** — suggester fields whose options are drawn from the
  vault (e.g. the `Case/Issues/` folder) make linking a fact to issues a picker, not typing.
- **Button decks.** `meta-bind-button` blocks on `Case Home.md` and each folder note form
  the command console CaseMap's ribbon provided:

```yaml
```meta-bind-button
label: "➕ New fact"
style: primary
action:
  type: templaterCreateNote
  templateFile: Templates/fact.md
  folderPath: Case/Facts
  openNote: true
```
```

  Other verified action types slot straight into the workflows: `updateMetadata` for
  one-click triage ("Mark reviewed" on a document sets `review_status: reviewed` without
  opening frontmatter), `command` to open a Bases view or run the lint agent,
  `runTemplaterFile` for scripted operations (renumber issue outline, materialize
  descendants), `open` to jump to the evidence PDF.

### Templater — the engine under everything

Already in the base build, so Phase 1 has no new capture dependency. It carries four jobs:

1. **Entity templates with prompt chains.** `tp.system.prompt`/`tp.system.suggester`
   sequences reproduce CaseMap's guided entry: New Fact asks fact text → date (accepts fuzzy
   forms) → status → materiality → issues (suggester over `Case/Issues/`) → source cite,
   then writes a complete, on-vocabulary note. Target stays <15 seconds.
2. **User scripts** (`Templates/scripts/`):
   - `nextId("F-")` — scans `Case/Facts/` for the max ID and increments (stable IDs, §4);
   - `parseFuzzyDate("05/??/2008")` — returns `{date: 2008-05-01, qualifier: circa,
     display: "05/??/2008"}`, so CaseMap's fuzzy-date entry style survives as *input UX*
     while storage stays typed;
   - `factFromClipboard()` — wraps the PDF++ copy payload (quote + `[[Bates#page|Bates at
     label]]` cite) into the new fact's body and `source_cite`;
   - `entityStub(name, type)` — the "Add Object on the fly" analog for unresolved links.
3. **Folder templates.** With folder-notes + Templater's folder-template mapping, creating
   any note inside `Case/People/` auto-applies the person template — the folder *is* the
   spreadsheet, and you cannot create an untyped record in it by accident.
4. **Report generation.** Templater loops render numbered SJ statements, privilege-log
   tables, and witness kits into `Case/Reports/` notes for the pandoc pipeline (§9 of the
   plan) — invoked from Meta Bind buttons via `runTemplaterFile`.

---

## Record & view layer

- **TaskNotes** (active, v4.12.3): beyond serving as the Questions spreadsheet, two UX
  bonuses: the **Relationships widget** pattern shows a task's linked entities inside the
  note (mirrors CaseMap's Linked Elements field), and **time tracking** on question/task
  notes gives per-task effort records that feed billing narratives — something CaseMap never
  had. Deadline-shaped case events (errata due, discovery cutoffs, motion dates) become
  TaskNotes with the existing agenda/calendar Bases views as the docket view.
- **Dataview** (maintenance mode, kept deliberately): two jobs Bases can't do — **inline
  counts** in dashboards (`` `$= dv.pages('"Case/Facts"').where(p => p.file.outlinks.map(l => l.path).includes(dv.current().file.path)).length` ``-style
  per-entity fact counts, the light version of CaseMap's `#` columns) and **materializing
  query results as real Markdown** for export (via Dataview Publisher/Serializer, §9).
- **PDF++**: already the plan's centerpiece for evidence review (copy templates emitting
  `ABC-000123 at 14` cites from page labels, highlights-as-backlinks so each evidence page
  shows the facts drawn from it, `&rect=` region embeds to quote a signature block or chart
  into a fact). UX note: ship the copy-format templates pre-configured in the provisioning
  `data.json` so the three-gesture capture works on day one.
- **folder-notes**: makes `Case/Facts/`, `Case/People/` etc. clickable — the folder opens
  its dashboard note with the embedded `.base` view, exactly like clicking a CaseMap
  spreadsheet tab. Combined with Templater folder templates it also guarantees typed
  records.
- **floating-toc**: quality-of-life for the long artifacts this system produces — a
  200-entry chronology report, a converted transcript with per-page headings, a Case
  Summary book — sidebar page navigation without leaving reading mode.

## Capture & evidence intake

- **custom-attachment-location**: encode the evidence filing rules so users never think
  about them — attachments dropped on a document note land in `Attachments/Evidence/`
  keeping their Bates filename; media dropped on a transcript note lands in
  `Case/Transcripts/_media/${notename}/`. Variables per-folder make the "files named by
  Bates, notes as metadata" convention self-enforcing.
- **obsidian-chat-view** (v2, `{{author|message|timestamp}}` blocks, auto speaker colors):
  a genuinely strong fit for **message evidence**. Text-message and DM exports are among
  the most common modern exhibits and are miserable to read as CSV. An intake script
  converts a phone-export CSV into a `chat` block note per thread — counsel reads the
  conversation as bubbles with timestamps, while each message stays quotable text for
  facts. WebVTT support also renders caption/transcript files legibly.
- **msg-handler** (dormant, v0.0.6): keep as the **interim** `.msg` viewer — drag an
  Outlook email into the vault and it renders and full-text-indexes without leaving
  Obsidian. The strategic path remains upstream `.msg→.eml/PDF` conversion (plan §7.5);
  retire the plugin once that n8n flow exists.
- **obsidian-paste-as-html** (stale, v1.0.2 ~4 yrs): useful narrowly — pasting formatted
  web content (a news article about the dispute, a regulation excerpt) with its layout
  intact into *reference* notes. Guardrail: never for evidence-of-record (evidence enters
  as PDF through the intake pipeline; pasted HTML is neither paginated nor citable) and the
  embedded HTML resists grep/export. Low value, already present, keep unmanaged.

## Case work-product & trial prep

- **Excalidraw** (active): the demonstratives studio TimeMap's graphics and CaseMap's
  SmartDraw integration pointed at — corporate-structure and money-flow diagrams built from
  cast entities (elements link back to the entity notes), accident/scene diagrams, and
  hand-polished timeline graphics for hearings where Chronos's interactive view is the
  working tool but a designed exhibit is the deliverable. Excalidraw's script engine can
  seed a drawing from a Bases/Dataview query (auto-laying-out a first-draft timeline to
  polish by hand).
- **fast-text-color** (`~={id} text =~` syntax, themes, per-note `ftcTheme`): brings back a
  beloved physical-world workflow — **issue-coded highlighting**. Define a "litigation"
  color theme whose IDs are the case's top-level issues plus for-us/against-us; then
  transcript digests, witness outlines, and draft chronology reviews get colored per issue
  with per-color keybindings, matching the highlighter-on-paper deposition workflow.
  Because the theme lives in settings and IDs are semantic (`~=fraud ... =~`), the coding
  is consistent across the team; per-note `ftcTheme` lets a trial-notebook section carry
  its own scheme. Caveat for §9 exports: the syntax renders through Obsidian (survives
  Enhancing Export's HTML path); treat color as *internal* work-product styling, not part
  of court-facing documents.
- **file-order** (renames with numeric prefixes — handle with care): exactly right for the
  places where *manual* order is the information: trial-notebook sections, exhibit-binder
  assembly, report section ordering in `Case/Reports/`. **Guardrail (now in the plan):
  never use it inside `Case/Facts/`, `Case/Documents/`, `Case/People/` or
  `Attachments/Evidence/`** — prefix renaming would corrupt the stable-ID/Bates naming
  contract. Chronology order comes from dates; record order comes from Bases sorts.
- **Buttons** (active, v0.9.4): overlaps Meta Bind, which is the designated primary
  (successor lineage, richer actions, frontmatter binding). Keep Buttons for its niches:
  `swap` buttons (cycle a multi-step action in place), `calculate` (damages arithmetic in a
  scratch note), and inline Templater insertion into an *existing* note. Convention:
  Meta Bind for anything bound to record metadata; Buttons only where its unique types earn
  it — avoids two syntaxes for the same job.
- **emoji-shortcodes**: minor but free — `:warning:`-style entry for the status glyphs used
  in report headings and dashboard labels; no design weight on it.

## Automation surface

- **post-webhook** (two-way): the cadence engine's transport — a Meta Bind button or
  scheduled flow posts the What's-New note (frontmatter + content) to n8n for mail-out
  (plan §9); inbound, its response-processing writes intake results back into the vault
  (e.g. a converted `.msg` batch report). Pairs with the platform's per-project n8n flows.
- **vault-operator** (the platform's own MCP plugin): the door every §7.7/§15 Phase-5 agent
  workflow walks through — extraction-with-citations into `review: pending` facts, the lint
  agent (vocabulary, unresolved links, sourceless facts, duplicate aliases), descendants
  materialization, entity-stub passes, and on-demand report builds. UX principle: agents
  do the janitorial and drafting work; humans keep the one-click approve/reject controls
  (Meta Bind buttons on the review queue view).

---

## Plan deltas applied

1. **QuickAdd demoted to optional** — capture is Templater prompt chains + Meta Bind
   `templaterCreateNote` buttons (plan §7.1–7.2, §15 Phase 1 updated).
2. **§14 plugin table rewritten** — templater-obsidian, buttons, fast-text-color,
   vault-operator recorded as already-in-base-build with their roles; additions shrink to
   chronos-timeline, enhancing-export, dataview-publisher (+ optional omnisearch,
   media-extended).
3. **file-order guardrail** added (§11 conventions): allowed in `Case/Reports/` and
   trial-notebook folders; banned in record and evidence folders.
4. **fast-text-color** issue-coded highlighting added to Phase 3 (theme ships in template
   settings; internal-only styling rule noted in §9).
5. **chat-view message-evidence converter** added to the Phase 2 intake scripts.

New verifications this document relies on: Buttons v0.9.4 (Aug 2025, active;
github.com/shabegom/buttons) · fast-text-color syntax/themes
(github.com/Superschnizel/obsidian-fast-text-color) · Chat View v2 block syntax
(github.com/adifyr/obsidian-chat-view) · file-order prefix-renaming mechanism, v0.0.14
(github.com/lukasbach/obsidian-file-order) · paste-as-html v1.0.2 ~4 yrs stale
(github.com/maotong06/obsidian-paste-as-html-plugin) · Meta Bind button action list incl.
templaterCreateNote/updateMetadata/runTemplaterFile (moritzjung.dev Meta Bind docs).
