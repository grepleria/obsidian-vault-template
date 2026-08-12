# Field Guide — working a case in this vault

How an investigator actually operates here, day to day. [[Start Here]] sets a matter up
once; [[CONVENTIONS]] is the registry of names and values; this guide is the craft. It
assumes one thing worth saying plainly: **this vault is a discipline wearing a tool.**
Markdown notes, wikilinks, and Bases views will happily hold garbage. What makes the
system pay off at deposition, summary judgment, and trial is the practice described in
Part I — the same practice CaseMap encoded, distilled from the trial consultants who
built it.

---

## Part I — Best practices (the discipline)

### 1. Facts, not documents

A document index tells you what you *have*. A chronology tells you what *happened*. Read
each document, cull the discrete facts, one per record, each with a pinpoint cite. The
document itself gets a metadata note in [[Documents]] — but the analytical unit is the
fact. If you catch yourself writing "Memo re: pricing (see attached)" as a fact, stop:
that's an index entry. The fact is "[[HawkinsP]] told [[LangL]] on 2008-05-14 that the
Q2 numbers were 'unsupportable' ([[ABC-000123]] at 2)."

### 2. One fact per note, written to stand alone

Two tests before you leave a fact:

- **Memory replacement, not memory jogger.** Read it as if you were a new team member:
  does the text carry your *total* knowledge of the fact, or is the critical part still
  in your head? "Hawkins call — important!" fails. "In the 5/14 call, [[HawkinsP]] told
  [[CollinsL]] he had 'already flagged the numbers to Lang'" passes.
- **So what?** If the implication isn't visible, sharpen the text. If you can't answer
  "so what?" at all, question whether it belongs.

Facts are cheap — the capture prompt takes fifteen seconds. When in doubt, split one
compound fact into two; compound facts filter badly.

### 3. One name per player, everywhere

Naming drift is the classic way these systems die: facts referencing *Hyde, Hyde
Memorial, HMH,* and *Hyde Memorial Hospital* filter as four strangers. Here the short
name **is the filename** (`HawkinsP`, `ABI`, `ABC-000123`), so there is exactly one
correct spelling, and typing `[[` autocompletes it — full names and nicknames work too
because they're `aliases` on the entity note. Rules of thumb:

- Meet a new name mid-document? Type `[[TheNameAsBestYouKnow]]` and keep reading. The
  link resolves later — the weekly lint pass (`--create-stubs`) turns strays into
  review-pending entity stubs for triage. Never *not* link because the entity doesn't
  exist yet.
- Add everyone. The cast is not a witness list — organizations, key documents, the
  murder weapon, the case jargon. No add/don't-add deliberation; a junior can build it
  straight from the documents.
- `role` states the *nexus*, never a job title: not "police officer" but "first officer
  to arrive at the scene."

### 4. Disputed and prospective facts belong IN

A pristine list of undisputed facts is just a filter (the *SJ pool* view) — so capture
everything: facts the opposition disputes (`status: disputed-by-opposition`), facts you
*hope* to prove (`status: prospective`, with `potential_sources` naming where you'll get
them). The prospective set **is the discovery plan**: before any deposition, the
witness's page shows the facts you're hoping to source from them.

### 5. Date honestly

`date` is the sort anchor; `date_qualifier` + `date_display` carry the truth
("05/??/2008", "before 6/15/1997"). Never guess a precise date to make a record sort —
fuzzy is a feature, and the unknowns double as a research to-do list. Times use
`YYYY-MM-DDTHH:mm:ss` (type it with a space if you like; capture normalizes). One clock
per case: `case_timezone` on [[Case]]. Full profile: [[CONVENTIONS]] §Dates.

### 6. Split the labor by seniority

Capture is not partner work; evaluation is not intake work. Juniors cull facts from
documents and transcripts and keep the cast fed. Seniors link issues, set dispute
status, and fill **their own** `eval_<initials>` column (never someone else's — the
*Divergent evaluations* view exists to surface honest disagreement, which is analysis
fuel, not error). Associates own a chronology as training; a monthly partner critique of
their new facts (the *New in last 14 days* view, filtered by `entered_by`) is the
teaching loop.

### 7. Keep it alive or watch it die

A stale chronology stops being trusted, and an untrusted chronology stops being fed.
The cadence that prevents the spiral:

- **Weekly**: skim *New in last 14 days*; run the lint (`tools/lint_vault.py`) and clear
  its errors; work or close anything in *Stale leads*.
- **After any issue-tree change**: `tools/maintain_rollups.py`.
- **Per term/quarter**: an issue-driven session — open each important issue's page, read
  its mini-chronology, brainstorm the facts you *wish* you had, and enter them as
  prospective. Thin issues are your gaps; this meeting is where case strategy actually
  happens.

### 8. Internal work-product never leaves

`## Notes (internal)` sections, all `eval_*` columns, and `privilege_basis` are for the
team only. External audiences get **exported reports built from explicit column lists**
(Phase 4), never vault access, never a screen-share of a view with evaluation columns
showing. At a settlement conference you show the chronology — with the evaluation
columns hidden. That habit starts now.

---

## Part II — How-to (the workflows)

### Opening moves on a new matter

1. Set `case_timezone` on [[Case]].
2. Build the issue outline in [[Issues]] from the pleadings — one issue per claim, then
   per **element** (jury instructions are the element list), plus persuasive themes.
   Zero-padded `outline` numbers; `parent` links; run `tools/maintain_rollups.py` when
   the tree settles.
3. Seed the cast from the pleadings and first client meeting — throw in everything.
4. Enter your first facts *from that meeting*, prospective ones included. Bring the
   draft chronology to the second client meeting and fill holes.

### A document-review session

1. Productions arrive → `tools/intake_production.py` (OCR, Bates filenames, document
   notes). Never hand-copy files into the vault.
2. Open [[Documents]] → *Review queue* view. Work it top down; the Bases cells are
   editable, so `review_status` changes happen right in the table.
3. Open a PDF. Reading position stays put while you work because capture is
   clipboard-shaped: **select text → click a highlight color** (PDF++ copies
   `"quote" — ABC-000123 at 14` automatically) → **➕ New fact → "Use clipboard as
   source quote."** Three gestures, back to the page.
4. Names you don't recognize: link them anyway (`[[JDoeCFO]]`) and move on.
5. Hot document? Set `review_status: hot` and — if the document itself is a *topic* of
   facts — give it real fact entries, not just the flag.
6. End of session: your highlights are backlinks, so each evidence page now *shows* the
   facts drawn from it. That's your review audit trail.

### The mid-thread finding (leads)

You're deep in a thread; something important surfaces that isn't today's problem.
Don't chase it, don't lose it:

- Fastest: type an inline task right where you are —
  `- [ ] Chase the second wire ref [[ABC-000144]] #lead` — and keep reading.
- Structured (15 seconds): **⚑ Flag lead** on [[Case]]/[[Leads]] — title, issues, event
  date if known, clipboard quote.

Later, in triage (not mid-thread): convert inline leads to TaskNotes (right-click →
convert), add `issues`/`date`, set `due` if it needs a deadline. Leads carry the fact
fields, so they filter by issue and appear on the timeline next to facts — the
investigation's working edge rendered on the same axis as its results. When a lead
proves out: **➕ New fact** (reuse the quote), link the fact in the lead's Resolution
section, mark it done. Dead end? Write why in Resolution, mark it done — a documented
dead end is knowledge too.

### Deposition prep (the page *is* the kit)

Open the witness's page in [[People]]:

1. *Facts mentioning* — everything they touch.
2. *Facts sourced from* — what you already have from them.
3. Chronology → *Prospective* view filtered to this witness in `potential_sources` —
   what you **hope** to get: this is your examination outline's spine.
4. Chronology → *Disputed* view — admissions to attempt.
5. *Open questions for* — every `#question` with them in `question_for`.
6. Exhibits: [[Documents]] → *Exhibits* view, plus the documents linked from their
   facts.

Print/export what you need; the page stays live as the depo approaches.

### After the deposition

1. ASCII transcript → `tools/convert_transcript.py --deponent HawkinsP` (page-anchored
   note); PDF-only → transcript template + PDF++ page cites.
2. Read and annotate: highlight → the same three-gesture capture, typing the line span
   into the cite (`HawkinsP Depo 112:14–113:2`). The transcript page now lists every
   fact drawn from it — **that list is the deposition summary; nobody writes one.**
3. Errata deadline → a TaskNote with a due date (it shows in the agenda/docket views).
   If errata later contradict cited testimony, the transcript note's fact list tells
   you exactly which facts to revisit.

### Working an issue

Open the issue's page: linked facts (including sub-issues via roll-up), the *SJ pool*
(undisputed + material — your separate-statement source), *Disputed*, and the
*Prospective wish list*. The `# Sub-issues` section walks the tree. Motion practice
starts here, not in a blank Word file.

### The timeline

[[timeline.base|Timeline]] shows facts and dated leads on one axis — table fallback
always, interactive Chronos view once mapped (`start → date`, `end → date_end`,
`group → formula.kind`; see [[Start Here]] §4c). Because every date follows one ISO
profile, anything with a `date` lands correctly: no separate "timeline data entry" step
exists, and that's the point — the timeline is a *view*, not a deliverable you maintain.

### Finding things

In escalating order: **Bases filters** (structured questions — "disputed material facts
on scienter with weak sources" is a view, not a search); **backlinks** (open any entity —
its whole story is the backlink pane plus embedded views); **core search / Omnisearch**
(free text across notes and OCR'd evidence — intake guarantees the text layer);
**transcript page anchors** (`[[HawkinsP Depo#Page 112]]`); and the **vault agent** for
compound questions in plain language.

---

## Part III — How the plugins hand off (the machine)

One capture, five systems fed — the integration in a single trace:

> PDF++ copies *quote + Bates-page cite* → **Templater** prompts and writes typed
> frontmatter with an auto-ID → the `[[links]]` you typed register in **backlinks/graph**
> → **Bases** views (chronology, SJ pool, per-entity embeds) pick the record up by its
> properties → **Chronos** places it by `date` → **Meta Bind** renders the classify strip
> for later triage → **TaskNotes** sees anything tagged `task` → the **lint** keeps all
> of it honest.

| Plugin | Its job here | Meets the others at |
|---|---|---|
| **Templater** | Every record's birth: prompts, fuzzy-date parsing, auto-IDs, short-name suggestions | Invoked by Meta Bind buttons; folder templates fire on folder-notes navigation targets |
| **Meta Bind** | Buttons (capture deck) + classify strips bound to frontmatter | `templaterCreateNote` launches Templater; strips edit what Bases filters on |
| **Bases** (core) | Every table you look at; editable cells; `this`-scoped embeds | Reads Templater-written properties; embedded in folder notes; feeds Chronos its rows |
| **PDF++** | Evidence reading + the cite-shaped clipboard; highlights-as-backlinks | Clipboard → fact/lead capture; `{{pageLabel}}` = Bates page labels |
| **TaskNotes** | Leads and questions as first-class tasks; docket (agenda/calendar) | Shares `date`/`issues`/`sources` with facts; its views ship as `.base` files too |
| **Chronos** | The interactive timeline | A Bases *view type* — same filters, mapped to `date`/`date_end` |
| **folder-notes** | Folders behave like spreadsheet tabs | Click [[Facts]]/[[People]]/… → dashboard with button + embedded view |
| **Dataview** | Inline counts; report materialization (Phase 4) | Reads the same frontmatter; output feeds pandoc |
| **fast-text-color** | Issue-coded highlighting in digests and outlines (internal only) | Semantic color IDs named after your issues |
| **Excalidraw** | Demonstratives: relationship maps, scene diagrams, polished timelines | Elements link back to entity notes |
| **floating-toc** | Navigating long artifacts | Transcript `## Page N` headings; long reports |
| **msg-handler / chat-view** | Interim email viewing; message-thread evidence as readable chat | Upstream conversion → intake pipeline |
| **post-webhook / vault-operator** | Automation and the agent door | Weekly what's-new, lint runs, extraction (Phase 5) |
| **tools/** scripts | Intake, transcript conversion, roll-ups, lint | All write/verify the same conventions |

### Anti-patterns (each has broken a case system somewhere)

- **Don't** free-type pick-list values into frontmatter — use the classify strips or
  Bases cells; lint will catch you, but don't make it.
- **Don't** paste evidence into notes (paste-as-html or otherwise) — evidence is a PDF
  with a Bates name that went through intake, full stop.
- **Don't** use file-order in record or evidence folders (it *renames files with number
  prefixes*); Reports and binders only.
- **Don't** rename assigned IDs (`F-####`, Bates) — rename slugs freely; links survive.
- **Don't** write facts into daily notes or scratch files "to move later" — the capture
  prompt is faster than the migration you won't do. Inline `#lead` tasks are the one
  sanctioned scratch form, *because* they convert.
- **Don't** dot property names, ever ([[CONVENTIONS]] §Records).

---

## Cheat sheet

| I want to… | Do |
|---|---|
| Record a fact | **➕ New fact** (Case/Facts) — 15 seconds |
| Capture from a PDF | Select → highlight color → ➕ New fact → clipboard quote |
| Not lose a mid-thread finding | `- [ ] … #lead` inline, or **⚑ Flag lead** |
| Add a person/org I just met | `[[Name]]` in the text now; stub pass sorts it Friday |
| Prep a deposition | Open the witness's page; work its sections top to bottom |
| Build the SJ record | Issue page → *Undisputed + material (SJ)* view |
| See the case story | [[timeline.base|Timeline]] (facts + dated leads) |
| Know what changed | Chronology → *New in last 14 days* |
| Weekly hygiene | `lint_vault.py` → fix errors → `maintain_rollups.py` if the tree moved |
| Check team disagreement | [[evaluation.base|Evaluation]] → *Divergent evaluations* |
