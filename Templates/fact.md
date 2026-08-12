<%*
/* New Fact capture — see Case/CONVENTIONS.md for the vocabulary this enforces.
   Invoked from the button on Case/Facts (templaterCreateNote) or as a Templater
   command. Prompts, then generates frontmatter + body and renames to F-#### slug. */
const folder = "Case/Facts";
const id = tp.user.nextId(tp, folder, "F-");

let text = (await tp.system.prompt("Fact text — one discrete fact, use [[ShortNames]]", "", false, true)) ?? "";
if (text.trim() === "") text = "New fact";

const rawDate = (await tp.system.prompt("Date — 2008-05-14 · 2008-05-14T14:30 · 05/??/2008 · <2008-06-15 · 1999 · A to B · blank=TBD · na")) ?? "";
const d = tp.user.parseFuzzyDate(rawDate);

const statusOptions = ["undisputed", "disputed-by-us", "disputed-by-opposition", "prospective", "unsure"];
const status = (await tp.system.suggester(statusOptions, statusOptions, false, "Status")) ?? "unsure";

const matOptions = ["material", "background", "unsure"];
const materiality = (await tp.system.suggester(matOptions, matOptions, false, "Materiality")) ?? "unsure";

const issueFiles = app.vault.getMarkdownFiles()
  .filter(f => f.path.startsWith("Case/Issues/") && f.basename !== "Issues");
const issues = [];
while (issueFiles.length > 0) {
  const remaining = issueFiles.filter(f => !issues.includes(f.basename));
  if (remaining.length === 0) break;
  const labels = remaining.map(f => f.basename).concat(["— done linking issues —"]);
  const values = remaining.map(f => f.basename).concat([null]);
  const pick = await tp.system.suggester(labels, values, false, "Link an issue (pick 'done' or press Esc to finish)");
  if (!pick) break;
  issues.push(pick);
}

const cite = (await tp.system.prompt("Source cite — e.g. ABC-000123 at 14; Hawkins Depo 112:14 (blank if prospective)")) ?? "";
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
  "type: fact",
  "date: " + d.date,
  "date_qualifier: " + d.qualifier,
  "date_display: " + q(d.display),
  "date_end: " + d.end,
  "date_seq: ",
  "status: " + status,
  "materiality: " + materiality,
  "key: false",
  "issues: [" + issues.map(i => q("[[" + i + "]]")).join(", ") + "]",
  "sources: []",
  "source_cite: " + q(cite),
  'potential_sources: ""',
  "entered_by: " + by,
  "entered: " + tp.date.now("YYYY-MM-DD"),
  "---",
  "",
].join("\n");

tR += fm + text.trim() + "\n";
if (quote !== "") {
  tR += "\n> " + quote.split("\n").join("\n> ") + "\n";
}

const slug = text
  .replaceAll("[[", "").replaceAll("]]", "")
  .replace(/[#^|\\/:*?"<>]/g, "")
  .trim().split(/\s+/).slice(0, 7).join(" ");
await tp.file.move(folder + "/" + id + (slug ? " " + slug : ""));
-%>

> [!info]- Classify
> **Status:** `INPUT[inlineSelect(option(undisputed), option(disputed-by-us), option(disputed-by-opposition), option(prospective), option(unsure)):status]` · **Materiality:** `INPUT[inlineSelect(option(material), option(background), option(unsure)):materiality]` · **Key:** `INPUT[toggle:key]`

## Notes (internal)
<!-- Attorney/privilege notes. Report generators must never export this section. -->
