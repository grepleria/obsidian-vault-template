# Obsidian Capability Landscape for a Litigation Case-Analysis System (CaseMap Replacement)

**Research date: 2026-08-11.** Current Obsidian desktop version: **v1.13.6 (2026-08-10)** [7]. All plugin statuses verified online this date unless flagged UNVERIFIED. Target vault already ships: Bases (core), dataview, tasknotes, pdf-plus, meta-bind, excalidraw, folder-notes, msg-handler, custom-attachment-location, paste-as-html, post-webhook, chat-view, emoji-shortcodes, file-order, floating-toc, obsidian-livesync, vault-operator MCP.

---

## 1. Bases (core plugin) — state as of mid-2026

### Versions and view types
- Shipped v1.9 (May 2025): **Table** and **Cards**. v1.10 (Aug 2025) added **List** and **Map** (Map requires the Maps core/companion plugin), plus **groupBy**, and the **public API for plugin-provided view types** [1][4][7].
- v1.11 (Nov 2025) added **summaries/aggregations** (totals, averages, counts on visible rows) and Notion→Bases import [7].
- **Roadmap**: Kanban view for Bases = *in progress* ("Active"); Calendar view for Bases = *planned*; Bases support for Publish = *planned* [6]. "Bases search" (search within a base) shipped Feb 2026 [6].
- Recent 1.13.x work is polish: column resize menu item, automatic column sizing for number properties, formula editor fixes [7].

### Filters
- Two levels: base-level `filters:` (all views) and per-view `filters:`; they are concatenated with AND at evaluation [3].
- Recursive `and:`/`or:`/`not:` groups; conditions are expressions (`file.hasTag("x")`, `note.status == "open"`, `file.inFolder("Cases/Smith")`, `file.hasLink(this.file)`, date comparisons) [3][4].
- GUI filter builder plus an "advanced" raw-syntax editor [4].

### Formulas and functions
- `formulas:` section defines computed properties usable in any view, sortable/filterable like real properties; inline-validated formula editor with autocomplete shipped 1.9.5 [3][8].
- Property namespaces: `note.<prop>` (frontmatter), `file.<field>` (name, basename, path, folder, ext, size, properties, tags, links, ctime, mtime, backlinks), `formula.<name>`, and `this` (the file the base is embedded in / open next to) [2][3].
- **Full function list (mid-2026)** [2]:
  - Global: `if`, `date`, `duration`, `file`, `link`, `list`, `image`, `icon`, `html`, `escapeHTML`, `number`, `min`, `max`, `now`, `today`, `random`.
  - Any: `isTruthy`, `isType`, `toString`.
  - String: `contains/containsAll/containsAny`, `startsWith/endsWith`, `isEmpty`, `lower`, `title`, `trim`, `replace` (string or regex), `repeat`, `reverse`, `slice`, `split`.
  - Number: `abs`, `ceil`, `floor`, `round`, `toFixed`, `isEmpty`.
  - Date: `date()`, `time()`, `format()` (Moment patterns), `relative()`, plus fields `.year/.month/.day/.hour/...`; date arithmetic with duration strings (`now() + '1d'`) [2].
  - List: `contains*`, `filter`, `map`, `reduce`, `flat`, `join`, `sort`, `unique`, `reverse`, `slice`, `isEmpty`.
  - File: `asLink`, `hasLink`, `hasProperty`, `hasTag`, `inFolder`.
  - Link: `asFile()`, `linksTo()`. Object: `keys`, `values`, `isEmpty`. Regex: `matches`.
- **Cross-note lookups exist** (contrary to early "no joins" reporting): since v1.9.7, `note.someLink.asFile().properties.X` reads a *linked note's* properties inside a formula, and `file.backlinks.map(...)` can do reverse rollups. Caveats confirmed on forum: measurable performance cost, and the table does **not** auto-refresh when the *source* (looked-up) note changes — manual reload needed [11]. So: joins/rollups are possible but second-class; design so that row-local properties carry the truth.

### Table view specifics
- Inline editing of property values directly in cells (Bases is read-write; Dataview is read-only) — one of its headline advantages [8][10].
- Row heights: short/medium/tall/extra-tall; column resize/reorder; new-note creation from the view (`createFileForView`, filters can pre-fill frontmatter) [5][12].
- **Summaries row** (right-click column header): Empty/Filled/Unique for all types; Average/Min/Max/Median/Range/Stddev/Sum for numbers; Earliest/Latest/Range for dates; Checked/Unchecked for checkboxes; **custom summary formulas** via `values` keyword (e.g. `values.unique().length`) [3][5].
- `groupBy`: one property + direction (single-level grouping only) [3][4].
- Copy view to clipboard (Markdown table / spreadsheet-pasteable) and **CSV export** built in [4].

### .base YAML format (example) [3]
```yaml
filters:
  and:
    - file.inFolder("Facts")
    - note.case == this.file.asLink()
formulas:
  overdue: 'if(note.due and note.due < today(), "OVERDUE", "")'
properties:
  note.status: {displayName: Status}
views:
  - type: table
    name: Chronology
    filters: ...
    order: [file.name, note.date, note.source]
    groupBy: {property: note.issue, direction: ASC}
    limit: 500
    summaries:
      note.amount: Sum
```
- Embedding: `![[File.base]]` (first view) or `![[File.base#ViewName]]`; also ` ```base ` code blocks inline in any note [1][4]. `this` resolves to the embedding note — this is the key mechanism for "show all facts linked to this person/issue" dashboards [3][8].

### Plugin API for custom views
- Official TypeScript API since 1.10.0/1.10.2: `Plugin.registerBasesView()`, `BasesView` (gets `data: BasesQueryResult` of `BasesEntry` items, `config: BasesViewConfig`, `allProperties`, abstract `onDataUpdated()`), `BasesViewRegistration`, `createFileForView()` (1.10.2+) [12].
- Known adopters: **TaskNotes** (tasknotesTaskList/Kanban/Calendar/MiniCalendar views) [56], **Chronos Timeline** (timeline Bases view) [20], at least five community Kanban views (kanban-bases-view, better-kanban-bases-view, kanban-bases-view-cl, kanban-base, bases-kanban), Task Manager Bases View [13], **Canvas Bases** (Bases result set → spatial canvas board with edges/groups, JSON Canvas export; TaskNotes companion) [55]. Ecosystem is growing fast; API gaps reported (e.g. active groupBy not fully exposed) [13].

### Performance & limitations vs a real database
- Anecdotally solid into the low thousands of files; community concern that full-vault scans degrade past ~10k notes (forum feature request to source Bases from CSV/JSON cites this) [49]. General Obsidian large-vault pain (startup, mobile) dominates before Bases-specific limits; 40k-note vaults reported "unusable" on iPhone with Sync [49].
- Practical performance advice: avoid `file.backlinks` in hot formulas, limit card images on mobile, use view `limit` [8].
- Hard limitations today: rows = files only (no querying list items/tasks inside notes — TaskNotes' file-per-task model neatly sidesteps this); no inline query in a sentence; single-level groupBy; no relational integrity/foreign keys; lookups don't auto-refresh; no Publish support yet; relations/rollups export as plain text [8][10][49].

## 2. Dataview vs Datacore in 2026
- **Dataview**: last release 0.5.70 beta ≈ mid-2025; 4.75M downloads; effectively **maintenance mode / stagnant** ("developer went quiet"), still stable [9][14]. Still needed for: inline queries in prose, task/list-item queries, `dataviewjs` arbitrary computation and custom rendering [9][10].
- **Datacore** (blacksmithgu's successor): still **work-in-progress beta**, NOT in the community plugin store (manual/BRAT install); React components, live-editable tables, claims 2-10x Dataview performance; updates every few weeks but no 1.0 [9][15]. Not a safe foundation for a production legal system yet.
- 2026 consensus: Bases first for dashboards/views; keep Dataview (or dataviewjs) for the few places Bases can't reach; Datacore = watch list [9][10].

## 3. Property / metadata tooling
- **Core Properties types**: Text, List, Number, Checkbox, Date, Date & time, **Tags** (7 types; `tag/alias/cssclass` singular forms dropped in 1.9). Type is **per property name, vault-wide**. Defaults: tags, aliases, cssclasses (+ publish keys) [5].
- Links in properties: quoted wikilinks in Text/List properties are first-class — shown in graph/backlinks and **updated on rename** (see §12 caveat about dotted property names) [5][50].
- Not supported in core: nested objects (source-mode only), markdown rendering in values, bulk editing (docs literally recommend VS Code), and there is **no validation/schema system** in core [5]. New in 1.12/1.13: **Global Properties view** ("All properties" pane) — vault-wide property list, right-click rename-everywhere, shows auto vs manual type assignment, multi-select delete [51].
- **Metadata Menu** (fileClass schemas, typed fields, lookup fields): v0.8.12, ~6 months old, 274k downloads; author explicitly "can't dedicate much time anymore", seeking contributors → **at-risk dependency**; known conflict with Sync-created files triggering fileClass selector [16]. Treat as optional enhancement, not foundation.
- **Meta Bind**: v1.5.1 (~2 months old), 424k downloads, actively maintained; inline `INPUT[toggle:done]`-style fields bound to frontmatter, view fields, buttons (spiritual successor of Buttons plugin) that can run Templater templates, JS, commands; real-time two-way sync with properties [17]. Solid choice for forms/UX inside notes (already in stack).

## 4. Capture / templating
- **Templater**: actively maintained (maintainer: Zachatoo); v2.16.4 era; had a January 2026 incompatibility (frontmatter not inserted on new files with Obsidian 1.11.4) — since patched, but pin/test versions when Obsidian updates [18].
- **QuickAdd**: actively maintained (v1.14+ during 2025-26); four primitives — Template, Capture, Macro (chained actions + user scripts), Multi; `{{VALUE:field}}` prompt placeholders for "new entity from template with prompted fields"; macros can run arbitrary JS (used for auto-incrementing IDs by scanning existing files / storing a counter) [19].
- Patterns verified in community use: QuickAdd macro → prompt for fields → Templater template writes typed frontmatter; auto-increment via QuickAdd user script or Templater `tp.user` script that greps highest existing `EX-####`/`FACT-####` and +1s it. (Exact scripts: community recipes, UNVERIFIED individually.) The **Obsidian CLI** (see §10) can also create notes with properties from shell, which is the cleanest path for agent-driven ID assignment [52].
- Meta Bind buttons can front-end QuickAdd/Templater actions inside entity notes [17].

## 5. Timeline visualization (2026)
| Tool | Status mid-2026 | Fit |
|---|---|---|
| **Chronos Timeline** (clairefro) | v3.6.10, ~3 months old; 54k downloads; active [20] | **Best fit.** vis-timeline-based interactive timelines from markdown; events `-`, periods `@`, points `*`, markers `=`; ranges `[2020-01-01~2024-06-30]`; down-to-second precision, BCE; colors + `{Group}` swimlanes; wikilinks in items (hover preview); **native Bases view** (maps `start`/`end`/`content`/`color`/`group` properties, formulas can override) → a filtered fact chronology becomes a timeline with zero glue code; dataviewjs generation; AI text→timeline; folder-wide timeline command [20]. Image/PDF export not documented — screenshot or print workaround (UNVERIFIED: no native export found). |
| **Timelines (Revamped)** (seanlowe) | v2.4.0 (release date not shown on stats page) [21] | Vertical/horizontal timelines from tagged notes + frontmatter; spans, arrows between events, groups. Maintained but smaller. |
| **Markwhen plugin** | v0.0.7, ~1 year stale, 55 open issues → **minimally maintained** [22] | Markwhen syntax is excellent for fuzzy/ISO dates but the Obsidian plugin is the weak link. |
| **Mermaid gantt/timeline** | Native in Obsidian markdown; fine for small static charts, poor at hundreds of events; Gantt Tracker plugin adds actuals/comments [54] | Court-filing-friendly via export plugins since it renders in exported HTML/PDF. |
| **Canvas / Excalidraw** | Excalidraw actively maintained (monthly releases, Aug 2026 activity) [57]; Canvas Bases plugin lays out Bases results spatially [55] | Manual/scripted layouts; Excalidraw Scripting Engine could generate timelines (UNVERIFIED: no ready-made litigation timeline script found). |
- Fuzzy dates: none of these natively model "circa/before/after" — convention needed (e.g. `date_precision` property + formula-derived display; Chronos requires a concrete date, so store `date-earliest`/`date-latest` and render ranges).
- Hundreds of events: Chronos (vis-timeline) is the only verified interactive option built for that scale; forum users report Bases-driven Chronos handles filtering by property via the base's own filters [20].

## 6. PDF++ (pdf-plus)
- Author RyotaUshio; ~589k downloads; **active but in deliberate slow-release phase**: "working on v1.0.0, extensive refactoring... won't see major updates for a few months aside from minor bug fixes"; solo student maintainer (bus-factor risk) [23].
- Verified features [23]:
  - Highlight = backlink: annotate by linking to a text selection; backlinks highlight in the viewer; no modification of the PDF file itself (annotations live in your notes) — plus optional experimental mode that writes highlights INTO the PDF.
  - **Copy-format templates** with variables `{{pageLabel}}`, `{{page}}`, `{{file.basename}}`, `{{text}}` etc. → can emit exactly `Doc.pdf, p.14` or `(Exhibit 12 at 14:3)`-style cites; multiple named formats + color palette in toolbar.
  - Page-level links `#page=14`; selection params `&selection=...`; `&color=`, `&rect=` for **rectangle-region embeds** (embed a clipped region of a page in a note).
  - **Page labels supported and editable** → Bates-friendly: `{{pageLabel}}` cites the printed/Bates label rather than the physical page index, and you can fix label offsets in-app.
  - External PDFs (outside vault) linkable; Vim keybindings; integrates with Hover Editor/Better Search Views.
- Native Obsidian "PDF annotation" is on the roadmap but blocked "awaiting native PDF.js support" — PDF++ remains the only real option [6].

## 7. Document / evidence handling
- **OCR**: Text Extractor (scambier) v0.7.0, 8 months old, **explicitly unmaintained** ("can't dedicate any more time... PRs welcome"); Tesseract.js + pdf-extract; PDFs "often fail"; no mobile extraction (cached JSON syncs to mobile) [25]. Alternatives: obsidian-ocr (MohrJonas; system Tesseract) and OCR Extractor (batch, whole-vault) [26] — both niche. **Recommended pipeline for legal volume: external `ocrmypdf` batch pass (adds text layer + optional sidecar text, PDF/A output) before ingest** — standard tooling, actively maintained [27]; then Obsidian search/Omnisearch reads the text layer.
- **Full-text search**: Omnisearch v1.30.1 (July 2026), 1.6M downloads, actively maintained, BM25 ranking; PDF/image indexing **depends on the unmaintained Text Extractor** [24][25]. Core search in 1.13 still lacks relevance sort ("Sort search results by relevance" = roadmap planned) [6]. PDF++ also piggybacks Obsidian's built-in PDF text search.
- **Email**: msg-handler (in stack) is **dormant** — v0.0.6, 3 years old, 9 open issues; does render .msg/.eml + indexes for search [28]. Newer .eml options: Email Reader (eml-reader) v1.1.2 (Apr 2025, embeds .eml like an image), Embed EML (sandboxed iframe rendering), EML Email Viewer (2026, read-only viewer w/ headers, attachments, MIME source — was pending directory approval) [28]. No maintained .msg-specific alternative found → for Outlook-heavy matters, convert .msg→.eml/PDF upstream (e.g. via the sync-node or n8n) rather than rely on msg-handler long-term.
- **A/V with timestamps**: Media Extended (aidenlx) — active; local files + YouTube/Vimeo; clickable timestamps, timed embeds w/ loop, transcript search, screenshot capture; **v4 will be closed-source** (v3 stays MIT) [29]. Good for deposition video/audio review with timestamped cites.
- **Bulk import of folder trees**: no turnkey "import tree with metadata" plugin. Verified building blocks: official Importer plugin (Notion, Evernote, **Airtable→Bases as of Aug 2026** [53]); **Obsidian CLI** file CRUD + property management for scripted ingest [52]; Auto Note Importer (creates notes from external DB rows e.g. Airtable/Supabase) [64]; custom-attachment-location (in stack) governs attachment placement. Practical answer: ingest script (Python/Node or the vault-operator MCP agent) that walks the tree, copies files, and emits one metadata note per document — this is what community legal/academic pipelines do [43][62][63].

## 8. Reports / export
- **Enhancing Export** (mokeyish): v1.11.1, ~6 months old, 430k downloads, maintained; pandoc-based; Markdown/HTML/docx/LaTeX/PDF; custom pandoc command templates with variables; **renders via Obsidian's own renderer first**, so callouts/mermaid/and *some Dataview output* survive into docx [30]. **Pandoc Plugin** (obsidian-community/OliverBalfour): exports raw markdown → **Dataview/Bases blocks export as code, not results** [31].
- **Materialization tools** (needed because .base views have no markdown output — only manual copy/CSV [4]):
  - **Dataview Publisher**: writes DQL/dataviewjs results as real markdown between `%% DATAVIEW_PUBLISHER %%` comment markers, auto-updates on save [32].
  - **Dataview Serializer** (dsebastien): same idea; serialized output also makes links real (graph-visible) [32].
  - No Bases-equivalent materializer verified yet (UNVERIFIED: "Bases to markdown" plugins may exist but none surfaced); workaround = keep report queries in Dataview for materialization, or copy-as-markdown from the Bases toolbar, or generate tables via script/CLI.
- **Court-ready docx**: realistic pipeline = materialize query output → Enhancing Export (custom reference.docx for firm styles) → Word. Table fidelity through pandoc is good for plain tables (grid/pipe), loses complex styling; footnotes/citations fine. Mail-merge-like generation: Templater loops over dataview query results inside a "report template" note, then export — established community pattern (UNVERIFIED: no single canonical writeup).

## 9. Collaboration / multi-user
- **obsidian-livesync** (in stack): hit **v1.0.0 on 2026-07-27** — active, 12k stars; real-time replication via CouchDB, also S3/R2/MinIO object-storage and experimental P2P (WebRTC) backends; E2E encryption; Customization Sync (beta) for settings/plugins [33]. Conflict handling: CouchDB leaf-revision detection → automatic merge for "simple conflicts" (incl. same-file sensible merges), else timestamp-based or **manual diff-resolution UI**; GC V3 (1.0.0) protects live conflict branches [33]. Designed for one user's devices; **works for small teams but has no permissions, no presence, whole-vault replication** — concurrent same-file edits produce conflict resolutions, not live co-editing [33].
  - **Limits that matter for evidence vaults**: CouchDB `max_http_request_size` 64MB default (attachments chunked, but large binaries strain it), configurable `max_attachment_size` (4GB default in modern CouchDB); LiveSync chunks large files, and users report MP4s "exceed maximum size" errors and severe slowdown on very large single files (thousands of chunks) [33][34][49]. Plan: keep huge media out of the synced vault or raise CouchDB limits + LiveSync chunk settings; test before committing.
- **Obsidian Sync (official)**: shared vaults, max **20 collaborators**, every collaborator needs a Sync subscription; **no fine-grained permissions** (everyone = owner-level except invites); no live co-editing (async merge on sync) [35]. **"Multiplayer" (live collaborative editing) is on the official roadmap as planned**; "Obsidian for Work" (workplace config controlling plugin access) is *in progress* [6].
- **Relay (system3/No-Instructions)**: CRDT (yjs) real-time co-editing of designated shared folders; free ≤3 users; Hobby $5/mo (6 seats, 10GB); Business plans w/ advanced permissions; self-hosted Relay Server option (data on your infra) but **auth/permissions Control Plane stays on relay.md except full on-prem Enterprise (waitlist)** [36]. **EVC Team Relay**: open-source (Apache-2.0) fork with self-hosted server (docker compose), no user limits, folder sharing + web publishing [37]. **Peerdraft**: maintained 2026, real-time collab incl. experimental canvas sync [38].
- **Permissions/read-only subsets**: nothing native. Options: LiveSync per-database CouchDB accounts (vault-level, not folder-level); Relay Business "advanced permissions" (folder-level roles) [36]; git-based workflows (branch/PR review = the only true approval gate); or architectural split — multiple vaults (e.g. read-only reference vault distributed one-way, working vault two-way). For this platform, CouchDB-level access control + one-vault-per-matter is the realistic model.
- Git workflows still common for teams (obsidian-git), but poor with binary evidence files and merge conflicts in YAML; fine for template/config repos like this one.

## 10. Automation / AI
- **post-webhook** (in stack, Masterb1234): sends note (+parsed YAML frontmatter +attachments, base64) to any webhook (n8n/Make/Zapier); can **process the response** — JSON `{content, attachments[]}` gets written back into the note/vault → two-way automation primitive [39].
- **obsidian-local-rest-api** (coddingtonbear, 2.6k stars): HTTPS REST + **built-in MCP server since v4.0 (May 2026)** — `vault_read`, `vault_patch`, `search_query`, etc.; `claude mcp add --transport http obsidian https://127.0.0.1:27124/mcp/`. **Security: v4.1.3 (June 2026) patched an authenticated path-traversal; require ≥4.1.3** [40][61]. This is the mainstream alternative/complement to the platform's vault-operator MCP plugin.
- **Obsidian CLI** (official, shipped Feb 2026, v1.12+): terminal control of the running app — file CRUD, full-text search with JSON output, frontmatter/property management, tags/tasks/bookmarks, templates, plugin control; desktop only, app must be running (auto-launches) [6][52]. Community reports pairing it with Claude Code reduces tool-call overhead vs MCP for bulk operations [52].
- **Smart Connections**: local-embedding semantic search + chat; moved to $20/mo subscription model in 2025 for premium features (local embeddings still free) [41]. **Copilot for Obsidian**: v3.3.3 (~3 months old), 1.67M downloads; BYO-key free tier; chat-with-vault, agents, reads PDFs/images/web; Plus/Believer paid tiers [42].
- **LLM→structured-notes extraction (the CaseMap-critical workflow)** — verified prior art:
  - Claude Code operating directly on a vault with a root `CLAUDE.md` defining conventions; agent reads PDFs and emits typed frontmatter notes; outputs segregated in dedicated folders [62].
  - **obsidian-paper-vault-skill**: a Claude Code *skill* converting PDFs → structured summary + atomic notes, PyMuPDF extraction, "text-only enforcement" against hallucination [63].
  - family-court-strategist (see §11) ships Claude prompts that do forensic document analysis into evidence/contradiction notes [43].
  - Pattern consensus: consistent YAML schema + CLAUDE.md conventions + agent writes via MCP/CLI/REST; human reviews diffs (git or LiveSync history).

## 11. Prior art — "Obsidian for litigation"
Direct CaseMap-style precedents are thin; nothing found at the fact/issue/source-linking sophistication planned here. Found:
- **Obsidian Forum: "Any lawyers or legal practitioners using Obsidian?"** (thread #2057, running since 2020, 55+ posts): mostly legal research/knowledge bases, case-brief templates, clause libraries; recurring limitations: PDFs/Office files are the firm's reality and live poorly in markdown, no cite-checking vs Lexis/Westlaw, confidentiality → client files kept out of vault, DEVONthink used alongside for documents [45].
- **family-court-strategist** (GitHub, MIT, 2026): the closest structural match — vault template with 13 templates (incidents, communications, affidavits, orders, person profiles), **Evidence Matrix** (allegation×evidence with strength ratings), **Contradiction Engine**, Coincidence (timing) Map, Dataview dashboards, plus Claude prompts for document forensics. Tiny adoption (11 stars, 2 commits) but validates the data model: entity notes + typed frontmatter + dataview rollups + LLM analysis [43].
- **aequitassaint law-school gist**: comprehensive law-school vault (case briefs, AI concept extraction) — education-focused, not litigation ops [44].
- **"Modern Note-Taking for Lawyers with Obsidian"** — Kennedy-Mighell Report podcast ep. 268 (Oct 2023): advocacy-level, no case-management specifics [48].
- UNVERIFIED (source sites' TLS certs expired during research): efficientstuff.com "How I Use Obsidian as a Lawyer" (advocate using Obsidian for case notes + trial prep) and deskoflawyer.com "9 Effective Ways Lawyers Can Take Notes in Obsidian" [46][47].
- Takeaway: the niche is open. Known failure modes to design around: document-format friction (solve via PDF++/ingest pipeline), collaboration (LiveSync already chosen), and chronology tooling (solve via Bases+Chronos), all of which are 2025-26-era solvable — the older threads predate Bases.

## 12. Scale & robustness
- **Vault size**: 7k notes on Apple Silicon reported smooth; 30-40k+ notes → slow startup and search on desktop, mobile "almost unusable" with 40k under official Sync [49]. Dominant factors per 2026 forum triage: plugin startup cost (measure via debug startup time), cloud-drive interference (OneDrive etc.), antivirus scanning [49]. Bases full-vault scans are the next bottleneck at ~10k+ files [49]. Design implication: one vault per matter (or per matter-cluster), not one mega-vault; keep raw evidence in attachments but consider externalizing bulk media.
- **LiveSync/CouchDB**: see §9 limits (64MB request default, chunking overhead on big files, GC now protects conflict branches) [33][34].
- **Property type conflicts**: property types are vault-wide per name — a `date` property that some notes fill with text renders as invalid; multi-user vaults amplify this. Mitigations: Global Properties view (rename/type audit) [51], types.json under git in `.obsidian`, Meta Bind inputs constraining entry, agent-side validation.
- **Filename constraints**: forbidden chars `# ^ [ ] |` plus OS rules (`: / \` etc.); cross-platform (Windows reserved names, path length) matters for Bates-numbered files — safest to use Bates/doc-ID filenames `ABC-000123.pdf` (alphanumeric+dash) and keep display titles in properties/aliases.
- **Link integrity on rename — VERIFIED CURRENT BEHAVIOR**: with "Automatically update internal links" on, Obsidian updates body links AND **quoted wikilinks inside frontmatter properties** on rename. **Confirmed bug: properties whose names contain dots (e.g. `Person.name`) are skipped — links in them silently break; reported Jul 2025, still unresolved as of v1.12.5 / Mar 2026** → never use dots in property names [50]. Renames while a LiveSync peer is offline can also produce conflict copies — prefer stable IDs as filenames, human-readable aliases.
- Link-in-property ecosystem note: property links appear in graph/backlinks and are filterable in Bases via `note.propname.linksTo(...)` / `file.hasLink(...)` — so issue↔fact↔source linking can live entirely in typed frontmatter [2][5].

---

## Sources
1. https://obsidian.md/help/bases — Bases intro (help.obsidian.md now redirects to obsidian.md/help)
2. https://obsidian.md/help/bases/functions — full Bases function reference
3. https://obsidian.md/help/bases/syntax — .base YAML syntax, summaries, `this`
4. https://obsidian.md/help/bases/views — views, filters, embedding, CSV export
5. https://github.com/obsidianmd/obsidian-help — en/Editing and formatting/Properties.md; en/Bases/Layouts/Table view.md
6. https://obsidian.md/roadmap/ — roadmap (Kanban view active; Calendar, Publish-Bases, Multiplayer planned; CLI Feb 2026; Airtable import Aug 2026)
7. https://releasebot.io/updates/obsidian — 1.13.x release notes (v1.13.6 2026-08-10); v1.10/1.11 highlights
8. https://got.md/obsidian-bases/ — "Obsidian Bases: The Complete Guide (2026)"
9. https://abdulkadersafi.com/blog/dataview-vs-datacore-vs-bases — comparison, 2026-07-19
10. https://medium.com/@lennart.dde/obsidian-cheat-sheet-bases-vs-dataview-225b08f5bcf2 — Bases vs Dataview capabilities
11. https://forum.obsidian.md/t/bases-formula-cross-note-lookup-rollup/101990 — asFile() cross-note lookup since 1.9.7 + caveats
12. https://docs.obsidian.md/Reference/TypeScript+API/BasesView (+ /BasesViewRegistration, /BasesViewConfig, Plugin/registerBasesView) — Bases view API
13. https://community.obsidian.md/plugins/kanban-bases-view (+ bases-kanban-view-ttvl, kanban-bases-view-cl, kanban-base, bases-kanban, task-manager-bases-view) — community Bases views
14. https://www.obsidianstats.com/plugins/dataview — Dataview 0.5.70, ~1yr stale
15. https://github.com/blacksmithgu/datacore — Datacore WIP status
16. https://www.obsidianstats.com/plugins/metadata-menu + https://github.com/mdelobelle/metadatamenu — v0.8.12, maintainer stepping back
17. https://www.obsidianstats.com/plugins/obsidian-meta-bind-plugin + https://www.moritzjung.dev/obsidian-meta-bind-plugin-docs/ — v1.5.1
18. https://github.com/SilentVoid13/Templater + issue #1683 — maintainer Zachatoo; Jan 2026 frontmatter bug
19. https://quickadd.obsidian.guide/ + https://github.com/chhoumann/quickadd — QuickAdd docs
20. https://github.com/clairefro/obsidian-plugin-chronos + https://www.obsidianstats.com/plugins/chronos — Chronos v3.6.10, Bases view
21. https://www.obsidianstats.com/plugins/timelines-revamped — v2.4.0, seanlowe
22. https://www.obsidianstats.com/plugins/markwhen — v0.0.7, stale
23. https://github.com/RyotaUshio/obsidian-pdf-plus + https://www.obsidianstats.com/plugins/pdf-plus + https://ryotaushio.github.io/obsidian-pdf-plus/ — PDF++ features/status
24. https://www.obsidianstats.com/plugins/omnisearch + https://github.com/scambier/obsidian-omnisearch — v1.30.1 Jul 2026
25. https://www.obsidianstats.com/plugins/text-extractor + https://github.com/scambier/obsidian-text-extractor — v0.7.0 unmaintained
26. https://github.com/MohrJonas/obsidian-ocr + https://www.obsidianstats.com/plugins/ocr-extractor — OCR alternatives
27. https://www.marktechpost.com/2026/06/28/ocrmypdf-tutorial-convert-scanned-documents-into-searchable-pdf-a-files-with-sidecar-text-extraction-and-batch-processing/ + https://github.com/ocrmypdf/OCRmyPDF
28. https://www.obsidianstats.com/plugins/msg-handler (dormant v0.0.6) + https://community.obsidian.md/plugins/eml-email-viewer + https://www.obsidianstats.com/plugins/eml-reader + https://github.com/useroption3/obsidian-embed-eml
29. https://github.com/aidenlx/media-extended + https://www.obsidianstats.com/plugins/media-extended — Media Extended, v4 closed-source note
30. https://github.com/mokeyish/obsidian-enhancing-export + https://www.obsidianstats.com/plugins/obsidian-enhancing-export — v1.11.1
31. https://github.com/obsidian-community/obsidian-pandoc — Pandoc plugin
32. https://community.obsidian.md/plugins/dataview-publisher + https://www.dsebastien.net/the-complete-guide-to-dataview-in-obsidian/ (Dataview Serializer)
33. https://github.com/vrtmrz/obsidian-livesync + /releases/tag/1.0.0 (2026-07-27) + https://deepwiki.com/vrtmrz/obsidian-livesync/4.2-conflict-resolution + issues #469, #415
34. https://docs.couchdb.org/en/stable/ + https://github.com/apache/couchdb/issues/769 + PR #1200 — CouchDB request/attachment size limits
35. https://obsidian.md/help/sync/collaborate + https://obsidian.md/sync — shared vaults, 20-user limit, no fine-grained permissions
36. https://community.obsidian.md/plugins/system3-relay + https://docs.relay.md/features/hosting-options/ + https://github.com/No-Instructions/Relay — Relay pricing/self-host
37. https://github.com/entire-vc/evc-team-relay-obsidian-plugin + https://entire.vc/team-relay/ — EVC Team Relay (Apache-2.0)
38. https://github.com/peerdraft/obsidian-plugin — Peerdraft
39. https://github.com/Masterb1234/obsidian-post-webhook — Post Webhook
40. https://github.com/coddingtonbear/obsidian-local-rest-api — Local REST API + MCP (v4.0 May 2026; v4.1.3 security fix Jun 2026)
41. https://community.obsidian.md/plugins/smart-connections + https://smartconnections.app/ + https://anthemcreation.com/en/artificial-intelligence/ai-plugins-obsidian-2026-comparison/
42. https://www.obsidianstats.com/plugins/copilot — Copilot v3.3.3
43. https://github.com/odin33g/family-court-strategist — legal vault template prior art
44. https://gist.github.com/aequitassaint/806768e89b26da172fd60ac9c260b771 — law school workflow
45. https://forum.obsidian.md/t/any-lawyers-or-legal-practitioners-using-obsidian/2057 — lawyers thread
46. UNVERIFIED: https://efficientstuff.com/how-i-use-obsidian-as-a-lawyer/ (TLS cert expired during fetch)
47. UNVERIFIED: https://deskoflawyer.com/lawyers-note-taking-in-obsidian/ (TLS cert expired during fetch)
48. https://www.youtube.com/watch?v=KwvcUvYr8Ms — Kennedy-Mighell Report ep. 268 (2023)
49. https://forum.obsidian.md/t/performance-on-large-vaults/114864 + /t/performance-issues-on-iphone-14-pro-with-large-vault-40-000-notes-using-obsidian-sync/98759 + /t/bases-data-source-from-single-csv-json-special-markdown-file-instead-of-note-properties/103622 — scale reports
50. https://forum.obsidian.md/t/property-names-with-dots-break-link-updating-on-note-rename/102860 — frontmatter link rename behavior + dot bug (open as of Mar 2026)
51. https://obsidian.md/changelog/2026-05-28-desktop-v1.13.0/ + https://obsidian.md/changelog/2026-07-30-desktop-v1.13.4/ — Global Properties view
52. https://obsidian.md/cli + https://www.dsebastien.net/the-complete-guide-to-the-obsidian-cli-everything-you-can-do-from-the-terminal/ + https://jimchristian.net/blog/2026/02/28/obsidian-cli-claude-code/ — Obsidian CLI
53. https://obsidian.md/help/import/airtable + https://x.com/obsdmd/status/2085108078203252810 — Airtable→Bases import (Aug 2026)
54. https://www.obsibrain.com/blog/mermaid-diagram-a-complete-guide-to-diagrams-as-code-in-2026 + https://community.obsidian.md/plugins/gantt-tracker — mermaid gantt/timeline
55. https://community.obsidian.md/plugins/canvas-bases + https://github.com/Quorafind/Obsidian-Bases-Canvas — Canvas views for Bases
56. https://www.obsidianstats.com/plugins/tasknotes + https://github.com/callumalpass/tasknotes/releases — TaskNotes v4.12.3 (Aug 2026), Bases views, v5 beta + standalone app
57. https://github.com/zsviczian/obsidian-excalidraw-plugin — Excalidraw monthly releases, active Aug 2026
58. https://blog.optional.page/misc/bases/ — Bases tips (backlinks rollup patterns)
59. https://practicalpkm.com/moving-to-obsidian-bases-from-dataview/ + https://practicalpkm.com/bases-plugin-overview/
60. https://www.xda-developers.com/obsidian-bases-turned-notes-into-database-and-cancelled-notion-plan/
61. https://mcp.directory/blog/obsidian-mcp-complete-guide-2026 + https://blog.yamk.net/en/posts/20260607-obsidian-claude-mcp/ + https://awesomeclaude.ai/how-to/use-obsidian-with-claude
62. https://kennethreitz.org/essays/2026-03-06-obsidian_vaults_and_claude_code + https://www.stefanimhoff.de/writing/agentic-note-taking-obsidian-claude-code/ + https://www.makeuseof.com/i-paired-claude-code-with-obsidian-cli-and-it-finally-organized-five-years-of-notes/ + https://dev.to/mibii/claude-code-obsidian-build-a-second-brain-that-actually-thinks-d61
63. https://github.com/podkd7226/obsidian-paper-vault-skill — Claude Code skill: PDFs → structured notes
64. https://github.com/uppinote20/obsidian-auto-note-importer — notes from external DB
65. https://forum.obsidian.md/t/real-time-collaboration-on-canvases-experimental/89027 — Peerdraft canvas collab
