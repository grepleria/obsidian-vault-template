# CaseMap research & Obsidian replacement plan

Deep-research deliverables (2026-08-11) on LexisNexis CaseMap and a plan to replace its
functionality with this Obsidian vault platform.

## Deliverables

1. **[casemap-feature-analysis.md](casemap-feature-analysis.md)** — in-depth analysis of
   CaseMap: product lineage and current status, the litigation-analysis methodology it
   encodes, the full data model (Facts / Objects / Issues / Questions / Research and their
   fields), the short-name linking system, analysis machinery (evaluation, filtering,
   search, dashboards), reporting, the companion ecosystem (TimeMap, TextMap,
   DocPreviewer, CaseMap Server), the 2026 market/category checklist, and why deployments
   succeed or fail.
2. **[obsidian-replacement-plan.md](obsidian-replacement-plan.md)** — the design: a
   "Litigation" vault module built on the template's existing pattern (notes as records,
   typed frontmatter as fields, wikilinks as relations, Bases as spreadsheets, TaskNotes as
   the Questions workflow). Includes the CaseMap→Obsidian concept map, vault architecture,
   frontmatter schemas, `.base` view designs, capture workflows (PDF++ highlight→fact),
   reporting pipeline, honest gap analysis, plugin changes, and a six-phase roadmap.
3. **[plugin-ux-integration.md](plugin-ux-integration.md)** (2026-08-12) — how each of the
   eighteen base-build plugins improves the module's UX: Meta Bind as the record "detail
   dialog" + button decks, Templater as the capture/convention engine (QuickAdd demoted to
   optional), plus roles and guardrails for the rest (fast-text-color issue-coded
   highlighting, chat-view message evidence, file-order's rename hazard, etc.).

## Research appendices (raw reports with full source citations)

- **[Appendix A — CaseMap core](research/appendix-a-casemap-core.md)**: complete technical
  inventory of desktop CaseMap (based on the official 709-page CaseMap 14 User Guide) —
  every spreadsheet, field, and analysis feature.
- **[Appendix B — CaseMap ecosystem](research/appendix-b-casemap-ecosystem.md)**: TimeMap,
  TextMap, DocPreviewer/DocManager, CaseMap Server/Admin Console, ReportBooks,
  Send-to-CaseMap integrations, interchange formats, product fates.
- **[Appendix C — Market landscape](research/appendix-c-market-landscape.md)**: CaseMap+ AI
  (current product), user sentiment, competitor deep-scan (Casefleet, Everchron, Opus 2,
  Clearbrief, Everlaw…), the 2026 category feature checklist, AI trends, data portability.
- **[Appendix D — Litigation workflows](research/appendix-d-litigation-workflows.md)**: the
  CaseSoft-era methodology (Krehel white papers) and end-to-end practice workflows — case
  setup, chronology discipline, document/deposition/motion/trial workflows, collaboration
  cadence, failure modes.
- **[Appendix E — Obsidian capabilities](research/appendix-e-obsidian-capabilities.md)**:
  verified mid-2026 state of Bases, Dataview/Datacore, PDF++, timelines (Chronos),
  OCR/search, export/reporting, LiveSync/collaboration, automation/AI tooling, prior art,
  and scale limits.

## Implementation status

**Phase 3 implemented (2026-08-12)**: leads subsystem (mid-investigation findings as
inline tasks/TaskNotes sharing the fact schema, so they organize by issue and ride the
case timeline), Chronos timeline integration, issue roll-up materializer + lint agent
(`tools/`), and the vault-wide **ISO 8601 date profile** — feasibility analysis in
[iso8601-datetime-feasibility.md](iso8601-datetime-feasibility.md).

**Phase 2 implemented (2026-08-12)**: `tools/` evidence pipeline (production intake with
OCR + Bates naming + note generation; ASCII transcript converter with page anchors;
interim .msg→.eml wrapper) plus PDF++ seeded with the quote-and-Bates-cite copy defaults;
scripts exercised against a synthetic production and transcript.

**Phase 1 implemented (2026-08-12)** in the vault itself on this branch: the `Case/`
module (folder notes with capture buttons + embedded views, `CONVENTIONS.md`,
`Start Here.md`, `Case.md` dashboard), nine Templater templates + two user scripts
(`nextId`, `parseFuzzyDate`), eight `.base` views, `.obsidian/types.json`, seeded
Templater settings, and Meta Bind/community-plugin config updates. Validated
structurally (YAML/JSON/JS + embed anchors); pending a live-Obsidian smoke test with the
Hawkins mini-case (the Phase 1 exit test).

Note: `docs/` is repo meta-content (like the top-level README), not part of the vault
payload; relocate if the provisioning copy rules change.
