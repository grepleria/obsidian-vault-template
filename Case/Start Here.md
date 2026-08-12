# Start Here — the Litigation module

This vault replaces CaseMap-style case analysis with plain Markdown: **notes are records,
properties are fields, wikilinks are relations, and Bases views are the spreadsheets.**
Every deposition kit, SJ fact statement, and chronology is a *filtered view* over three
disciplines: one sourced fact per note, one canonical short name per player, and facts
linked to issues. This page walks you through a new matter once; then you live on
[[Case]] (click the **Case** folder).

## 0. Before you start

- [ ] Community plugins enabled — this module needs **Templater** and **Meta Bind**
      (base-build plugins; `Templates/` holds the templates, `Templates/scripts/` the
      Templater user scripts — both preconfigured in the shipped settings).
- [ ] **Bases** core plugin enabled (it is by default in this template).
- [ ] Skim [[CONVENTIONS]] — five minutes that make every filter in the vault work.
- [ ] Bookmark the [[Field Guide]] — the working manual you'll actually live in: best
      practices, scenario workflows, plugin hand-offs, and the cheat sheet.

## 1. Build the issue outline (from the pleadings)

Use **➕ New issue** on [[Issues]] for each claim/defense, then each **element** (start
from the jury instructions), plus persuasive themes. Set `parent` to nest and zero-padded
`outline` numbers (`01`, `01.02`) to order. Rule: facts link to the **most specific**
issue.

## 2. Seed the cast of characters

**➕ New person / organization / entity** — throw in everyone likely to be mentioned
(no add/don't-add deliberation; juniors can do this straight from documents). The
template suggests the short name (`Philip Hawkins` → `HawkinsP`); the `role` line states
the nexus ("first officer to arrive at the scene"), never a generic label.

## 3. Enter your first facts

**➕ New fact** (on [[Case]] or [[Facts]]) prompts for everything: fact text with
`[[ShortNames]]`, a date (fuzzy forms like `05/??/2008`, `<2008-06-15`, `1999`, or blank
for TBD all work), status, materiality, issues, and the source cite. Two tests before you
save: could a new team member act on this fact without asking you anything (*memory
replacement, not memory jogger*)? and *so what* — why does it matter?

Facts without sources yet are **prospective** — enter them anyway with
`potential_sources`; that list *is* your discovery plan.

## 4. Tour the views

- [[Facts]] → the **Chronology** (TBD facts float to top), plus *Key facts*, *Disputed*,
  *Prospective — discovery wish list*, *Undisputed + material (SJ pool)*, *No source
  (audit)*, *New in last 14 days* (the weekly what's-new).
- [[People]] → witness board. Open a person: their **mentions**, **facts sourced from
  them**, and **open questions for them** — that page *is* the deposition-prep kit.
- [[Documents]] → index, hot docs, review queue, privilege-log source, exhibits.
- [[Issues]] → outline; open an issue for its facts, SJ pool, wish list, and children.
- [[timeline.base|Timeline]] → year-grouped strip (interactive Chronos timeline arrives
  in Phase 3).
- Any view: edit cells inline, copy as Markdown table, or export CSV from the toolbar.

## 4b. Flag leads without losing the thread

Working a linear investigative thread and hit something important that isn't today's
problem? Two moves, both non-derailing (see [[CONVENTIONS]] §Leads):

- Type an inline task right where you are — `- [ ] Chase the 5/14 wire ref
  [[ABC-000123]] #lead` — and keep reading. Convert it to a TaskNote later.
- Or hit **⚑ Flag lead** ([[Case]] / [[Leads]]): title, issues, event date, clipboard
  quote — under 15 seconds.

Leads carry the same fields as facts (`date` = when it happened in the case story,
`issues`, `sources`/`source_cite` = where you spotted it) **plus** TaskNotes workflow
fields (`status`, `due`, `priority`). So they appear in task views *and* on the case
timeline, filtered by issue like everything else. The [[Leads]] page tracks open, stale,
and recently-flagged leads; when one proves out, promote it to a fact and mark it done.

## 4c. The interactive timeline

With the **Chronos Timeline** plugin (`chronos`) enabled: open
`Case/Views/timeline.base` → add view → **Chronos Timeline** → map `start` → `date`,
`end` → `date_end`, `content` → `file.name`, and `group` → `formula.kind` to swimlane
facts vs leads. Every date follows one ISO 8601 profile (`YYYY-MM-DD` or
`YYYY-MM-DDTHH:mm:ss` — [[CONVENTIONS]] §Dates), so facts, leads, documents, and
TaskNotes items all land on the same axis. The fallback table views work without the
plugin.

## 5. Questions and deadlines

Run **TaskNotes: Create new task**, tag it `#question`, add `criticality` and
`question_for` (see [[CONVENTIONS]]). Errata deadlines, discovery cutoffs, and motion
dates are ordinary TaskNotes with due dates — the existing TaskNotes agenda/calendar
views are your docket.

## 6. Make it your team's

- Evaluation columns: in `Case/Views/evaluation.base`, rename `eval_aa`/`eval_bb` to your
  evaluators' `eval_<initials>` columns; each attorney fills only their own.
- Case templates per matter type: copy this vault's `Case/` + `Templates/` as a starting
  point and pre-load the issue tree.
- If the folder-note buttons ever double-prompt after a plugin update, disable Templater's
  *Trigger on new file creation* or remove that folder's folder-template mapping — the
  buttons alone are sufficient.

## Worked micro-example (the Hawkins case)

<details><summary>A fact, its source, and what the views do with them</summary>

`Case/People/HawkinsP.md` — frontmatter: `type: person`, `full_name: Philip Hawkins`,
`role: "ABI VP of Sales; plaintiff's key witness on scienter"`, `side: opposition`.

`Case/Documents/ABC-000123.md` — `type: document`, `bates_begin: ABC-000123`,
`date: 2008-05-14`, `doc_type: memo`, `review_status: hot`; PDF at
`Attachments/Evidence/ABC-000123.pdf`.

`Case/Facts/F-0001 Hawkins resigns from Syntech.md`:

```yaml
---
type: fact
date: 1999-06-14
date_qualifier: on
status: undisputed
materiality: material
issues: ["[[FraudScienter]]"]
sources: ["[[ABC-000123]]", "[[HawkinsP Depo]]"]
source_cite: "ABC-000123 at 2; HawkinsP Depo 112:14"
---
[[HawkinsP]] resigned from [[Syntech]] on June 14, 1999 and started at [[ABI]] the next day.
```

Now: the Chronology shows it under 1999-06-14; `FraudScienter`'s page lists it in the SJ
pool; `HawkinsP`'s page shows it under *Mentions* and — because of the `sources` link —
the depo transcript note lists it as testimony drawn from page 112. No report was written;
the links did the work.

</details>

## Working with evidence (Phase 2, available now)

- **Bulk production intake:** `tools/intake_production.py` — OCR text layer, Bates-named
  PDFs in `Attachments/Evidence/`, one document note each (from the production index CSV
  when you have one). Idempotent; `--dry-run` first.
- **Highlight → fact in 3 gestures:** select text in any evidence PDF → click a highlight
  color (the default PDF++ copy action is *quote + Bates cite*, e.g. `ABC-000123 at 14`)
  → **➕ New fact** → "Use clipboard as the source quote".
- **Transcripts:** `tools/convert_transcript.py` turns reporter ASCII into a page-anchored
  transcript note; cite `HawkinsP Depo 112:14`, deep-link `[[HawkinsP Depo#Page 112]]`.
- **Email:** convert `.msg` → `.eml`/PDF first (`tools/convert_msg.py` interim); Bates-PDF
  what will be evidence-of-record and ingest it like any production.

## Maintenance (Phase 3, available now)

- `tools/maintain_rollups.py` — run after changing the issue tree; it materializes each
  issue's `descendants` list so issue pages roll up facts from sub-issues.
- `tools/lint_vault.py` — the conventions cop: vocabulary, ISO dates, sourceless facts,
  unresolved links (`--create-stubs` turns unknown `[[Names]]` into review-pending entity
  stubs), duplicate aliases, stale leads. `--write-report` drops the results in
  [[Reports]].

## What's next (built in later phases)

Phase 4: DOCX/PDF report generators · Phase 5: AI extraction with `review: pending`
gating. See `docs/casemap/obsidian-replacement-plan.md` in the template repo.
