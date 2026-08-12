<%*
const authorities = app.vault.getMarkdownFiles()
  .filter(f => f.path.startsWith("Case/Research/") &&
               app.metadataCache.getFileCache(f)?.frontmatter?.type === "authority");
let authority = null;
if (authorities.length > 0) {
  authority = await tp.system.suggester(authorities.map(f => f.basename), authorities.map(f => f.basename), false, "Parent authority");
}
if (!authority) authority = (await tp.system.prompt("Parent authority name (none found — create it after)", "")) ?? "";
const id = tp.user.nextId(tp, "Case/Research", "X-");
const orderStr = ((await tp.system.prompt("Order within authority (number)", "1")) ?? "1").trim();
const clipChoice = await tp.system.suggester(
  ["Type/paste passage later", "Use clipboard as the passage"],
  [false, true], false, "Passage");
const passage = clipChoice ? (((await tp.system.clipboard()) ?? "").trim()) : "";
const dest = "Case/Research/" + id + " " + authority.replace(/[#^\[\]|\\/:*?"<>]/g, "").slice(0, 40);
if (tp.file.path(true) !== dest + ".md") await tp.file.move(dest);
tR += [
  "---",
  "type: extract",
  'authority: "[[' + authority + ']]"',
  "order: " + (parseInt(orderStr, 10) || 1),
  "criticality: ",
  "issues: []",
  "---",
  "",
].join("\n");
if (passage !== "") {
  tR += "> " + passage.split("\n").join("\n> ") + "\n";
} else {
  tR += "> (verbatim passage here)\n";
}
-%>

Why this passage matters; link issues in the properties panel.
