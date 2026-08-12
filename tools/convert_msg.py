#!/usr/bin/env python3
"""Outlook .msg -> .eml conversion (interim, until the platform n8n flow exists).

The msg-handler plugin is a dormant viewer; the durable path for email evidence is
conversion to .eml (readable by maintained plugins) or printing to PDF for
evidence-of-record. Requires the extract-msg package:  pip install extract-msg

Usage:
  convert_msg.py --input file.msg|folder [--out DIR] [--recursive]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", required=True, type=Path, help=".msg file or folder of them")
    ap.add_argument("--out", type=Path, help="output folder (default: alongside input)")
    ap.add_argument("--recursive", action="store_true")
    args = ap.parse_args()

    try:
        import extract_msg  # type: ignore
    except ImportError:
        print("error: extract-msg not installed — run: pip install extract-msg", file=sys.stderr)
        return 2

    if args.input.is_dir():
        pattern = "**/*.msg" if args.recursive else "*.msg"
        files = sorted(args.input.glob(pattern))
    else:
        files = [args.input]
    if not files:
        print("error: no .msg files found", file=sys.stderr)
        return 2

    ok = failed = 0
    for f in files:
        dest_dir = args.out or f.parent
        dest_dir.mkdir(parents=True, exist_ok=True)
        dest = dest_dir / (f.stem + ".eml")
        if dest.exists():
            print(f"skip (exists): {dest.name}")
            continue
        try:
            msg = extract_msg.openMsg(str(f))
            data = msg.asEmailMessage().as_bytes()
            dest.write_bytes(data)
            print(f"converted {f.name} -> {dest.name}")
            ok += 1
        except Exception as e:  # noqa: BLE001 — report and continue the batch
            print(f"FAILED {f.name}: {e}", file=sys.stderr)
            failed += 1

    print(f"\n{ok} converted, {failed} failed, {len(files)} total")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
