# Transcripts

One note per deposition/hearing transcript; the transcript PDF sits at
`Attachments/Evidence/<Deponent> Depo.pdf`. Facts cite testimony as
`Hawkins Depo 112:14` (page:line) with the transcript linked in `sources` — the
transcript note then lists every fact drawn from it (the deposition summary,
generated instead of written).

```meta-bind-button
label: ➕ New transcript
style: primary
action:
  type: templaterCreateNote
  templateFile: Templates/transcript.md
  folderPath: Case/Transcripts
  fileName: New Transcript
  openNote: true
```

Got the court reporter's **ASCII transcript**? `tools/convert_transcript.py` builds the
note with a `## Page N` section per page (original page/line numbering preserved), so
`[[HawkinsP Depo#Page 112]]` deep-links and the floating TOC navigates pages. PDF-only
transcripts: use the button above + PDF++ page cites.
