#!/usr/bin/env python3
"""Litigation-vault lint: enforce Case/CONVENTIONS.md so the views stay trustworthy.

Checks record folders under Case/ for: expected `type` per folder, pick-list vocabulary,
ISO 8601 date shapes (T separator; offsets flagged per policy), sourceless/unlinked
facts, unresolved [[links]], duplicate identities/aliases, dotted property names,
file-order numeric-prefix pollution, and stale open leads.

Usage:  lint_vault.py [--vault DIR] [--create-stubs] [--write-report]
Exit 1 when errors are found (warnings/info don't fail).
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

FOLDER_TYPES = {
    "Case/Facts": {"fact"},
    "Case/Documents": {"document"},
    "Case/People": {"person"},
    "Case/Organizations": {"organization"},
    "Case/Entities": {"entity"},
    "Case/Issues": {"issue"},
    "Case/Research": {"authority", "extract"},
    "Case/Transcripts": {"transcript"},
}
VOCAB = {
    "status": {"undisputed", "disputed-by-us", "disputed-by-opposition", "prospective", "unsure",
               "open", "in-progress", "done"},  # latter three: TaskNotes statuses on leads/questions
    "materiality": {"material", "background", "unsure"},
    "side": {"us", "opposition", "neutral", "court"},
    "depo_status": {"none", "scheduled", "taken", "errata-pending"},
    "privilege": {"none", "attorney-client", "work-product", "both"},
    "review_status": {"unreviewed", "in-review", "reviewed", "hot"},
    "doc_type": {"email", "memo", "letter", "contract", "report", "filing", "photo", "spreadsheet", "other"},
    "entity_type": {"event", "place", "physical-evidence", "pleading", "proceeding",
                    "other-discovery", "demonstrative", "other"},
    "authority_type": {"case-law", "statute", "regulation", "rule", "secondary"},
    "date_qualifier": {"on", "circa", "before", "after", "on-or-before", "on-or-after", "range", "na"},
    "criticality": {"a", "b", "c"},
    "review": {"pending"},
}
EVAL_VALUES = {"heavily-for-us", "for-us", "neutral", "against-us", "heavily-against-us"}
DATE_FIELDS = {"date", "date_end", "entered", "depo_date", "date_verified", "service_date",
               "response_date", "errata_due", "begin", "end", "due", "scheduled"}
ISO_RE = re.compile(r"^\d{4}-\d{2}-\d{2}(T\d{2}:\d{2}(:\d{2})?(Z|[+-]\d{2}:\d{2})?)?$")
SPACE_DT_RE = re.compile(r"^\d{4}-\d{2}-\d{2} \d{1,2}:\d{2}")
WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")
NON_RECORD = {"CONVENTIONS", "Start Here", "Case", "Field Guide"}


def parse_frontmatter(text: str) -> tuple[dict[str, object], list[str]]:
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return {}, []
    fm: dict[str, object] = {}
    raw: list[str] = []
    key = None
    for i in range(1, len(lines)):
        line = lines[i]
        if line.strip() == "---":
            return fm, raw
        raw.append(line)
        m = re.match(r"^([^\s:][^:]*):\s*(.*)$", line)
        if m:
            key = m.group(1).strip()
            fm[key] = m.group(2).strip()
        elif key and re.match(r"^\s+-\s+(.*)$", line):
            if not isinstance(fm.get(key), list):
                fm[key] = [fm[key]] if fm.get(key) else []
            fm[key].append(re.match(r"^\s+-\s+(.*)$", line).group(1).strip())  # type: ignore[union-attr]
    return fm, raw


def tags_of(fm: dict[str, object]) -> set[str]:
    v = fm.get("tags", "")
    if isinstance(v, list):
        items = v
    else:
        items = [x.strip() for x in str(v).strip("[]").split(",")]
    return {i.strip().strip('"').strip("'").lstrip("#") for i in items if i and i.strip()}


class Lint:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warns: list[str] = []
        self.infos: list[str] = []


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--vault", type=Path, default=Path(__file__).resolve().parent.parent)
    ap.add_argument("--create-stubs", action="store_true",
                    help="create Case/Entities stubs (review: pending) for unresolved links")
    ap.add_argument("--write-report", action="store_true", help="also write Case/Reports/lint-<stamp>.md")
    ap.add_argument("--stale-days", type=int, default=14)
    args = ap.parse_args()
    vault: Path = args.vault
    if not (vault / "Case").is_dir():
        print(f"error: {vault}/Case not found", file=sys.stderr)
        return 2
    L = Lint()

    all_files = [p for p in vault.rglob("*") if p.is_file() and ".obsidian" not in p.parts]
    basenames = {p.stem for p in all_files}
    alias_owner: dict[str, str] = {}
    case_md = sorted((vault / "Case").rglob("*.md")) + sorted((vault / "TaskNotes").rglob("*.md") if (vault / "TaskNotes").is_dir() else [])

    parsed: dict[Path, dict[str, object]] = {}
    for p in case_md:
        fm, raw = parse_frontmatter(p.read_text(encoding="utf-8"))
        parsed[p] = fm
        for line in raw:
            if re.match(r"^[\w-]*\.[\w.-]*\s*:", line):
                L.errors.append(f"{p.name}: dotted property name in frontmatter — breaks link renaming: `{line.strip()}`")
        m = re.match(r'^\s*\[(.*)\]\s*$', str(fm.get("aliases", "")))
        if m:
            for a in re.findall(r'"([^"]+)"', m.group(1)):
                if a in alias_owner and alias_owner[a] != p.stem:
                    L.warns.append(f'duplicate alias "{a}": {alias_owner[a]} and {p.stem}')
                elif a in basenames and a != p.stem:
                    L.warns.append(f'alias "{a}" on {p.stem} shadows an existing note name')
                else:
                    alias_owner[a] = p.stem
    resolvable = basenames | set(alias_owner)

    stub_targets: set[str] = set()
    now = dt.datetime.now()

    for p in case_md:
        rel = p.relative_to(vault).as_posix()
        folder = "/".join(rel.split("/")[:2])
        fm = parsed[p]
        is_folder_note = p.stem == p.parent.name or p.stem in NON_RECORD or p.parent.name == "Views" or p.parent.name == "Reports"

        if folder in FOLDER_TYPES and not is_folder_note:
            t = str(fm.get("type", ""))
            if not fm:
                L.warns.append(f"{rel}: record has no frontmatter")
            elif t not in FOLDER_TYPES[folder]:
                L.warns.append(f"{rel}: type '{t or '(none)'}' unexpected in {folder}")
        if folder == "Case/Leads" and not is_folder_note:
            tg = tags_of(fm)
            if not {"task", "lead"} <= tg:
                L.warns.append(f"{rel}: lead missing task/lead tags (has: {sorted(tg)})")

        for key, val in fm.items():
            if isinstance(val, list):
                continue
            v = str(val).strip().strip('"')
            if not v:
                continue
            if key in VOCAB and v not in VOCAB[key]:
                L.errors.append(f"{rel}: {key}: '{v}' not in vocabulary {sorted(VOCAB[key])}")
            if key.startswith("eval_") and v not in EVAL_VALUES:
                L.errors.append(f"{rel}: {key}: '{v}' not an evaluation value")
            if key in DATE_FIELDS:
                if SPACE_DT_RE.match(v):
                    L.errors.append(f"{rel}: {key}: '{v}' uses a space separator — store with T: "
                                    f"{v.replace(' ', 'T', 1)} (CONVENTIONS §Dates)")
                elif not ISO_RE.match(v):
                    L.errors.append(f"{rel}: {key}: '{v}' is not ISO 8601 (YYYY-MM-DD[THH:mm[:ss]])")
                elif re.search(r"(Z|[+-]\d{2}:\d{2})$", v):
                    L.infos.append(f"{rel}: {key} carries a timezone offset ({v}) — confirm normalized "
                                   f"to case time per policy")

        if folder == "Case/Facts" and not is_folder_note and fm:
            status = str(fm.get("status", "")).strip()
            sources = str(fm.get("sources", "")).strip()
            cite = str(fm.get("source_cite", "")).strip().strip('"')
            if status != "prospective" and sources in ("", "[]") and not cite:
                L.warns.append(f"{rel}: non-prospective fact with no source or cite")
            if str(fm.get("issues", "")).strip() in ("", "[]"):
                L.warns.append(f"{rel}: fact linked to no issues")

        if not is_folder_note and re.match(r"^\d+[ _-]", p.stem):
            L.warns.append(f"{rel}: leading-number filename — file-order prefixes are banned in record folders")

        tg = tags_of(fm)
        if "lead" in tg and str(fm.get("status", "")) != "done":
            age = (now - dt.datetime.fromtimestamp(p.stat().st_ctime)).days
            if age > args.stale_days:
                L.infos.append(f"{rel}: open lead is {age}d old — work it or close it")

        if is_folder_note:
            continue  # docs and folder notes carry example links; only records are scanned
        body = p.read_text(encoding="utf-8")
        for target in WIKILINK_RE.findall(body):
            t = target.strip()
            if not t or "/" in t or t.endswith(".base"):
                continue
            name = re.sub(r"\.(md|pdf|eml|msg|png|jpg|jpeg|mp4|wav)$", "", t)
            if name not in resolvable and t not in resolvable:
                if t.endswith((".pdf", ".eml", ".msg")):
                    L.warns.append(f"{rel}: linked evidence file not in vault yet: [[{t}]]")
                else:
                    L.warns.append(f"{rel}: unresolved link [[{t}]]")
                    stub_targets.add(name)

    if args.create_stubs and stub_targets:
        ent = vault / "Case" / "Entities"
        for name in sorted(stub_targets):
            if re.search(r'[#^\[\]|\\/:*?"<>]', name):
                continue
            dest = ent / f"{name}.md"
            if dest.exists():
                continue
            dest.write_text(
                "---\ntype: entity\nentity_type: other\nreview: pending\naliases: []\n"
                f'full_name: "{name}"\nrole: ""\nkey: false\n---\n'
                "Auto-created stub for an unresolved link — set the real entity type (or move to "
                "People/Organizations and retype), fill the role, then remove `review: pending`.\n",
                encoding="utf-8")
            L.infos.append(f"created stub Case/Entities/{name}.md (review: pending)")

    lines = [f"# Vault lint — {now.strftime('%Y-%m-%dT%H:%M:%S')}", ""]
    for label, bucket in (("ERRORS", L.errors), ("WARNINGS", L.warns), ("INFO", L.infos)):
        lines.append(f"## {label} ({len(bucket)})")
        lines.extend(f"- {x}" for x in bucket)
        lines.append("")
    report = "\n".join(lines)
    print(report)
    if args.write_report:
        out = vault / "Case" / "Reports" / f"lint-{now.strftime('%Y%m%d-%H%M')}.md"
        out.write_text(report, encoding="utf-8")
        print(f"report written: {out}")
    return 1 if L.errors else 0


if __name__ == "__main__":
    sys.exit(main())
