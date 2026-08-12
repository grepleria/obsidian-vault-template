<%*
/* Flag an investigative lead without derailing the current thread.
   A lead = TaskNotes task (#task #lead) carrying the fact fields, so it shows in
   task views AND on the case timeline. See Case/CONVENTIONS.md §Leads. */
const folder = "Case/Leads";
const id = tp.user.nextId(tp, folder, "L-");

let title = (await tp.system.prompt("Lead — what needs chasing? (use [[ShortNames]])", "", false, true)) ?? "";
if (title.trim() === "") title = "New lead";

const issueFiles = app.vault.getMarkdownFiles()
  .filter(f => f.path.startsWith("Case/Issues/") && f.basename !== "Issues");
const issues = [];
while (issueFiles.length > 0) {
  const remaining = issueFiles.filter(f => !issues.includes(f.basename));
  if (remaining.length === 0) break;
  const labels = remaining.map(f => f.basename).concat(["— done linking issues —"]);
  const values = remaining.map(f => f.basename).concat([null]);
  const pick = await tp.system.suggester(labels, values, false, "Link an issue (Esc/done to finish)");
  if (!pick) break;
  issues.push(pick);
}

const rawDate = (await tp.system.prompt("Case-event date, if known — 2008-05-14 · 2008-05-14T14:30 · 05/??/2008 · blank = none yet")) ?? "";
const d = tp.user.parseFuzzyDate(rawDate);

const cite = (await tp.system.prompt("Where spotted — cite (e.g. ABC-000123 at 14) — blank if none")) ?? "";
const clipChoice = await tp.system.suggester(
  ["No quote", "Append clipboard as source quote (PDF++ copy)"],
  [false, true], false, "Source quote?");
let quote = "";
if (clipChoice) {
  quote = ((await tp.system.clipboard()) ?? "").trim();
}
const by = (await tp.system.prompt("Your initials (entered_by)", "")) ?? "";

const q = (v) => '"' + String(v).replaceAll('"', '\\"') + '"';
const fm = [
  "---",
  "tags: [task, lead]",
  "status: open",
  "priority: normal",
  "due: ",
  "scheduled: ",
  "date: " + d.date,
  "date_qualifier: " + d.qualifier,
  "date_display: " + q(d.display),
  "date_end: " + d.end,
  "issues: [" + issues.map(i => q("[[" + i + "]]")).join(", ") + "]",
  "sources: []",
  "source_cite: " + q(cite),
  `entered_by: ${by}`,
  "entered: " + tp.date.now("YYYY-MM-DD"),
  "---",
  "",
].join("\n");

tR += fm + title.trim() + "\n";
if (quote !== "") {
  tR += "\n> " + quote.split("\n").join("\n> ") + "\n";
}

const slug = title
  .replaceAll("[[", "").replaceAll("]]", "")
  .replace(/[#^|\\/:*?"<>]/g, "")
  .trim().split(/\s+/).slice(0, 7).join(" ");
await tp.file.move(folder + "/" + id + (slug ? " " + slug : ""));
-%>

## Resolution
<!-- When this proves out: create the fact (➕ New fact), link it here as [[F-…]],
     and mark this lead done. If it dead-ends, note why and mark done. -->
