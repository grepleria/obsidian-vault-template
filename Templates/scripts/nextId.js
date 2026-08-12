/**
 * Next sequential record ID for a folder, e.g. nextId(tp, "Case/Facts", "F-") -> "F-0042".
 * Scans existing basenames for `${prefix}<digits>` and returns prefix + (max+1), zero-padded.
 */
module.exports = (tp, folder = "Case/Facts", prefix = "F-", width = 4) => {
  const escaped = prefix.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  const re = new RegExp("^" + escaped + "(\\d+)");
  let max = 0;
  for (const f of app.vault.getMarkdownFiles()) {
    if (!f.path.startsWith(folder + "/")) continue;
    const m = f.basename.match(re);
    if (m) max = Math.max(max, parseInt(m[1], 10));
  }
  return prefix + String(max + 1).padStart(width, "0");
};
