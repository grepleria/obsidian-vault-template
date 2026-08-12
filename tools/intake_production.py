#!/usr/bin/env python3
"""Production intake: PDFs -> Attachments/Evidence/ + one document note each.

Walks a folder of produced PDFs, optionally OCRs them (ocrmypdf, if installed),
copies them into the vault named by Bates number, and emits one metadata note per
document into Case/Documents/ following Case/CONVENTIONS.md. Idempotent: existing
evidence files and notes are never overwritten.

Usage:
  intake_production.py --source ~/productions/VOL001 [--vault .] [--metadata index.csv]
                       [--production VOL001] [--producing-party "[[ABI]]"]
                       [--no-ocr] [--dry-run]

Metadata CSV (optional; headers case-insensitive, extra columns ignored):
  file          source filename this row describes (else row order is ignored)
  bates_begin   target ID + filename (else derived from the source filename)
  bates_end, date, doc_type, title, authors, recipients, producing_party, privilege
  - date accepts fuzzy forms: 2008-05-14 · 5/14/2008 · 05/??/2008 · 5/2008 · 2008
  - authors/recipients: semicolon-separated short names -> [[links]]
"""

from __future__ import annotations

import argparse
import csv
import re
import shutil
import subprocess
import sys
from pathlib import Path

DOC_TYPES = {"email", "memo", "letter", "contract", "report", "filing", "photo", "spreadsheet", "other"}
PRIVILEGE = {"none", "attorney-client", "work-product", "both"}


def sanitize_id(stem: str) -> str:
    out = re.sub(r"[^A-Za-z0-9-]+", "-", stem).strip("-")
    return out or "DOC-UNNAMED"


def parse_fuzzy_date(raw: str) -> tuple[str, str, str]:
    """Return (date, qualifier, display) per CONVENTIONS §Dates."""
    s = (raw or "").strip()
    if not s or s.lower() == "tbd":
        return "", "on", ""
    if s.lower() in ("na", "n/a"):
        return "", "na", ""
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})[T ](\d{1,2}):(\d{2})(?::(\d{2}))?(Z|[+-]\d{2}:?\d{2})?", s)
    if m:  # ISO datetime, T or space in — normalized to T + seconds out
        off = m[7] or ""
        if re.fullmatch(r"[+-]\d{4}", off):
            off = off[:3] + ":" + off[3:]
        iso = f"{m[1]}-{int(m[2]):02d}-{int(m[3]):02d}T{int(m[4]):02d}:{m[5]}:{m[6] or '00'}{off}"
        return iso, "on", ""
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if m:
        return f"{m[1]}-{int(m[2]):02d}-{int(m[3]):02d}", "on", ""
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        return f"{m[3]}-{int(m[1]):02d}-{int(m[2]):02d}", "on", ""
    m = re.fullmatch(r"(\d{1,2})/\?\?/(\d{4})", s) or re.fullmatch(r"(\d{1,2})/(\d{4})", s)
    if m:
        return f"{m[2]}-{int(m[1]):02d}-01", "circa", f"{int(m[1]):02d}/??/{m[2]}"
    m = re.fullmatch(r"(\d{4})", s)
    if m:
        return f"{m[1]}-01-01", "circa", f"??/??/{m[1]}"
    return "", "on", s  # unparseable: keep the text, no sort date


def links_list(raw: str) -> str:
    names = [n.strip() for n in (raw or "").split(";") if n.strip()]
    return "[" + ", ".join(f'"[[{n}]]"' for n in names) + "]"


def yaml_quote(s: str) -> str:
    return '"' + (s or "").replace("\\", "\\\\").replace('"', '\\"') + '"'


def document_note(bates: str, row: dict) -> str:
    date, qual, disp = parse_fuzzy_date(row.get("date", ""))
    doc_type = (row.get("doc_type", "") or "other").strip().lower()
    if doc_type not in DOC_TYPES:
        doc_type = "other"
    privilege = (row.get("privilege", "") or "none").strip().lower()
    if privilege not in PRIVILEGE:
        privilege = "none"
    fm = [
        "---",
        "type: document",
        f"aliases: [{yaml_quote(row.get('title', ''))}]" if row.get("title") else "aliases: []",
        f"bates_begin: {bates}",
        f"bates_end: {row.get('bates_end', '').strip()}",
        f"date: {date}",
        f"date_qualifier: {qual}",
        f"date_display: {yaml_quote(disp)}",
        f"doc_type: {doc_type}",
        f"authors: {links_list(row.get('authors', ''))}",
        f"recipients: {links_list(row.get('recipients', ''))}",
        "copied_to: []",
        f"producing_party: {yaml_quote(row.get('producing_party', ''))}",
        f"production: {row.get('production', '').strip()}",
        f"privilege: {privilege}",
        'privilege_basis: ""',
        "review_status: unreviewed",
        'reviewed_by: ""',
        'depo_exhibit: ""',
        'trial_exhibit: ""',
        f'file: "[[{bates}.pdf]]"',
        "---",
    ]
    body = f"""
> [!info]- Review coding
> **Review:** `INPUT[inlineSelect(option(unreviewed), option(in-review), option(reviewed), option(hot)):review_status]` · **Privilege:** `INPUT[inlineSelect(option(none), option(attorney-client), option(work-product), option(both)):privilege]`

{row.get('title', '') or 'One-paragraph description.'}

## Facts sourced from this document

```base
filters:
  and:
    - 'note.type == "fact"'
    - note.sources.contains(this.file.asLink())
views:
  - type: table
    name: Facts
    order:
      - file.name
      - note.status
      - note.materiality
      - note.source_cite
    sort:
      - column: note.date
        direction: ASC
```
"""
    return "\n".join(fm) + "\n" + body


def have_ocrmypdf() -> bool:
    return shutil.which("ocrmypdf") is not None


def ocr_copy(src: Path, dest: Path) -> str:
    """OCR src into dest (adds text layer only where needed). Falls back to copy."""
    cmd = ["ocrmypdf", "--skip-text", "--quiet", str(src), str(dest)]
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
        if res.returncode == 0 and dest.exists():
            return "ocr"
        dest.unlink(missing_ok=True)
        shutil.copy2(src, dest)
        return f"copy (ocrmypdf rc={res.returncode})"
    except Exception as e:  # noqa: BLE001 — any OCR failure degrades to plain copy
        dest.unlink(missing_ok=True)
        shutil.copy2(src, dest)
        return f"copy (ocr failed: {e.__class__.__name__})"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source", required=True, type=Path, help="folder of produced PDFs")
    ap.add_argument("--vault", type=Path, default=Path(__file__).resolve().parent.parent, help="vault root (default: repo root)")
    ap.add_argument("--metadata", type=Path, help="CSV production index")
    ap.add_argument("--production", default="", help="production label, e.g. VOL001")
    ap.add_argument("--producing-party", default="", help='e.g. "[[ABI]]"')
    ap.add_argument("--no-ocr", action="store_true", help="copy without running ocrmypdf")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    evidence = args.vault / "Attachments" / "Evidence"
    documents = args.vault / "Case" / "Documents"
    for d in (evidence, documents):
        if not d.is_dir():
            print(f"error: {d} not found — is --vault a provisioned litigation vault?", file=sys.stderr)
            return 2

    meta: dict[str, dict] = {}
    if args.metadata:
        with open(args.metadata, newline="", encoding="utf-8-sig") as fh:
            for row in csv.DictReader(fh):
                row = {(k or "").strip().lower(): (v or "").strip() for k, v in row.items()}
                key = row.get("file") or row.get("bates_begin") or ""
                if key:
                    meta[key.lower()] = row

    use_ocr = not args.no_ocr and have_ocrmypdf()
    if not args.no_ocr and not use_ocr:
        print("note: ocrmypdf not found — copying without OCR (install: brew install ocrmypdf)")

    pdfs = sorted(p for p in args.source.rglob("*") if p.suffix.lower() == ".pdf" and p.is_file())
    if not pdfs:
        print(f"error: no PDFs under {args.source}", file=sys.stderr)
        return 2

    done = skipped = 0
    for src in pdfs:
        row = meta.get(src.name.lower(), {}) or meta.get(src.stem.lower(), {})
        bates = sanitize_id(row.get("bates_begin") or src.stem)
        row.setdefault("production", args.production)
        row.setdefault("producing_party", args.producing_party)
        dest_pdf = evidence / f"{bates}.pdf"
        dest_note = documents / f"{bates}.md"

        if dest_pdf.exists() and dest_note.exists():
            skipped += 1
            continue
        if args.dry_run:
            print(f"would ingest {src.name} -> {bates}.pdf + {bates}.md")
            done += 1
            continue
        if not dest_pdf.exists():
            if use_ocr:
                how = ocr_copy(src, dest_pdf)
            else:
                shutil.copy2(src, dest_pdf)
                how = "copy"
        else:
            how = "pdf exists"
        if not dest_note.exists():
            dest_note.write_text(document_note(bates, row), encoding="utf-8")
        print(f"ingested {src.name} -> {bates} ({how})")
        done += 1

    print(f"\n{done} ingested, {skipped} already present, {len(pdfs)} total")
    return 0


if __name__ == "__main__":
    sys.exit(main())
