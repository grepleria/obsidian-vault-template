# tools/ — evidence-pipeline scripts (Litigation module, Phase 2)

Operator-side tooling; not part of the vault payload. All scripts are Python 3
standard-library only (except `convert_msg.py`, which needs `extract-msg`). Run them from
anywhere; they default `--vault` to this repo's root.

## intake_production.py — bulk production intake

Turns a folder of produced PDFs into evidence + metadata notes, enforcing the
conventions the whole module filters on: OCR text layer (via `ocrmypdf --skip-text`, if
installed — `brew install ocrmypdf`), Bates-named file in `Attachments/Evidence/`, and a
document note in `Case/Documents/` per file. Idempotent — reruns skip anything already
present.

```bash
python3 tools/intake_production.py --source ~/productions/VOL001 \
    --metadata ~/productions/VOL001/index.csv \
    --production VOL001 --producing-party "[[ABI]]"
```

CSV columns (all optional, case-insensitive): `file`, `bates_begin`, `bates_end`,
`date` (fuzzy forms accepted: `05/??/2008`, `5/2008`, `2008`), `doc_type`, `title`,
`authors`/`recipients` (semicolon-separated short names → `[[links]]`),
`producing_party`, `privilege`. Without a CSV, the Bates ID is derived from each
filename. Use `--dry-run` first on a new production; `--no-ocr` to skip OCR.

## convert_transcript.py — ASCII transcript → Markdown

Converts a court reporter's ASCII transcript into `Case/Transcripts/<Deponent> Depo.md`
with a `## Page N` section per page (original page/line numbering preserved in fences),
so `[[HawkinsP Depo#Page 112]]` deep-links and floating-toc navigates pages. Detects
page breaks by form feed or bare page-number lines; irregular formats take
`--page-re REGEX` (one capture group = page number).

```bash
python3 tools/convert_transcript.py --input hawkins.txt --deponent HawkinsP --date 2026-09-14
```

For PDF-only transcripts, skip this and use the transcript template + PDF++ page cites.

## convert_msg.py — Outlook .msg → .eml (interim)

`pip install extract-msg`, then:

```bash
python3 tools/convert_msg.py --input ~/exports/mailbox --recursive --out ~/exports/eml
```

The msg-handler plugin remains a viewer of last resort; email that is
evidence-of-record should be converted to PDF (Bates-stamped) and ingested via
`intake_production.py`. The durable automation home for conversion is a platform n8n
flow on the intake share (post-webhook gives the vault a two-way hook when that lands).

## The 3-gesture fact capture (after intake)

1. Open the evidence PDF, select text.
2. Click the highlight color in the PDF++ toolbar — the default copy action is **"Fact
   source (quote + cite)"** with the **Bates cite** display format, so the clipboard now
   holds the quote plus a `[[ABC-000123.pdf#page=14|ABC-000123 at 14]]` link (page labels
   → set them once per PDF if the production's printed Bates offset differs).
3. **➕ New fact** → answer the prompts → choose *"Use clipboard as the source quote"*.
