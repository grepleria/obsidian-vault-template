/**
 * CaseMap-style fuzzy date input -> typed storage (see Case/CONVENTIONS.md §Dates).
 *
 * Accepts: "" (TBD) · "na" (undated knowledge) · "2008-05-14" ·
 *          "2008-05-14T14:30[:00][±hh:mm|Z]" (space separator also accepted; stored with T) ·
 *          "5/14/2008" · "05/??/2008" · "5/2008" · "2008" · prefixes < <= > >= ~ ·
 *          ranges "A - B" / "A to B".
 * Returns: { date, end, qualifier, display } — date/end as YYYY-MM-DD or "",
 *          qualifier in {on, circa, before, after, on-or-before, on-or-after, range, na},
 *          display as the human-facing text ("" when the plain date suffices).
 * Unparseable input is preserved: date stays "", display keeps the raw text.
 */
function pad2(n) {
  return String(n).padStart(2, "0");
}

function parseSingle(raw) {
  let s = raw.trim();
  let qualifier = "on";
  const prefixes = [
    ["<=", "on-or-before"],
    [">=", "on-or-after"],
    ["<", "before"],
    [">", "after"],
    ["~", "circa"],
  ];
  for (const [p, q] of prefixes) {
    if (s.startsWith(p)) {
      qualifier = q;
      s = s.slice(p.length).trim();
      break;
    }
  }

  // ISO datetime — T or space separator in, always normalized to T + seconds out.
  // Offset suffixes (±hh:mm / Z) are preserved; see CONVENTIONS §Dates for the policy.
  let m = s.match(/^(\d{4})-(\d{1,2})-(\d{1,2})[T ](\d{1,2}):(\d{2})(?::(\d{2}))?(Z|[+-]\d{2}:?\d{2})?$/);
  if (m) {
    let offset = m[7] || "";
    if (/^[+-]\d{4}$/.test(offset)) offset = offset.slice(0, 3) + ":" + offset.slice(3);
    const iso = `${m[1]}-${pad2(m[2])}-${pad2(m[3])}T${pad2(m[4])}:${m[5]}:${m[6] || "00"}${offset}`;
    return { date: iso, qualifier, display: qualifier === "on" ? "" : raw.trim() };
  }
  m = s.match(/^(\d{4})-(\d{1,2})-(\d{1,2})$/); // ISO date
  if (m) {
    return { date: `${m[1]}-${pad2(m[2])}-${pad2(m[3])}`, qualifier, display: qualifier === "on" ? "" : raw.trim() };
  }
  m = s.match(/^(\d{1,2})\/(\d{1,2})\/(\d{4})$/); // M/D/YYYY
  if (m) {
    return { date: `${m[3]}-${pad2(m[1])}-${pad2(m[2])}`, qualifier, display: qualifier === "on" ? "" : raw.trim() };
  }
  m = s.match(/^(\d{1,2})\/\?\?\/(\d{4})$/); // M/??/YYYY — day unknown
  if (m) {
    return {
      date: `${m[2]}-${pad2(m[1])}-01`,
      qualifier: qualifier === "on" ? "circa" : qualifier,
      display: `${pad2(m[1])}/??/${m[2]}`,
    };
  }
  m = s.match(/^(\d{1,2})\/(\d{4})$/); // M/YYYY — month only
  if (m) {
    return {
      date: `${m[2]}-${pad2(m[1])}-01`,
      qualifier: qualifier === "on" ? "circa" : qualifier,
      display: `${pad2(m[1])}/??/${m[2]}`,
    };
  }
  m = s.match(/^\?\?\/\?\?\/(\d{4})$/); // ??/??/YYYY — year only
  if (m) {
    return { date: `${m[1]}-01-01`, qualifier: qualifier === "on" ? "circa" : qualifier, display: `??/??/${m[1]}` };
  }
  m = s.match(/^(\d{4})$/); // bare year
  if (m) {
    return { date: `${m[1]}-01-01`, qualifier: qualifier === "on" ? "circa" : qualifier, display: `??/??/${m[1]}` };
  }
  return null;
}

module.exports = (input) => {
  const blank = { date: "", end: "", qualifier: "on", display: "" };
  if (input == null) return blank;
  const raw = String(input).trim();
  if (raw === "" || raw.toLowerCase() === "tbd") return blank;
  if (raw.toLowerCase() === "na" || raw.toLowerCase() === "n/a") {
    return { date: "", end: "", qualifier: "na", display: "" };
  }

  const rangeParts = raw.split(/\s+(?:-|to|–)\s+/);
  if (rangeParts.length === 2) {
    const a = parseSingle(rangeParts[0]);
    const b = parseSingle(rangeParts[1]);
    if (a && b && a.date && b.date) {
      return { date: a.date, end: b.date, qualifier: "range", display: raw };
    }
  }

  const one = parseSingle(raw);
  if (one && one.date) return { date: one.date, end: "", qualifier: one.qualifier, display: one.display };
  return { date: "", end: "", qualifier: "on", display: raw }; // unparseable: keep the text, flag no sort date
};
