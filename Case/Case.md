# Case dashboard

New matter? Work through [[Start Here]] once, then run the case from this page.
Conventions live in [[CONVENTIONS]] — the vocabulary the whole system filters on.

## Capture

```meta-bind-button
label: ➕ New fact
style: primary
action:
  type: templaterCreateNote
  templateFile: Templates/fact.md
  folderPath: Case/Facts
  fileName: New Fact
  openNote: true
```

```meta-bind-button
label: 👤 New person
style: default
action:
  type: templaterCreateNote
  templateFile: Templates/person.md
  folderPath: Case/People
  fileName: New Person
  openNote: true
```

```meta-bind-button
label: 🏢 New organization
style: default
action:
  type: templaterCreateNote
  templateFile: Templates/organization.md
  folderPath: Case/Organizations
  fileName: New Organization
  openNote: true
```

```meta-bind-button
label: 📄 New document
style: default
action:
  type: templaterCreateNote
  templateFile: Templates/document.md
  folderPath: Case/Documents
  fileName: New Document
  openNote: true
```

```meta-bind-button
label: ⚖️ New issue
style: default
action:
  type: templaterCreateNote
  templateFile: Templates/issue.md
  folderPath: Case/Issues
  fileName: New Issue
  openNote: true
```

Questions: run **TaskNotes: Create new task** and tag it `#question`
(see [[CONVENTIONS]] §Questions).

## The spreadsheets

[[Facts]] · [[People]] · [[Organizations]] · [[Documents]] · [[Entities]] ·
[[Issues]] · [[Research]] · [[Transcripts]] · [[Reports]]

Full views: [[chronology.base|Chronology]] · [[cast.base|Cast]] ·
[[documents.base|Documents]] · [[issues.base|Issues]] · [[research.base|Research]] ·
[[evaluation.base|Evaluation]] · [[questions.base|Questions]] · [[timeline.base|Timeline]]

## What's new (14 days)

![[chronology.base#New in last 14 days]]

## Open questions

![[questions.base#Open questions]]
