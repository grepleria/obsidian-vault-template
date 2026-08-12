# Case conventions — the registry

The whole system is filtered views over typed notes. Filters only work if everyone (and
every agent) writes the same property names and values. This file is the registry; the
templates and buttons enforce it. Do not invent variants.

## Records and naming

| Record | Folder | Filename rule | Example |
|---|---|---|---|
| Fact | `Case/Facts/` | `F-#### short slug` (auto) | `F-0231 Hawkins resigns from Syntech` |
| Person | `Case/People/` | Short name: Last + FirstInitial | `HawkinsP` |
| Organization | `Case/Organizations/` | Acronym (≥3 words) or concatenated | `ABI` |
| Document | `Case/Documents/` | **Beginning Bates / doc ID** | `ABC-000123` |
| Other entity | `Case/Entities/` | CamelCase short name | `EngagementLetter` |
| Issue | `Case/Issues/` | One-word short name | `FraudScienter` |
| Authority | `Case/Research/` | Authority name | `Smith v Jones` |
| Extract | `Case/Research/` | `X-#### <authority>` (auto) | `X-0003 Smith v Jones` |
| Transcript | `Case/Transcripts/` | `<Deponent> Depo` | `HawkinsP Depo` |
| Question | `TaskNotes/` (TaskNotes) | TaskNotes default | — |

- **One canonical short name per player.** The filename *is* the short name; the full name
  goes in `aliases` + `full_name`. Mention players in fact text with `[[ShortName]]`.
- Filenames: letters, digits, space, dash only. **No dots in property names, ever**
  (breaks link updating on rename).
- Evidence files (PDFs) live in `Attachments/Evidence/`, named by Bates
  (`ABC-000123.pdf`) or `<Deponent> Depo.pdf`, matching their metadata note's basename.
- **Evidence enters through intake, not paste:** `tools/intake_production.py` gives every
  PDF an OCR text layer (searchability depends on it), the Bates filename, and its
  document note in one pass. Email evidence is converted (.msg → .eml/PDF) before ingest.
- Renames are safe (links update, including in properties) — but prefer editing the slug
  only; never change an assigned `F-####`/`X-####` or Bates ID.

## Fixed vocabularies (pick lists)

| Property | Values |
|---|---|
| `status` (facts) | `undisputed` · `disputed-by-us` · `disputed-by-opposition` · `prospective` · `unsure` |
| `materiality` | `material` · `background` · `unsure` |
| `side` | `us` · `opposition` · `neutral` · `court` |
| `depo_status` | `none` · `scheduled` · `taken` · `errata-pending` |
| `privilege` | `none` · `attorney-client` · `work-product` · `both` |
| `review_status` | `unreviewed` · `in-review` · `reviewed` · `hot` |
| `doc_type` | `email` · `memo` · `letter` · `contract` · `report` · `filing` · `photo` · `spreadsheet` · `other` |
| `entity_type` | `event` · `place` · `physical-evidence` · `pleading` · `proceeding` · `other-discovery` · `demonstrative` · `other` |
| `authority_type` | `case-law` · `statute` · `regulation` · `rule` · `secondary` |
| `eval_*` | `heavily-for-us` · `for-us` · `neutral` · `against-us` · `heavily-against-us` |
| `criticality` (questions) | `a` · `b` · `c` |
| `date_qualifier` | `on` · `circa` · `before` · `after` · `on-or-before` · `on-or-after` · `range` · `na` |
| `review` (agent-proposed records) | `pending` · *(absent once accepted)* |

## Dates — ISO 8601, one profile everywhere

Every date-valued property in this vault stores **ISO 8601** in exactly two canonical
shapes, chosen by precision:

| Precision | Storage (canonical) | Examples |
|---|---|---|
| Day | `YYYY-MM-DD` | `2008-05-14` |
| Time | `YYYY-MM-DDTHH:mm:ss` (24-hour, `T` separator, seconds included) | `2008-05-14T14:30:00` |

Rules:
- **`T`, not a space, in storage.** Obsidian's Date & time property type, Bases `date()`,
  TaskNotes, and the Chronos timeline all parse the `T` form; a space-separated value
  breaks typed properties and timeline placement. The space-separated 24-hour rendering
  (`2008-05-14 14:30:00`) is a **display** concern — the chronology/timeline views render
  it via formulas, and capture prompts accept space-separated input and normalize it.
- **Timezone offsets (`±hh:mm` / `Z`) are permitted but exceptional.** Bases sorts them
  correctly and TaskNotes' own stamps use `Z`, but the property editor and the Chronos
  timeline are not offset-aware. Policy (CaseMap's model): declare the matter's clock
  once as `case_timezone` on [[Case]]; naive timestamps mean *that* zone. When the true
  instant crosses zones (server logs, flights), normalize `date` to case time and keep
  the offset-bearing original in `date_display` or `source_cite`.
- **Fuzzy dates are still a feature.** `date` is the **sort anchor** (earliest plausible
  moment: May 1 for "May 2008"), `date_qualifier` carries the uncertainty, `date_display`
  the honest human text (`05/??/2008`, `Mid-September 2008`). Ranges add `date_end`;
  same-moment ordering uses `date_seq`. No date = TBD (sorts to the top);
  `date_qualifier: na` = dateless knowledge. Capture prompts parse all of it
  (`05/??/2008`, `<2008-06-15`, `1999`, `2008-05-14 14:30`, `A to B`, `na`).
- **Semantic separation on task-like records:** `date` = when it happened in the case
  story (timeline position); `due`/`scheduled` (TaskNotes) = when the team must act;
  `file.ctime` = when it was captured. Never conflate them.

## Leads (investigative findings to return to)

Mid-thread, you hit something important — capture it without derailing the thread:

- **Zero-friction:** type an inline checkbox where you are —
  `- [ ] Chase the 5/14 wire ref [[ABC-000123]] #lead` — and keep working. Later, use
  TaskNotes' *convert inline task* on it (the converted note keeps the `#lead` tag; add
  fields then).
- **Structured:** the **⚑ Flag lead** button (on [[Case]] or [[Leads]]) prompts for
  title, issues, the case-event date if known, and a clipboard source quote — under 15
  seconds, then back to the thread.

A lead is a TaskNotes task (`#task` + `#lead`) that carries the fact fields: `date`
(event time in the case story — puts it on the timeline), `issues`, `sources` +
`source_cite` (where you spotted it), `entered_by`. Work it like a task (status, due,
priority); when it proves out, **promote it**: create the fact (➕ New fact, reuse the
quote/cite), link the fact in the lead's Resolution section, mark the lead done. Leads
are the investigation's working edge; facts are the record.

## Links carry the analysis

- Fact **body**: `[[ShortName]]` mentions (who/what the fact is about).
- Fact `issues`: links to the **most specific** issue (roll-ups to ancestors arrive in
  Phase 3 via the materialized `descendants` list — don't link every ancestor by hand).
- Fact `sources`: links to the document/transcript records that prove it; `source_cite`
  holds the pinpoint text (`ABC-000123 at 14; HawkinsP Depo 112:14`). A fact with neither
  and a non-prospective status shows up in the *No source (audit)* view.
- `potential_sources`: where you hope to prove a `prospective` fact — the discovery plan.

## Evaluation

One column per evaluator, named `eval_<initials>` (e.g. `eval_wde`) — you edit yours,
everyone can see all. Set your team's columns once: in `Case/Views/evaluation.base`,
replace the `eval_aa` / `eval_bb` placeholders with real column names.

## Questions

A question = a TaskNotes task that also carries the `#question` tag, plus `criticality`
(`a`/`b`/`c`) and `question_for` (list of `[[ShortName]]` links). Status maps: Unaddressed
→ `open`, In Progress → `in-progress`, Answered → `done`; write the answer in the task
note's body. All TaskNotes views (agenda, kanban, calendar) apply.

## Internal content never leaves the vault

- The `## Notes (internal)` section of any record and all `eval_*`, `privilege_basis`
  fields are **internal work product**: report generators must never select them, and
  audience-facing exports are built from explicit column lists (Phase 4).
- External audiences get **exported reports**, never vault access.

## Plugin guardrails

- **file-order** (renames files with numeric prefixes): allowed in `Case/Reports/` and
  trial-notebook folders only; **banned** in all record folders and
  `Attachments/Evidence/`.
- **paste-as-html**: reference material only, never evidence-of-record.
- Property *types* are pinned in `.obsidian/types.json`; new properties get registered
  there and here before use.
