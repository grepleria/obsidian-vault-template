#!/usr/bin/env python3
"""ASCII deposition transcript -> Markdown transcript note with per-page anchors.

Produces Case/Transcripts/<Deponent> Depo[ Vol N].md: typed frontmatter, a
facts-sourced view, then one `## Page N` section per transcript page with the
original page/line text preserved in a fence. Facts cite `<Deponent> Depo 112:14`
and can deep-link `[[<Deponent> Depo#Page 112]]`.

Page-break detection (first match wins per line):
  1. form feed (\\f)
  2. a bare page-number line (optionally like "Page 12" / "0012") — accepted only
     when it advances the current page by 1..50 (guards against line numbers/cites)
  3. --page-re REGEX with one capture group for the page number

Usage:
  convert_transcript.py --input hawkins.txt --deponent HawkinsP [--date 2026-09-14]
                        [--volume 2] [--vault .] [--page-re REGEX] [--force]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

BARE_PAGE = re.compile(r"^\s*(?:Page\s+)?0*(\d{1,4})\s*$", re.IGNORECASE)


def split_pages(text: str, page_re: str | None) -> list[tuple[int, list[str]]]:
    """Return [(page_no, lines)]; page_no 0 = front matter before the first marker."""
    custom = re.compile(page_re) if page_re else None
    pages: list[tuple[int, list[str]]] = []
    current_no = 0
    current: list[str] = []

    def flush() -> None:
        nonlocal current
        if any(line.strip() for line in current):
            pages.append((current_no, current))
        current = []

    # split on \n only — str.splitlines() would swallow the \f page breaks
    for rawline in text.replace("\r\n", "\n").split("\n"):
        line = rawline
        if "\f" in line:
            before, _, after = line.partition("\f")
            if before.strip():
                current.append(before)
            flush()
            current_no = current_no + 1 if current_no else 1
            line = after
            if not line.strip():
                continue
        m = custom.match(line) if custom else None
        if m:
            flush()
            current_no = int(m.group(1))
            continue
        m = BARE_PAGE.match(line)
        if m:
            n = int(m.group(1))
            fresh_page = not any(x.strip() for x in current)
            if current_no == 0 or (current_no < n <= current_no + 50) or (fresh_page and n == current_no):
                flush()
                current_no = n
                continue
        current.append(line)
    flush()
    return pages


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", required=True, type=Path, help="ASCII transcript (.txt)")
    ap.add_argument("--deponent", required=True, help="short name, e.g. HawkinsP")
    ap.add_argument("--date", default="", help="deposition date YYYY-MM-DD")
    ap.add_argument("--volume", type=int, default=0)
    ap.add_argument("--vault", type=Path, default=Path(__file__).resolve().parent.parent)
    ap.add_argument("--page-re", help="custom page-break regex with one capture group")
    ap.add_argument("--force", action="store_true", help="overwrite an existing transcript note")
    args = ap.parse_args()

    name = f"{args.deponent} Depo" + (f" Vol {args.volume}" if args.volume else "")
    dest = args.vault / "Case" / "Transcripts" / f"{name}.md"
    if dest.exists() and not args.force:
        print(f"error: {dest} exists (use --force to overwrite)", file=sys.stderr)
        return 2

    text = args.input.read_text(encoding="utf-8", errors="replace")
    pages = split_pages(text, args.page_re)
    if not pages:
        print("error: no pages detected — try --page-re", file=sys.stderr)
        return 2

    out: list[str] = [
        "---",
        "type: transcript",
        f'deponent: "[[{args.deponent}]]"',
        f"date: {args.date}",
        f"volumes: {args.volume if args.volume else 1}",
        "errata_due: ",
        f'file: "[[{name}.pdf]]"',
        "---",
        f"Converted from `{args.input.name}` — original page/line numbering preserved.",
        f"Cite as `{args.deponent} Depo <page>:<line>`; deep-link pages as "
        f"`[[{name}#Page <n>]]`.",
        "",
        "## Facts sourced from this transcript",
        "",
        "```base",
        "filters:",
        "  and:",
        "    - 'note.type == \"fact\"'",
        "    - note.sources.contains(this.file.asLink())",
        "views:",
        "  - type: table",
        "    name: Facts",
        "    order:",
        "      - file.name",
        "      - note.status",
        "      - note.source_cite",
        "```",
        "",
    ]
    for no, lines in pages:
        out.append(f"## Page {no}" if no else "## Front matter")
        out.append("")
        out.append("```text")
        out.extend(line.replace("```", "'''") for line in lines)
        out.append("```")
        out.append("")

    dest.write_text("\n".join(out), encoding="utf-8")
    real = [no for no, _ in pages if no]
    span = f"Page {real[0]}–{real[-1]}" if real else "front matter only"
    print(f"wrote {dest} — {len(pages)} sections ({span})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
