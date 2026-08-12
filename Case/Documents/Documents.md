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

![[documents.base]]
