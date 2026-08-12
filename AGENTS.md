# Agent instructions — Litigation vault

This is an Obsidian vault built as a **litigation case-analysis system** (a CaseMap
replacement): notes are records, typed YAML frontmatter is the data model, wikilinks are
relations, and Bases `.base` files are the views. It operates in two contexts — as a
**provisioned per-matter vault** (most agent work: creating/editing case records) and as
the **template repository** (developing the module itself). Rules for both are below.

## Read before writing anything

1. **`Case/CONVENTIONS.md` — mandatory.** The registry of record types, filename rules,
   fixed vocabularies, the ISO 8601 date profile, and linking semantics. Every filter in
   the vault depends on records conforming to it. Do not invent property names or values.
2. **`Case/Field Guide.md`** — how investigators work here: fact discipline, capture
   workflows, plugin hand-offs, anti-patterns. Match its practices; don't fight them.
3. For design/architecture work on the module itself: `docs/casemap/README.md` →
   `obsidian-replacement-plan.md` (the governing design, with phase status).

## Hard rules when creating or editing case records

- **Conform to the schemas.** Copy the frontmatter shape from the matching file in
  `Templates/` (fact/person/organization/document/entity/issue/authority/extract/
  transcript/lead). Property names are lowercase snake_case — **never use dots in
  property names** (breaks Obsidian's link updating on rename).
- **Fixed vocabularies are closed.** `status`, `materiality`, `privilege`,
  `review_status`, `doc_type`, `entity_type`, `date_qualifier`, `eval_*`, etc. take only
  the values listed in CONVENTIONS. If a value seems missing, say so — don't coin one.
- **Dates are ISO 8601**: `YYYY-MM-DD` or `YYYY-MM-DDTHH:mm:ss` (24-hour, `T` separator,
  never a space in storage). Fuzzy knowledge goes in `date_qualifier` + `date_display`
  with `date` as the earliest-plausible sort anchor. Naive times mean the matter's
  `case_timezone` (declared on `Case/Case.md`); normalize offset-bearing instants to
  case time and preserve the original in `date_display`/`source_cite`.
- **Filenames are identity**: people `LastF` (`HawkinsP`), orgs acronym (`ABI`),
  documents beginning-Bates (`ABC-000123`), facts `F-#### slug`, extracts `X-####`,
  leads `L-####`. Never change an assigned ID or Bates stem; slug text may change.
- **Link, don't restate**: mention entities in body text as `[[ShortName]]`; typed
  relations go in `issues:` / `sources:` (quoted wikilinks). Link facts to the **most
  specific** issue only — ancestors roll up via the materialized `descendants` lists.
- **Facts carry cites.** A non-prospective fact needs `sources` links and/or a
  `source_cite` pinpoint (`ABC-000123 at 14; HawkinsP Depo 112:14`).
- **Gate your own conclusions.** Any record an agent creates from its own extraction or
  inference (rather than verbatim user instruction) gets `review: pending` and, for
  facts, `status: unsure` — humans promote. Never silently mark facts undisputed,
  material, or key.
- **Never expose internal work-product**: `## Notes (internal)` sections, `eval_*`
  columns, and `privilege_basis` stay out of any generated report, export, or summary
  destined outside the team.
- **Evidence enters through intake** (`tools/intake_production.py` — OCR + Bates naming
  + document note), not by copying files into the vault by hand.

## After batch work, verify

```bash
python3 tools/lint_vault.py            # conventions cop; exit 1 on errors — fix them
python3 tools/maintain_rollups.py      # after any issue-tree change
```

Other tooling: `tools/intake_production.py` (productions), `tools/convert_transcript.py`
(reporter ASCII → page-anchored transcript notes), `tools/convert_msg.py` (.msg → .eml).
All are stdlib Python; `--help` on each. `tools/lint_vault.py --create-stubs` converts
unresolved `[[Names]]` into review-pending entity stubs.

## Layout

```
Case/                  the matter: Facts/ People/ Organizations/ Documents/ Entities/
                       Issues/ Leads/ Research/ Transcripts/ Reports/ + Views/*.base
Case/CONVENTIONS.md    the registry (normative)
Case/Field Guide.md    investigator manual
Attachments/Evidence/  Bates-named source PDFs (intake-managed)
TaskNotes/             tasks; questions = #task+#question; leads = #task+#lead
Templates/             Templater record templates + scripts/ (auto-ID, fuzzy dates)
tools/                 intake/convert/lint/rollup scripts (repo meta, not vault payload)
docs/casemap/          research + design docs (repo meta)
```

## Working on the template itself

- Keep `docs/casemap/obsidian-replacement-plan.md` phase statuses honest when
  implementing; conventions changes land in `Case/CONVENTIONS.md` *and* the templates
  *and* `.obsidian/types.json` together.
- `.base` syntax must follow the idioms already proven in `TaskNotes/Views/*.base` and
  `Case/Views/*.base`; run `ruby tools/validate_module.rb` before committing — it parses
  every `.base`, every fenced `base`/`meta-bind-button` block, template frontmatter, the
  `.obsidian` JSON configs, and checks embed anchors against real view names.
- Plugin settings ship as `.obsidian/plugins/<id>/data.json`; new plugin IDs go in
  `.obsidian/community-plugins.json` (binaries come from the provisioning layer — never
  vendor secrets; `plugin-policy.json` is public).
- Respect the guardrails in CONVENTIONS §Plugin guardrails (file-order renames files —
  banned in record folders; paste-as-html is never for evidence).
