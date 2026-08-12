# CaseMap: In-Depth Feature Analysis

**Date:** 2026-08-11
**Basis:** Five commissioned research reports (Appendices A–E in [research/](research/)), grounded primarily in the official 709-page CaseMap 14 User Guide, the LexisNexis CaseMap Suite help sites, the original CaseSoft methodology white papers by co-founder Greg Krehel, vendor documentation, and 2025–26 market coverage. Inline citations refer to those appendices; every claim there carries a source URL.

---

## 1. Executive summary

CaseMap is LexisNexis's litigation case-analysis tool — the category-defining product for **fact chronology and case analysis** since 1998. Its essence is a small relational database per case with five record families (**Facts, Objects, Issues, Questions, Research**) whose entire value proposition is **linking**: facts link to the people/organizations/documents they mention (via "short names" typed inside fact text), to the issues they bear on, and to pinpoint-cited sources; every analytical output — chronology, deposition prep kit, summary-judgment separate statement, privilege log, trial notebook, timeline — is a *filtered, formatted view* over those links.

Three findings frame the replacement effort:

1. **CaseMap encodes a methodology, not just a UI.** It was built by trial consultants to operationalize a pre-existing discipline: one sourced, classified fact per record; a single canonical short name per case player; an issue outline decomposed to legal elements; deliberate inclusion of *disputed* and *prospective* (hoped-for) facts as the discovery plan. Replicating CaseMap means replicating this discipline with low enough friction that teams sustain it — the historical failure mode is abandonment, not missing features (Appendix D).
2. **The desktop product is frozen; the franchise moved to the cloud.** Desktop development stopped at v14.1 (August 2019). CaseMap Cloud (2022) → CaseMap+ AI (March 2025) carries the same facts/issues/objects model forward as a quote-priced SaaS wired into the Lexis+/Protégé AI ecosystem. Users praise the model and complain about the vehicle: cloud-transition regressions, reliability bugs, opaque pricing, and no documented self-serve full-database export from the cloud product (Appendices B, C).
3. **The 2026 category checklist is well defined.** Competitors (Casefleet, Everchron, Opus 2, Everlaw Storybuilder, Clearbrief, etc.) have converged on table stakes — cited fact chronology, issue/entity linking, document review with full-text search, transcript handling, timelines, reports, real-time collaboration — and are racing on AI fact extraction with human-approved, source-pinned suggestions (Appendix C).

## 2. Product lineage and current status

| Era | Product | Status (2026-08) |
|---|---|---|
| 1998–2006 | CaseMap by CaseSoft (Bob Wiss & Greg Krehel, trial consultants); companions TimeMap, TextMap, NoteMap, DepPrep | Acquired by LexisNexis 2006 |
| 2006–2019 | CaseMap desktop v5→14.1; suite adds Sanction (trial presentation, 2012), Concordance (review); CaseMap Server for SQL multi-user | Desktop frozen at 14.1 (Aug 2019); still downloadable and supported ("legacy"), **no announced EOL** |
| 2022 | CaseMap Cloud — web rewrite absorbing TextMap + TimeMap | Superseded |
| 2024–2025 | CaseMap+ → **CaseMap+ AI** (Mar 4, 2025): AI document/transcript summaries, auto-timelines, heatmaps | Current offering; quote-only pricing |
| 2026 | Integration with Lexis+ **Protégé** (agentic AI platform, Workrooms, customer-held keys) | Rolling out |

Suite fates: **NoteMap** discontinued ~2015; **DepPrep** quietly retired; **Concordance** sold to CloudNine (2018); **Sanction** still sold; **TextMap 9 / TimeMap 6** frozen but downloadable. The independent CaseMap consultancy/training ecosystem is visibly decaying (Appendix C §1.4).

**Architecture (desktop):** one case = one Microsoft Access (Jet) database file (`.cm14` etc.) on a network share, opened concurrently by multiple users; optional SQL Server backend via CaseMap Server + Admin Console (AD auth, roles, per-field security); one-way version conversion; single-sync offline **replicas** for traveling users; case-level fixed time zone; per-record author/scribe/timestamp stamps (Appendix A §1).

## 3. The methodology CaseMap encodes

From the recovered CaseSoft white papers (Appendix D) — this is the substance any replacement must serve:

- **Facts, not documents.** "A document index… conceals facts." Read each document, cull discrete facts, one per record, each carrying a pinpoint source cite (Bates number, or deposition volume/page:line).
- **The well-formed fact:** stands alone ("memory replacement, not memory jogger"), passes the "So what?" test, uses short names throughout ("Hawkins started work at ABI the day after he resigned from Syntech").
- **Fuzzy dates are a feature.** `3/?/99`, date ranges, `NA` for dateless knowledge — "capture what you do know about a date and make what you don't know explicit"; unknowns double as a research to-do list. This is a stated reason generic databases fail at the job.
- **Disputed and prospective facts are deliberately included** — they *are* the discovery plan. Deposition prep = filter to facts you hope to source from this witness.
- **Short-name discipline is the linchpin.** One canonical alias per player, defined in the cast of characters, required in all fact text. Naming drift ("Hyde, HMH, Hyde Memorial…") kills filtering, which kills every payoff.
- **The cast of characters is more than a witness list**: organizations, key documents-as-topics, physical evidence, case jargon (a reusable lexicon); "Role in Case" states the *nexus* ("first police officer to arrive at the accident site"), never a generic label.
- **Issues include persuasive themes, not just legal elements** ("The Plaintiff Is Motivated by Greed…"); elements come from jury instructions.
- **Labor splits by seniority:** juniors cull and enter; seniors link issues and evaluate; associates own chronologies as training with monthly partner critique.
- **Cadence keeps it alive:** weekly what's-new reports to team and client; quarterly client chronologies with new-fact markers; 1–2×/year issue-driven gap-analysis sessions (per-issue mini-chronology + fact wish list).
- **Everything degrades to paper.** "Three-ring binders never run out of power." Every view must print as a clean, audience-scoped report (hide evaluation and privilege columns for opposing counsel/clients).

## 4. Data model

Five spreadsheet families; columns are **fields** (four categories: Trait, Evaluation, per-user; **# link-summary** read-only counts with drill-down; Update History stamps). Users add custom fields (types: checkbox, date, description, evaluation, fixed list, open-ended list, numeric, text, currency) and even whole custom object spreadsheets. Full field-by-field inventories are in Appendix A §3; the analytical essentials:

### 4.1 Facts (the chronology)
One row per fact. Key fields: **Date & Time** (fuzzy dates `05/??/2008`, ranges, before/after indicators `<06/15/97`, per-fact time zone, `#n` same-moment sequence, `TBD` sorts to top, `NA` for dateless), **Fact Text** (10k chars, short-name aware), **Source(s)** and **Potential Source(s)** (short-name aware — this is how facts link to source documents/depositions), **Source Quote** (verbatim capture), **Status+** (Undisputed / Disputed by: Us / Disputed by: Opposition / Prospective / Unsure), **Material** (Yes/No/Unsure), **Key** flag, per-user **Evaluation** columns (Heavily For Us ↔ Heavily Against Us), **Linked Issues**, and # counts (# Issues, # Objects, # Source(s), # Questions).

### 4.2 Objects (the cast of characters)
All Objects + 11 sub-spreadsheets: fixed **Persons, Organizations, Documents**; renamable **Other Physical Evidence, Events, Places, Pleadings, Proceedings, Other Discovery, Demonstrative Evidence, Other Objects**. Common fields: Full Name, **Short Name** (unique 30-char link token), Role In Case, Key, Linked File, # counts (# Facts, # Key Facts, # Undisputed Facts, # Prospective Facts, # Sourced Facts…). Notable type-specific fields — Persons: Works For+, Counsel, Deposition Date/Status, At Trial, Calling Party; **Documents: Bates Begin/End, Date, Author+, Recipient(s), Type+, Producing Party+, Privilege+ (drives the Privilege Log), Review Status, Depo/Trial Exhibit #, v14 Prod Bates Range**; Demonstrative Evidence: Production Status, Estimated Cost, Mission Statement.

### 4.3 Issues
Hierarchical outline, unlimited depth, hard-coded 1 / 1.1 / 1.1.1 numbering. Fields: Full/Short Name, Description, Burden of Proof+, Jury Instruction, Legal Flag, Subject of MSJ flag, per-user Evaluation, and a rich # battery (# Facts, # Facts Disputed by Us/Opposition, # Undisputed, # Prospective, # Authorities/Extracts…). **Link counts roll up: a link to a child issue counts on every ancestor.**

### 4.4 Questions
Task management fused to the case: Question Text (short-name aware), Assigned To, Due Date, Answer, Answer Status (Unaddressed → In Progress → Answered), Criticality (A/B/C scale), Category+, linked issues/elements.

### 4.5 Research
**Authorities** (Name, Citation, Jurisdiction+, Type+, Date Verified, linked issues/file) and **Extracts from Authorities** (Extract Text, Order, per-user eval, Criticality), plus a combined split-screen view. Populated largely by Send-to-CaseMap from Lexis research services.

## 5. The linking system

- **Short names** are auto-generated (Philip Hawkins → `HawkinsP`; Anstar Biotech Industries → `ABI`; documents default to their **beginning Bates number**), unique, 30 chars, no spaces/punctuation, case-insensitive matching.
- Typing a short name in any description field auto-links the record to that object (blue underline while editing); links power the # counts, "all facts mentioning X" filters, and by-object reports. A **Link Assistant** autocompletes short names (Ctrl+Space); right-click **Add Object on the fly** captures new entities mid-entry; **renaming a short name does not break links**; a **merge** utility de-duplicates objects.
- **Short Name Assistant** batch-links after bulk imports; **Object Recognition** (v13+) runs entity detection (persons/orgs/places) over text arriving via Send-to-CaseMap, suggesting matches; **Search Link Assistant** expands full-text queries to matching object names.
- **Issue linking**: a checkbox **Issue Linking pane** beside any spreadsheet; typing issue short names in Linked Issues; a **Bulk Issue Linker** links every record in the current filtered view to chosen issues.

## 6. Analysis machinery

- **Evaluation:** per-author evaluation columns (only the owner can edit theirs; everyone can see all) on a fixed Weight scale; an **Evaluation Comparison** matrix highlights where two evaluators diverge (green/red cells, drill-down). v14 adds **Fact Cards** (drag-and-drop issue/evaluation triage) and a **Fact Dashboard** (donut/bar charts per important issue; "winning fact" = substantiated + material + undisputed; Shepard's Signal roll-ups; case totals).
- **Filtering:** instant filter by selection (stackable to 37 levels); guided filters (Linked to Issue/Object, Containing Text, Added in last N days); an Advanced Filter builder over any field including hidden ones, with AND/OR combination and a Venn preview; **saved filters** per user; special "What's New since date" filter. **Tagging** marks matching records with an icon while keeping all rows visible.
- **Sorting:** up to 3 levels; description fields are not sortable. **Views:** named field layouts per user, shareable (v14); views double as WYSIWYG report layouts. **Detail dialog** shows one record's full field set; **List dialogs** open behind every # count. **CaseWide** renders the facts spreadsheet as a bar-graph timeline strip (zoom year/month/day, respects filters).
- **Search:** automatic full-text index across fields, **linked files' text** (with background OCR of images), and annotation notes; operator set includes Boolean, NEAR/BEFORE, field scoping (`"Field" CONTAINS x`), wildcards, stemming, phonetic, numeric/date ranges; results pane splits hits by spreadsheet-field vs linked-file vs annotation; 20k-record display cap.

## 7. Reporting

- **WYSIWYG principle:** the current view (fields, order, filter, sort, tags) *is* the report; print to paper/PDF/Word/WordPerfect/HTML/Excel, or send to TimeMap/Sanction/NoteMap. PDF output can **embed the linked source documents** (paperclip icons in the PDF).
- **Four wizards:** **Privilege Log** (Word table from privilege-coded documents), **By Issue** report (per-issue sections of linked records), **By Object** report (facts by document/person/proceeding…), **Summary Judgment** report (Status × Material filters → motion-ready statements of undisputed material facts).
- **ReportBooks:** polished multi-section packages (cover, TOC, confidentiality statement, intro + multiple spreadsheet reports with saved layouts independent of live views). Eight ship built-in, including **Case Summary** (issue outline + cast + chronology + document index + open questions + research) and **What's New in the Last 14 Days**; definitions exportable (`.cmrbk`). These drive the collaboration cadence (weekly team/client updates).

## 8. The ecosystem

- **TimeMap** (timeline graphics): fact boxes on a time scale with fuzzy-date symbols (`~ < =< = => >`), custom date text ("Mid-September 2008") with anchored drop lines; imports filtered fact views from CaseMap (Shift+Ctrl+T); 30+ templates; exports to PowerPoint (slide-per-fact), PDF, and images.
- **TextMap** (transcripts): imports ASCII/LiveNote/portable formats and exhibit packages (`.xmef`, incl. synced video); annotations carry page/line + notes + issues; **Send to CaseMap auto-creates the fact source cite "transcript, page:line"** (bulk Auto-Send mode; a Linked Fact column tracks what was sent); word index; full/condensed/note-taking transcript reports and Annotation Digest ReportBooks; video clip creation exported to Sanction.
- **DocPreviewer** (Acrobat add-in): step-through review of linked PDFs; selected text → fact with auto page cite; premium tier adds **Bates stamping** and Outlook email-to-PDF. **DocManager** (add-on viewer): 80+ formats, annotate → fact/extract, batch print with Bates stamps; OCRs linked images (but "will not OCR a PDF that contains text").
- **CaseMap Server + Admin Console:** SQL-backed cases, AD or app auth, custom roles with per-permission matrices for CaseMap and TextMap, replica administration, a documented web-services API ("Developing with CaseMap Server").
- **Send to CaseMap:** ~35 integrations (Acrobat, Outlook, Word, Concordance, Relativity, Summation, iManage, Worldox, TrialDirector, Lexis research services…) all following one pattern: highlighted text → fact/extract record with auto-filled Source Quote + Source(s) + link back to the native source; research hits → Authorities/Extracts with citation metadata.

## 9. Collaboration and administration model

Multi-user via shared file (LAN) or SQL server; cell-level save with conflict errors; several utilities require exclusive open. Every record carries six stamps (Creation/Last-Update × Author/Scribe/Time). **Author vs. scribe** distinguishes who authorized from who typed. Per-field, per-user edit revocation; SQL cases add mandatory passwords and admin-controlled rights. A per-case **Use History** log records sessions (user, machine, login/logout, replica #). Offline work via one-shot replicas synchronized back with conflict review.

## 10. Market position and the 2026 category checklist

Sentiment splits cleanly: the *model* earns durable loyalty ("the ability to organize the facts of your case is unrivaled"); complaints target the *vehicle* — Windows lock-in (classic), a cloud rewrite seen as feature-regressed and buggy, steep quote-only pricing, fragile document links, and a learning curve (Appendix C §2).

2026 table stakes across the category: structured cited facts, issue/entity linking, in-app doc review with OCR + full-text search, transcript management, timelines, report generation, real-time collaboration, SOC 2-grade security, CSV/Excel portability, AI summarization. The competitive frontier: **AI fact extraction with human-approved, citation-pinned suggestions**, agentic cited Q&A over the case file, video-synced transcripts, and external-party collaboration. Standalone fact tools are being squeezed by eDiscovery platforms (Relativity aiR, Everlaw, DISCO) from upstream and drafting/AI tools (Clearbrief, CoCounsel) from downstream; Litera Litigate is already dead (EOL Dec 2025).

**Data portability warning for any CaseMap user:** classic desktop exports per-spreadsheet CSV/Excel/CPF (exports honor active filters — clear them first), and the case file itself is in the firm's possession; **CaseMap+ cloud has no documented self-serve full-database export** — extraction is via reports, document folders, and Sanction export only (Appendix C §6).

## 11. Why deployments succeed or fail

Failure modes (Appendix D §9): the Word/Excel chronology that collapses mid-discovery (still majority practice); document indexes masquerading as chronologies; memory-jogger fact entries; naming drift; entry burden without cadence; and CaseMap-specific friction (scattered UI, cloud regressions, cost). Successful teams start the chronology at intake, keep it the **single container** (it replaces deposition summaries), enforce a tiny pick-list vocabulary, split labor by seniority, run a visible freshness cadence, and make every view printable for its audience.

**Implication for the replacement (carried into the companion plan):** the atomic unit is the sourced, classified fact; short-name/entity discipline must be near-zero-cost; capture friction (highlight-in-source → fact-with-auto-cite) is the adoption battleground; freshness must be visible; reports are first-class. See [obsidian-replacement-plan.md](obsidian-replacement-plan.md).
