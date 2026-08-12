# ISO 8601 standardization across the stack — feasibility (verified)

**Date:** 2026-08-12. Question: to what extent can the module standardize on ISO 8601
`YYYY-MM-DD HH:mm:ss` (24-hour) with timezone-offset suffixes, as one date scheme shared
by facts, TaskNotes items, inline-task-derived leads, and the Chronos timeline?

**Answer: fully achievable as a profile, with two deliberate adjustments** — the `T`
separator in storage (space at display time), and offsets permitted-but-normalized. Each
cell below was verified against primary documentation on 2026-08-12.

## Verified behavior by surface

| Surface | Date-only `YYYY-MM-DD` | Datetime | Seconds | Space separator | Offset (`±hh:mm`/`Z`) |
|---|---|---|---|---|---|
| Obsidian property types (Date / Date & time) | ✔ canonical | ✔ `YYYY-MM-DDTHH:mm:ss` (documented storage form) | ✔ | ✘ not the typed format | undocumented; picker round-trip not offset-aware |
| Bases (`date()`, sorts, formulas) | ✔ | ✔ | ✔ | parse not guaranteed | ✔ parsed & ordered correctly (moment) |
| TaskNotes (`due`, `dateCreated`…) | ✔ (`due: 2026-02-21`) | ✔ ISO with `T` | ✔ | ✘ | ✔ its own stamps use `Z` (`2026-02-20T11:15:00Z`) |
| Chronos Timeline (id `chronos`, v3.6.10) | ✔ (also `YYYY`, `YYYY-MM` partials) | ✔ `YYYY-MM-DDThh:mm:ss` exactly | ✔ | ✘ not documented | ✘ not documented — treat as unsupported |
| This module's parsers (`parseFuzzyDate.js` / intake) | ✔ | ✔ accepts `T` **or space**, emits `T`+seconds | ✔ | ✔ accepted as *input*, normalized | ✔ accepted, normalized (`-0400`→`-04:00`), preserved |

## The adopted profile (now normative in Case/CONVENTIONS.md §Dates)

1. **Storage:** `YYYY-MM-DD` (day precision) or `YYYY-MM-DDTHH:mm:ss` (time precision,
   24-hour, `T` separator — ISO 8601's own canonical separator, and the only form all
   four surfaces parse). The `date` property type is pinned `datetime` in `types.json`.
2. **Display:** the requested space-separated 24-hour rendering is produced at view time
   — the chronology/timeline/leads formulas render `YYYY-MM-DD HH:mm:ss` whenever a value
   carries time. Capture prompts accept space-separated input and normalize it; lint
   flags space-separated *storage* with the exact fix.
3. **Offsets:** permitted in storage and ordered correctly in every Bases view, but two
   surfaces don't honor them (property-picker round-trip; Chronos placement). Policy
   mirrors CaseMap's case-clock model: declare `case_timezone` once on `Case.md`; naive
   timestamps mean case time; when the true instant crosses zones, normalize `date` to
   case time and keep the offset-bearing original in `date_display`/`source_cite`. Lint
   emits an INFO on every offset-bearing value as the policy reminder.
4. **Semantic separation** (what makes one timeline possible): `date` = when it happened
   in the case story — same property name on facts *and* leads, which is exactly what the
   Chronos Bases view maps (`start` → `date`, `end` → `date_end`); `due`/`scheduled`
   (TaskNotes) = when the team acts; `file.ctime` = when captured. Inline
   `- [ ] … #lead` tasks gain the shared fields at TaskNotes conversion time.

## Residual limits (accepted)

- Chronos cannot *place* an event by its offset (it will read the local part); the
  normalize-to-case-time policy makes this moot in practice.
- Obsidian's datetime picker writes `T` without offset; hand-entered offsets survive in
  the file but a picker edit would rewrite to naive — lint's INFO trail is the guard.
- Sub-second precision is out of profile (no surface needs it; `date_seq` orders
  same-instant events, CaseMap-style).
