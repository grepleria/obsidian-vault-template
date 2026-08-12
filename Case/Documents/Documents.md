# Documents

One metadata note per evidentiary document. Filename = **beginning Bates number**
(`ABC-000123`); the PDF itself lives at `Attachments/Evidence/ABC-000123.pdf` (same
basename). Code review status and privilege here; facts cite documents by linking them in
`sources`.

```meta-bind-button
label: ➕ New document
style: primary
action:
  type: templaterCreateNote
  templateFile: Templates/document.md
  folderPath: Case/Documents
  fileName: New Document
  openNote: true
```

**Bulk productions** don't use the button — run `tools/intake_production.py` (OCRs,
Bates-names, and generates these notes from the production index; see `tools/README.md`).

**Capture a fact from a PDF in 3 gestures:** select text → click a highlight color in the
PDF++ toolbar (default action copies *quote + Bates cite*) → **➕ New fact** → "Use
clipboard as the source quote".

![[documents.base]]
