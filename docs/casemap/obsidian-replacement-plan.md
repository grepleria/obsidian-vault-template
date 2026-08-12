# Replacing CaseMap with Obsidian: Design & Implementation Plan

**Date:** 2026-08-11
**Companion:** [casemap-feature-analysis.md](casemap-feature-analysis.md) (what we are replacing) and Appendices A–E in [research/](research/) (verified sources for every capability claim below).
**Target:** this vault template (`obsidian-vault-template`, the Tier-B per-project vault skeleton: LiveSync + vault-operator MCP, Bases core plugin, TaskNotes, PDF++, Dataview, Meta Bind, Excalidraw already shipped).

---

## 1. Executive summary

CaseMap is, structurally, five linked record types (Facts, Objects, Issues, Questions, Research) plus filtered views and reports over them. This maps almost one-to-one onto the pattern this template already uses for TaskNotes: **one Markdown note per record, typed YAML frontmatter as fields, wikilinks as relations, and Bases `.base` files as the spreadsheet views.** The plan is therefore not to build an app, but to ship a **"Litigation" vault module**: folder structure + note templates + capture commands + a set of `.base` views + a PDF-evidence pipeline + report generation + Claude-driven automation, deployed per matter through the existing provisioning pipeline (one vault per matter).

What Obsidian does *better* than CaseMap: plain-text longevity and total data possession (the exact pain now biting CaseMap+ cloud users, who have no self-serve full export), self-hosted E2E-encrypted collaboration, a richer link graph, zero per-seat licensing, and — via the vault-operator MCP — an AI layer over the whole case corpus that matches the 2026 category frontier (citation-pinned AI fact extraction with human approval).

What needs honest engineering or acceptance: per-record link *counts*, issue-hierarchy roll-ups, polished report assembly, transcript page:line ergonomics, per-field security, and full-text OCR search. Each has a workable mitigation (§12).

## 2. Design principles

1. **Replicate the methodology, not the UI.** The deliverable is the discipline from Appendix D: sourced atomic facts, one canonical name per player, issue elements from pleadings, disputed/prospective facts as the discovery plan, visible freshness, audience-scoped printable reports.
2. **Notes are records; properties are fields; links are relations; Bases are spreadsheets.** Already proven in this template by TaskNotes.
3. **Row-local truth.** Bases cross-note lookups exist but are slow and don't auto-refresh (App. E §1) — so every fact note carries its own classification and its own links; derived roll-ups are *materialized* by automation, never computed live in hot views.
4. **Stable IDs as filenames, meaning in properties/aliases.** Obsidian updates body *and* frontmatter wikilinks on rename (verified, App. E §12), but stable filenames avoid sync-time rename races and keep Bates-safe, cross-platform names. **Never use dots in property names** (open link-update bug).
5. **One vault per matter.** Obsidian and Bases are comfortable to ~10k notes; matters are naturally partitioned; the platform already provisions per-project vaults with per-project CouchDB credentials — that *is* the case-level access control model.
6. **Friction budget goes to capture.** The adoption killer is fact-entry burden. Highlight-in-PDF → fact-with-auto-cite must be ≤3 gestures; everything else can be batch or agent work.
7. **Paper is a first-class output.** Every view must degrade to a clean DOCX/PDF with evaluation and privilege fields stripped for external audiences.

## 3. Concept map: CaseMap → Obsidian

| CaseMap concept | Obsidian mechanism | Parity |
|---|---|---|
| Case file (.cm14 / SQL case) | One vault per matter (provisioned Tier-B dataset) | Full |
| Spreadsheet (Facts, Objects…) | Folder of typed notes + `.base` table views | Full |
| Record | One Markdown note | Full |
| Field / custom field | Frontmatter property (registered vocab); Bases editable cells | Full (validation is convention + lint, §11) |
| Short name | **Note filename** (`HawkinsP.md`, `ABC-000123.md`); full name as alias | Full |
| Short-name auto-link + Link Assistant | `[[` autocomplete (matches aliases); unlinked-mentions pane as batch linker | Full |
| Rename survives links | Native ("Automatically update internal links", incl. quoted frontmatter links) | Full |
| Linked Issues | `issues:` list-of-links property + backlinks | Full |
| Issue outline (1.1.1, roll-up counts) | `parent:` links + `outline:` sort key; roll-ups materialized by agent | Partial |
| Source(s) with pinpoint cite | `sources:` links + `source_cite:` text + PDF++ page links (`#page=14`, `{{pageLabel}}` = Bates label) | Full |
| Send to CaseMap (highlight → fact + auto-cite) | PDF++ copy templates → QuickAdd "New Fact from clipboard" | Near (2–3 gestures) |
| Object Recognition (NER on ingest) | Claude pass over new text: propose `[[links]]` against the cast | Full (agent) |
| Evaluation columns (per user) | `eval_<initials>` properties; comparison = Bases formula view | Full |
| Status / Material / Key / Privilege vocab | Fixed-vocab text properties + Meta Bind selects | Full |
| Fuzzy dates (`05/??/2008`, `<date`, ranges, TBD/NA) | `date` (sort anchor) + `date_qualifier` + `date_display` + `date_end` convention (§5.1) | Full (convention) |
| Filtering / saved filters / views | Bases filters + named views; filter builder UI | Full |
| Tagging (mark w/o hiding) | per-user flag property or `#tag/⚑wde` tags, shown as a column | Full |
| # link counts + List dialogs | Backlinks pane + embedded `this`-scoped Bases in entity notes; materialized `n_facts` optional | Partial |
| Detail dialog | The note itself (Meta Bind form layout in template) | Full |
| CaseWide / TimeMap | **Chronos Timeline** (native Bases timeline view); Mermaid/Excalidraw for demonstratives | Near (export polish gap) |
| Full-text search incl. linked docs | Core search + Omnisearch; **ocrmypdf at intake** provides the text layer; Claude for complex queries | Near |
| Questions spreadsheet | **TaskNotes** (already shipped) with question fields | Full |
| Research / Authorities / Extracts | Authority + extract notes, `issues:` links, `date_verified` | Full (no Shepard's signals) |
| Report wizards (Privilege Log, SJ, By Issue/Object) | Materialized query → pandoc (Enhancing Export + reference.docx) | Full (built once) |
| ReportBooks / What's New cadence | Compiled report notes + scheduled agent (n8n / post-webhook / cron) | Full (built once) |
| TextMap (transcripts, page:line) | Transcript PDFs + PDF++ page cites; markdown transcripts with line anchors; Media Extended for video timestamps | Partial |
| DocPreviewer/DocManager viewer + Bates stamping | Normalize to PDF at intake; `ocrmypdf`/`pypdf` scripting for stamps | Partial (deliberate, §13) |
| CaseMap Server roles / per-field security | Vault-level access only (per-matter CouchDB creds); audience control via exported reports | **Gap** (accepted, §12) |
| Replicas / offline sync | LiveSync continuous replication (strictly better) | Full |
| Author/scribe/time stamps | `entered_by`, `entered`, `updated_by` properties via templates + sync/git history | Partial |
| AI (CaseMap+ AI summaries, auto-timeline) | Claude via vault-operator MCP: extraction with pinned citations, human approval | Full+ |

## 4. Vault architecture

```
<vault root>                       # = one matter
├── Case/
│   ├── Case Home.md               # dashboard (folder note): status, counsel, embedded views
│   ├── Facts/                     # F-0001 …  (one note per fact)
│   ├── People/                    # HawkinsP.md …       (filename = short name)
│   ├── Organizations/             # ABI.md …
│   ├── Documents/                 # ABC-000123.md …     (filename = beginning Bates / doc ID)
│   ├── Entities/                  # events, places, physical evidence, pleadings,
│   │                              #   proceedings, other discovery, demonstratives
│   │                              #   (one folder, `entity_type` property distinguishes)
│   ├── Issues/                    # Fraud.md, FraudScienter.md …
│   ├── Research/                  # authorities + extracts
│   ├── Transcripts/               # per-deposition notes + transcript PDFs
│   ├── Reports/                   # generated, dated report notes (materialized)
│   └── Views/                     # *.base files (the "spreadsheets")
├── Attachments/Evidence/          # source PDFs, named by Bates: ABC-000123.pdf
├── TaskNotes/                     # already in template → Questions live here (tag #question)
├── Templates/                     # entity templates (Templater)
└── Welcome.md / Start Here.md
```

Notes:
- **Filenames = short names** enforces CaseMap's uniqueness rule mechanically (a vault can't have two `HawkinsP.md` in one folder). Persons follow `LastF` (`HawkinsP`), orgs the acronym (`ABI`), documents the beginning Bates number — identical to CaseMap's generation rules, which double as safe cross-platform filenames.
- Facts use `F-#### short-slug.md` (`F-0231 Hawkins resigns from Syntech.md`): the ID gives stability and sort-independence; the slug keeps backlinks readable; renaming the slug is safe.
- `folder-notes` (shipped) makes `Case Home.md` and each folder's landing note clickable dashboards, mirroring the TaskNotes module layout.

## 5. Data model (frontmatter schemas)

Property names are lowercase snake_case, **no dots**. Values for classification fields come from a fixed vocabulary registered in `Case/Views/README` and enforced by templates, Meta Bind selects, and an agent lint pass (§11). Link-valued properties always hold quoted wikilinks (rename-safe, graph-visible, Bases-filterable).

### 5.1 Fact — `Case/Facts/F-0231 Hawkins resigns from Syntech.md`

```yaml
---
type: fact
date: 1999-06-14            # sort anchor; earliest plausible moment (CaseMap sorts 8/?? as Aug 1)
date_qualifier: on          # on | circa | before | after | on-or-before | on-or-after | range | na
date_display: ""            # optional override: "06/??/1999", "Mid-September 2008"
date_end:                   # only when date_qualifier: range
date_seq:                   # integer; same-moment ordering (CaseMap "#n")
status: undisputed          # undisputed | disputed-by-us | disputed-by-opposition | prospective | unsure
materiality: material       # material | background | unsure
key: false
issues: ["[[FraudScienter]]"]
sources: ["[[ABC-000123]]", "[[Hawkins Depo]]"]
source_cite: "ABC-000123 at 2; Hawkins Depo 112:14–113:2"
potential_sources: ""       # free text or links; the discovery plan for prospective facts
eval_wde: for-us            # heavily-for-us | for-us | neutral | against-us | heavily-against-us
entered_by: wde
entered: 2026-08-11
---
[[HawkinsP]] resigned from [[Syntech]] on June 14, 1999 and started at [[ABI]] the next day.

> "I gave my notice on the fourteenth." — [[Hawkins Depo]] 112:16

## Notes (internal)
<!-- attorney/privilege notes: stripped by the report pipeline; never exported -->
```

Body text carries the mention links (CaseMap's short-name-in-fact-text behavior); frontmatter carries the *typed* relations (issues, sources) — cleaner than CaseMap, which infers both from text. TBD facts simply omit `date` (a view formula sorts them to the top); dateless knowledge uses `date_qualifier: na`.

### 5.2 Person — `Case/People/HawkinsP.md`

```yaml
---
type: person
aliases: ["Philip Hawkins", "Phil Hawkins"]
full_name: Philip Hawkins
role: "ABI VP of Sales; fired 2008; plaintiff's key witness on scienter"
key: true
side: opposition            # us | opposition | neutral | court
works_for: "[[ABI]]"
counsel: "[[FriedmanS]]"
depo_date: 2026-09-14
depo_status: scheduled      # none | scheduled | taken | errata-pending
at_trial: will-testify
calling_party: opposition
---
Longer description, background, credibility notes…

## Facts mentioning this person
```base
filters:
  and:
    - file.inFolder("Case/Facts")
    - file.hasLink(this.file)
views:
  - type: table
    name: Mentions
    order: [file.name, note.status, note.source_cite]
```

## Facts sourced from this person
```base
filters:
  and:
    - file.inFolder("Case/Facts")
    - note.sources.contains(this.file.asLink())
views:
  - type: table
    name: Sourced
    order: [file.name, note.status, note.materiality]
```
```

Those two embedded blocks are the replacement for CaseMap's `# Facts` / `# Sourced Facts` drill-down dialogs — and they are exactly the deposition-prep report (facts by witness + prospective facts hoped from this witness, one more filter).

### 5.3 Document — `Case/Documents/ABC-000123.md`

```yaml
---
type: document
aliases: ["2008-05-14 Hawkins memo to Lang"]
bates_begin: ABC-000123
bates_end: ABC-000131
date: 2008-05-14
doc_type: memo              # email | memo | contract | letter | report | filing | photo | other
authors: ["[[HawkinsP]]"]
recipients: ["[[LangL]]"]
copied_to: []
producing_party: "[[ABI]]"
production: VOL001
privilege: none             # none | attorney-client | work-product | both
privilege_basis: ""
review_status: hot          # unreviewed | in-review | reviewed | hot
reviewed_by: wde
depo_exhibit: "Ex. 14"
trial_exhibit: ""
file: "[[ABC-000123.pdf]]"
---
One-paragraph description…

## Facts sourced from this document
```base
filters:
  and:
    - file.inFolder("Case/Facts")
    - note.sources.contains(this.file.asLink())
views: [{type: table, name: Facts, order: [file.name, note.status, note.source_cite]}]
```
```

The PDF itself lives at `Attachments/Evidence/ABC-000123.pdf`; the metadata note is the record. This split is what CaseMap does internally (Documents row + Linked File), and it keeps Bases fast.

### 5.4 Issue — `Case/Issues/FraudScienter.md`

```yaml
---
type: issue
aliases: ["Scienter (Fraud, Element 2)"]
parent: "[[Fraud]]"
outline: "1.2"              # manual sort key; agent can renumber
important: true
legal: true                 # legal element vs persuasive theme
msj: true                   # candidate for summary judgment
burden: preponderance
descendants: []             # MATERIALIZED by agent: all child issues, for roll-up filters
eval_wde: neutral
---
Element statement / jury-instruction language…

## Facts on this issue (and children)
```base
filters:
  and:
    - file.inFolder("Case/Facts")
    - note.issues.containsAny(this.file.asLink(), this.note.descendants)
views:
  - type: table
    name: All
    order: [file.name, note.status, note.materiality, note.eval_wde, note.source_cite]
  - type: table
    name: Undisputed + Material (SJ)
    filters:
      and:
        - note.status == "undisputed"
        - note.materiality == "material"
```
```

Roll-up counting (a CaseMap signature) is handled by linking facts to the *most specific* issue and letting the issue note's `descendants` list (maintained by the automation layer whenever the tree changes) widen the filter. This is Principle 3: materialize, don't compute live.

### 5.5 Other entities, research, questions, transcripts

- **Entities/** (`type: entity`, `entity_type: event | place | physical-evidence | pleading | proceeding | other-discovery | demonstrative | other`) with the CaseMap type-specific fields as optional properties (`begin`/`end` for events; `service_date`/`response_date`/`response_received` for discovery; `production_status`/`estimated_cost`/`mission` for demonstratives; `subpoena_served` for proceedings).
- **Research**: `type: authority` (`citation`, `jurisdiction`, `authority_type`, `date_verified`, `issues`, `file`) and `type: extract` (`authority: "[[…]]"`, `order`, `issues`, `eval_*`, `criticality`; passage as body quote). Cite-check freshness = a base view sorted by `date_verified`.
- **Questions = TaskNotes** (already shipped): a question is a task note tagged `#question` with extra properties `criticality: a | b | c`, `question_for: ["[[HawkinsP]]"]`, `category`; the answer accumulates in the body; TaskNotes statuses map Unaddressed → open, In Progress → in-progress, Answered → done. All existing TaskNotes Bases views (agenda, kanban, calendar) apply unchanged — assignment and due-date workflow included.
- **Transcripts**: one note per deposition (`type: transcript`, `deponent: "[[HawkinsP]]"`, `date`, `volumes`, `errata_due`, `file`) + the transcript PDF. Facts cite `Hawkins Depo 112:14`. Where ASCII transcripts are available, a converter script (Phase 2) emits a Markdown transcript with per-page headings and `^p112` block anchors so `[[Hawkins Depo#^p112]]` deep-links; PDF++ page links cover PDF-only transcripts.

## 6. Views — the `.base` spreadsheets (`Case/Views/`)

Shipped as template files, mirroring `TaskNotes/Views/`:

| File | Replaces | Key views |
|---|---|---|
| `chronology.base` | Facts spreadsheet | Chronology (all, date-sorted, TBD on top); Key facts; Disputed; **Prospective (discovery wish list)**; Undisputed+Material (SJ pool); What's New (14 days); Unevaluated; Weak-source audit (`sources` empty ∧ status ≠ prospective) |
| `cast.base` | All Objects / Persons / Orgs | Cast of characters (short name, full name, role, side, key); Witnesses (depo status/date); Key players |
| `documents.base` | Documents spreadsheet | Index (Bates, date, author, type, producing party); Hot docs; Review queue; **Privilege log source** (privilege ≠ none); Exhibits (depo/trial # set) |
| `issues.base` | Issues spreadsheet | Outline (sorted by `outline`, grouped by parent); MSJ candidates; per-user evaluation columns |
| `research.base` | Authorities & Extracts | By issue; cite-check due (stale `date_verified`) |
| `evaluation.base` | Evaluation Comparison / Fact Dashboard | Facts with `eval_a`, `eval_b`, formula `diverges` filter; summaries row = counts by status/eval per view |
| `timeline.base` | CaseWide / TimeMap | **Chronos Timeline Bases view** over the chronology filter (maps `date`/`date_end`/group properties) |

Example core of `chronology.base` (Bases syntax verified against App. E §1):

```yaml
filters:
  and:
    - file.inFolder("Case/Facts")
formulas:
  when: 'if(note.date_display, note.date_display, if(note.date, note.date.format("YYYY-MM-DD"), "TBD"))'
  sortkey: 'if(note.date, note.date, date("1000-01-01"))'   # TBD sorts to top, as in CaseMap
properties:
  formula.when: {displayName: "Date"}
  note.source_cite: {displayName: "Source(s)"}
views:
  - type: table
    name: Chronology
    order: [formula.when, file.name, note.status, note.materiality, note.key, note.issues, note.source_cite]
    sort:
      - {column: formula.sortkey, direction: ASC}
      - {column: note.date_seq, direction: ASC}
  - type: table
    name: What's New (14d)
    filters:
      or:
        - 'file.ctime > now() - "14d"'
        - 'file.mtime > now() - "14d"'
    sort: [{column: file.ctime, direction: DESC}]
  - type: table
    name: Prospective — discovery wish list
    filters:
      and: ['note.status == "prospective"']
    order: [formula.when, file.name, note.potential_sources, note.issues]
```

Filtering parity: Bases' filter builder covers CaseMap's guided/advanced filters; named views = saved filters; the summaries row (counts, incl. custom formulas) replaces much of the Fact Dashboard; per-user "tag" triage = an editable checkbox column (`flag_wde`) toggled inline. Grouping is single-level — the by-issue *grouping* of the SJ wizard is instead produced per-issue (embedded views in issue notes) or by the report generator (§9).

## 7. Capture workflows (the adoption battleground)

1. **New fact (keyboard-first):** a Templater capture template — `tp.system.prompt`/`tp.system.suggester` chain (fact text, date incl. fuzzy forms, status, materiality, issues from `Case/Issues/`, source cite) — writes the note with the next `F-####` id (user script scans the folder for the max). Exposed as a hotkeyed command and as Meta Bind `templaterCreateNote` buttons on `Case Home.md`. QuickAdd is an optional later refinement, not a dependency (see [plugin-ux-integration.md](plugin-ux-integration.md)). Target: <15 seconds per fact.
2. **Highlight-in-PDF → fact (the Send-to-CaseMap replacement):** PDF++ copy template configured as
   `> "{{text}}"\n> — [[{{file.basename}}#page={{page}}|{{file.basename}} at {{pageLabel}}]]`
   Select text in the evidence PDF → copy → the "New Fact from clipboard" Templater capture pre-fills the quote + source; because evidence files are named by Bates and PDF++ `{{pageLabel}}` reads the PDF's page labels, the cite is exactly `ABC-000123 at 14`. PDF++ highlights are backlinks, so the document page also shows every fact drawn from it.
3. **Transcript → fact:** same PDF++ flow against transcript PDFs (page-level), with the line span typed into `source_cite`; or block-anchor links against converted Markdown transcripts (`[[Hawkins Depo#^p112]]`). Deposition video: Media Extended timestamp links.
4. **Add entity on the fly:** typing `[[NewName]]` in a fact creates an unresolved link; a nightly agent pass (or the folder-note button) turns unresolved links in `Case/Facts` into typed entity stubs (CaseMap's "Add Object on the fly" + Short Name Assistant, automated).
5. **Email:** convert `.msg`→`.eml`/PDF **upstream** (n8n flow on the intake share; msg-handler is dormant and only a viewer) and ingest as documents with `authors`/`recipients`/`date` mapped from headers.
6. **Bulk production intake (Import Linked Files replacement):** an intake script (vault-operator/Claude or plain Python) that: runs `ocrmypdf` (adds text layer, PDF/A), copies files to `Attachments/Evidence/` named by Bates, and emits one document note per file with metadata from the production index (DAT/CSV) if provided. This step is what makes search work (§10).
7. **AI-assisted extraction (the CaseMap+ AI counter):** a Claude skill: read a document/transcript, propose fact notes — each with verbatim quote, pinned page cite, suggested entity links against the existing cast, `status: unsure`, and `review: pending`. A human clears `review` to accept (delete to reject). This is the category's accepted extract-with-citation/human-approval pattern (App. C §5), running on-prem against the vault.

## 8. Analysis workflows

- **Deposition prep:** open the witness note — the embedded views *are* the prep kit (facts mentioning, facts sourced-from, prospective facts for this witness via one more filter, open questions tagged `question_for` this witness). Export to the witness-kit report (§9).
- **Gap analysis:** issues base + summaries per issue view; the "Weak-source audit" view (facts without sources); prospective-facts view per issue = the fact wish list. An agent report enumerates elements with zero supporting facts.
- **Evaluation:** each attorney fills their own `eval_<initials>` column (Bases cells are editable inline); `evaluation.base` filters `eval_a != eval_b` for divergence review; summaries row gives the winning/losing tallies per issue that the Fact Dashboard charted.
- **Settlement/client posture:** the chronology view with evaluation and internal-notes columns simply omitted — audience-scoped views, as the methodology prescribes.
- **Timeline:** Chronos Bases view over any chronology filter → interactive vis-timeline (ranges, groups/swimlanes by issue or side, hover previews); Excalidraw/Mermaid for hand-polished demonstratives.

## 9. Reports (the ReportBook replacement)

Pipeline: **materialize → style → export.**

1. **Materialize:** report notes in `Case/Reports/` contain query blocks whose *results are written into the note as real Markdown* (Dataview Publisher / Dataview Serializer — this is the one place Dataview stays load-bearing, since Bases has no Markdown output), or are generated wholesale by the agent/Obsidian CLI (more controllable ordering, numbering, grouping).
2. **Style & export:** Enhancing Export (pandoc) with a firm `reference.docx` → court/client-ready DOCX or PDF; the exporter renders through Obsidian first, so callouts and most content survive.
3. **Strip internal fields by construction:** report queries select columns explicitly; `## Notes (internal)` sections and `eval_*`/`privilege_basis` fields are simply never selected for external reports.

Shipped report generators (agent commands or Templater templates):

| Report | Source | CaseMap analog |
|---|---|---|
| **Chronology** (full/filtered, client or court variant) | chronology views | Facts spreadsheet print |
| **Summary judgment fact statement** — numbered undisputed+material facts grouped by issue/element, pinpoint cites | SJ pool × issue tree | Summary Judgment wizard |
| **Privilege log** — table of privilege ≠ none documents (date, author, recipients, type, basis) | documents.base | Privilege Log wizard |
| **Cast of characters** (persons/orgs, role, key) | cast.base | By Object / Cast reports |
| **Facts by witness / witness kit** — mentions + sourced + prospective + open questions + exhibits | person note views | By Object: Facts by Person |
| **What's New (14 days)** — new/updated facts, documents, questions | ctime/mtime views | What's New ReportBook |
| **Case Summary book** — cover + issue outline + cast + chronology + doc index + open questions + research | all of the above, concatenated then exported once | Case Summary ReportBook |

Cadence automation: a weekly n8n/cron job (post-webhook or vault-operator) regenerates What's New and mails it — the collaboration heartbeat the methodology demands. PDF-with-embedded-source-documents (CaseMap's paperclip PDFs) is a Phase-4 script (pandoc PDF + `pypdf` attach/merge).

## 10. Search

- **Structured:** Bases filters over properties (the common case; replaces most CaseMap advanced filters).
- **Full-text notes:** core search (now with a vault-wide properties view); Omnisearch (BM25) across notes.
- **Full-text evidence:** guaranteed by the intake rule — *every PDF gets a text layer via ocrmypdf before it enters the vault*. Then Obsidian's built-in PDF search, PDF++ in-viewer search, and Omnisearch (its PDF indexing depends on the unmaintained Text Extractor — treat as best-effort; the text layer also makes plain `rg`/agent search work).
- **Semantic/complex ("all disputed evidence on causation with only weak sources"):** the vault-operator agent — a compound query is a one-sentence ask against structured frontmatter. This replaces CaseMap's operator language with something strictly more capable.

## 11. Data integrity & conventions

- **Vocabulary registry:** `Case/CONVENTIONS.md` (also mirrored into the vault's `CLAUDE.md` for agents) lists every property, type, and allowed values — the replacement for CaseMap's field dictionary. Meta Bind selects in templates keep humans on-vocab; Bases editable cells + property suggestions help; an **agent lint pass** (scheduled) reports off-vocab values, missing dates, facts without issues, unresolved links, duplicate aliases (the Merge Short Names analog).
- **Types:** commit `.obsidian/types.json` so property types (date vs text) are pinned per vault.
- **Attribution:** templates stamp `entered_by`/`entered`; edits tracked by LiveSync revision history (and git where the vault is repo-backed). This is weaker than CaseMap's six stamps but adequate with the review cadence.
- **No dotted property names; filenames alphanumeric + dash** (Bates-style), enforced by templates and lint.
- **file-order stays out of record folders.** The file-order plugin implements manual ordering by *renaming files with numeric prefixes* — allowed in `Case/Reports/` and trial-notebook folders where section order is the information; banned in `Case/Facts|Documents|People|Organizations|Entities` and `Attachments/Evidence/`, where it would corrupt stable-ID/Bates names. Record order always comes from Bases sorts.

## 12. Gap analysis (honest)

| Gap | Severity | Mitigation |
|---|---|---|
| Per-field / per-user security; roles | High for adversarial multi-party vaults; low for a trusting team | Vault-level access (per-matter CouchDB creds); external audiences get exported reports, never vault access; Relay/EVC folder permissions if live external collab is ever required |
| Live # link counts on every row | Medium | Embedded per-entity views + backlinks pane; agent-materialized `n_facts` columns nightly where counts must appear in tables |
| Issue roll-up filtering (ancestor counts) | Medium | Materialized `descendants` lists (§5.4); link to most-specific issue as convention |
| Report polish out-of-box | Medium | Phase-4 pandoc pipeline + reference.docx built once per firm style |
| Transcript page:line ergonomics; word index; video sync | Medium | PDF++ page cites + converter script with line anchors; Media Extended timestamps; accept that TextMap-grade transcript tooling is not replicated — heavy transcript matters may keep a dedicated tool |
| Presentation-grade timeline export (TimeMap/PowerPoint) | Medium | Chronos for working/interactive; export via print/screenshot; Excalidraw for polished demonstratives; scriptable SVG generation later |
| OCR/full-text robustness | Medium | Mandatory ocrmypdf intake; Omnisearch best-effort; agent search as backstop |
| Concurrent-edit conflicts | Low | One-note-per-record makes collisions rare (finer-grained than CaseMap's cell locks); LiveSync conflict UI; keep large media out of sync or tune CouchDB (64 MB request default) |
| Vocabulary/type drift across users | Medium | Registry + Meta Bind + lint agent (§11) |
| Scale: >10k document-notes per matter | Medium | One vault per matter; split evidence-index vaults for mega-matters; Bases `limit`; external index if ever needed |
| No Shepard's/cite-check integration | Low | `date_verified` staleness view; manual/AI cite-check |

**Structural advantages over CaseMap** (the other side of the ledger): plain-text records the firm owns forever (no `.cm14` lock-in, no cloud-export hostage problem); zero license cost; E2E-encrypted self-hosted sync (confidentiality posture CaseMap+ can't match); the full Obsidian graph/backlink/canvas toolset; per-matter-type template evolution in git; and an AI layer with total corpus access running inside the trust boundary.

## 13. Deliberately not replicated

DocManager's 80-format viewer (normalize everything to PDF/A at intake instead); load-file eDiscovery review at scale (stay upstream in a review tool; this vault is the *analysis* layer, as CaseMap was next to Concordance); Bates *stamping* engine (script or Acrobat); trial-presentation (Sanction/TrialPad remain best-of-breed; we export to them via exhibit lists); replicas (LiveSync supersedes); NoteMap (Markdown outlines native); SmartAssist (superseded by the agent).

## 14. Plugin stack changes

Per-plugin UX integration detail lives in [plugin-ux-integration.md](plugin-ux-integration.md). The base build already includes Templater, Buttons, fast-text-color, and vault-operator beyond this branch's `community-plugins.json`, which shrinks the additions list.

| Action | Plugin | Why / role |
|---|---|---|
| Base build (use as-is) | **templater-obsidian** | Entity templates, prompt-chain capture, auto-ID + fuzzy-date user scripts, report loops |
| Base build (use as-is) | **obsidian-meta-bind-plugin** | Record "detail dialog" (inline selects bound to frontmatter = vocabulary enforcement); `templaterCreateNote`/`updateMetadata` button decks |
| Base build (use as-is) | **vault-operator** | MCP surface for all agent workflows (extraction, lint, roll-ups, reports) |
| Base build (niche) | **buttons** | `swap`/`calculate`/inline-Templater niches; Meta Bind is primary for anything metadata-bound |
| Base build (Phase 3) | **fast-text-color** | Issue-coded highlighting themes for transcript digests and witness outlines (internal work-product only) |
| Add | **chronos-timeline** | Timeline views incl. native Bases view (CaseWide/TimeMap analog); active, v3.6.10 |
| Add | **obsidian-enhancing-export** | Pandoc DOCX/PDF reports |
| Add | **dataview-publisher** (or dataview-serializer) | Materialize query results into real Markdown for export |
| Add (optional) | **quickadd** | Macro-based capture refinement if Templater prompts prove limiting |
| Add (optional) | **omnisearch** | BM25 search; PDF indexing best-effort (Text Extractor unmaintained) |
| Add (optional) | **media-extended** | Deposition A/V timestamped cites (v4 goes closed-source; pin v3 if that matters) |
| Keep | dataview | Maintenance mode but stable; inline counts + materialization |
| Keep | pdf-plus | Load-bearing (cites, page links, region embeds); solo maintainer — pin version; ship copy templates in provisioned data.json |
| Keep | tasknotes, excalidraw, folder-notes, floating-toc, custom-attachment-location, obsidian-chat-view, post-webhook, emoji-shortcodes | Roles per the integration doc (questions/docket + time tracking; demonstratives; spreadsheet-tab folders; long-report navigation; evidence filing rules; message-evidence rendering; cadence transport; glyphs) |
| Keep (interim) | msg-handler | Dormant 3 yrs but functional .msg viewer; retire once upstream .msg→.eml/PDF conversion exists |
| Keep (unmanaged) | obsidian-paste-as-html, file-order | Reference-capture and report/binder ordering only — file-order renames with numeric prefixes and is banned from record/evidence folders (§11) |

Pin versions + sha256 in the platform's plugin pillar as usual; when litigation-vault settings stabilize, promote the managed keys into `plugin-policy.json` (e.g., PDF++ copy templates, TaskNotes question fields) so standards propagate to existing vaults.

## 15. Phased roadmap

**Phase 1 — Core model** *(implemented 2026-08-12 on this branch: `Case/` module, `Templates/` + `Templates/scripts/`, `Case/Views/*.base`, `.obsidian/types.json`, seeded Templater/Meta Bind settings — structurally validated; needs a live-Obsidian smoke test)*. `Case/` folder skeleton; templates for fact/person/org/document/issue/authority/extract/transcript with Meta Bind control strips; Templater "New Fact" capture + auto-ID and fuzzy-date user scripts; Meta Bind button deck on Case Home; the seven `.base` view files; `Case/CONVENTIONS.md` + `types.json`; Start Here walkthrough. *Exit test:* enter the Hawkins mini-case (App. A's example) end-to-end; chronology, cast, and per-entity views all answer correctly.

**Phase 2 — Evidence pipeline** *(implemented 2026-08-12: `tools/intake_production.py` — OCR + Bates-naming + document-note generation from production folder/CSV, idempotent, tested against a synthetic production; `tools/convert_transcript.py` — ASCII → page-anchored Markdown transcript, tested incl. form-feed and bare-number page markers; `tools/convert_msg.py` interim .msg→.eml wrapper, n8n flow still pending platform-side; PDF++ data.json seeded with "Fact source (quote + cite)" copy command + "Bates cite" display format as defaults. Live-Obsidian portion of the exit test — 20 highlight-captured facts — pending)*.

**Phase 3 — Analysis layer** *(implemented 2026-08-12: `chronos` plugin enabled + timeline.base carries facts AND dated leads with add-a-Chronos-view mapping instructions; `tools/maintain_rollups.py` descendants materializer (tested: transitive closure, cycle guard, idempotent) + issue-template roll-up filters; `tools/lint_vault.py` conventions cop with `--create-stubs` entity pass (tested; real vault lints clean); **new: investigative-leads subsystem** — `Case/Leads/`, `lead.md` template, `leads.base`, inline `- [ ] … #lead` capture → TaskNotes conversion, sharing the fact fields so leads ride the same timeline; **ISO 8601 profile adopted** — see [iso8601-datetime-feasibility.md](iso8601-datetime-feasibility.md), CONVENTIONS §Dates rewritten, `date` property re-typed datetime, parsers accept space/offset input and normalize to `T`+seconds)*.

**Phase 4 — Reporting.** reference.docx; the seven report generators (§9); What's-New cadence automation; PDF-with-attachments script; audience-scoping conventions test (privilege/eval columns provably absent from external outputs).

**Phase 5 — AI layer.** Claude skills on vault-operator: extract-facts-with-citations (review-gated), depo-prep kit builder, gap-analysis report, cite-check assistant. Guardrails: agents write only `review: pending` records; humans promote.

**Phase 6 — Pilot & harden.** Run one real (or replayed) matter; measure capture friction and view latency at realistic volumes (2–5k facts/docs); tune LiveSync/CouchDB limits for evidence sizes; conflict-resolution drill; then promote stable settings to `plugin-policy.json` and cut a template release.

Sequencing rationale: Phases 1–2 alone already beat the Word/Excel chronology that most teams actually use (App. D §9); everything after compounds on the same records, and nothing requires migration — the data model is fixed from Phase 1.

## 16. CaseMap data migration (if ever needed)

From classic desktop: per-spreadsheet CSV/Excel exports (clear filters first — exports honor them), documents as native files; a converter script maps Facts/Objects/Issues CSVs onto the schemas above, rewriting short names to `[[wikilinks]]` (CaseMap short names are already valid filenames) and Bates numbers to document links. From CaseMap+ cloud: no self-serve full export is documented — extraction is via reports/CSV where available; plan contractually if data lives there today.
