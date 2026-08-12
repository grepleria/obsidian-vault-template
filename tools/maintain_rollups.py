#!/usr/bin/env python3
"""Materialize issue roll-ups: write each issue's transitive `descendants` list.

Facts link to the MOST SPECIFIC issue; issue pages widen their views with
`note.issues.containsAny(this.file.properties.descendants)`. This script recomputes
`descendants:` for every note in Case/Issues/ from the `parent:` links and rewrites the
frontmatter line in place. Run after changing the issue tree (or nightly via agent).

Usage:  maintain_rollups.py [--vault DIR] [--check]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

PARENT_RE = re.compile(r'^parent:\s*"?\[\[([^\]|#]+?)(?:\|[^\]]*)?\]\]"?\s*$')


def frontmatter_span(lines: list[str]) -> tuple[int, int] | None:
    if not lines or lines[0].strip() != "---":
        return None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return (0, i)
    return None


def read_parent(lines: list[str], span: tuple[int, int]) -> str | None:
    for i in range(span[0] + 1, span[1]):
        m = PARENT_RE.match(lines[i])
        if m:
            return m.group(1).strip()
    return None


def replace_descendants(lines: list[str], span: tuple[int, int], value_line: str) -> list[str]:
    """Replace (or insert) the descendants entry, handling inline and block lists."""
    out = lines[: span[0] + 1]
    i = span[0] + 1
    replaced = False
    while i < span[1]:
        line = lines[i]
        if re.match(r"^descendants:", line):
            out.append(value_line)
            replaced = True
            i += 1
            while i < span[1] and re.match(r"^\s+-\s", lines[i]):
                i += 1  # swallow block-list items
            continue
        out.append(line)
        i += 1
    if not replaced:
        out.append(value_line)
    out.extend(lines[span[1]:])
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--vault", type=Path, default=Path(__file__).resolve().parent.parent)
    ap.add_argument("--check", action="store_true", help="report changes without writing")
    args = ap.parse_args()

    issues_dir = args.vault / "Case" / "Issues"
    if not issues_dir.is_dir():
        print(f"error: {issues_dir} not found", file=sys.stderr)
        return 2

    files: dict[str, Path] = {}
    parents: dict[str, str | None] = {}
    for p in sorted(issues_dir.glob("*.md")):
        if p.stem == "Issues":
            continue
        lines = p.read_text(encoding="utf-8").split("\n")
        span = frontmatter_span(lines)
        if span is None:
            print(f"warn: {p.name} has no frontmatter — skipped")
            continue
        files[p.stem] = p
        parents[p.stem] = read_parent(lines, span)

    children: dict[str, list[str]] = {name: [] for name in files}
    for name, parent in parents.items():
        if parent is None:
            continue
        if parent not in files:
            print(f"warn: {name}: parent [[{parent}]] does not exist in Case/Issues/")
            continue
        children[parent].append(name)

    def descendants_of(name: str, seen: set[str]) -> list[str]:
        out: list[str] = []
        for child in sorted(children.get(name, [])):
            if child in seen:
                print(f"warn: cycle detected at {child} — truncating roll-up")
                continue
            out.append(child)
            out.extend(descendants_of(child, seen | {child}))
        return out

    changed = 0
    for name, path in files.items():
        desc = descendants_of(name, {name})
        value = "descendants: [" + ", ".join(f'"[[{d}]]"' for d in desc) + "]"
        lines = path.read_text(encoding="utf-8").split("\n")
        span = frontmatter_span(lines)
        new_lines = replace_descendants(lines, span, value)
        if new_lines != lines:
            changed += 1
            if args.check:
                print(f"would update {name}: {len(desc)} descendant(s)")
            else:
                path.write_text("\n".join(new_lines), encoding="utf-8")
                print(f"updated {name}: {len(desc)} descendant(s)")

    print(f"\n{len(files)} issues, {changed} {'needing update' if args.check else 'updated'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
