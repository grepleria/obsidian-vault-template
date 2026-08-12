---
case_timezone: ""
---
# Case dashboard

New matter? Work through [[Start Here]] once, then run the case from this page. The
**[[Field Guide]]** is the working manual — best practices, workflows, and how the
plugins hand off. Conventions live in [[CONVENTIONS]] — the vocabulary the whole system
filters on. Set `case_timezone` above (e.g. `America/Edmonton`): naive timestamps in
this vault mean that clock (CONVENTIONS §Dates).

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

```meta-bind-button
label: ⚑ Flag lead
style: default
action:
  type: templaterCreateNote
  templateFile: Templates/lead.md
  folderPath: Case/Leads
  fileName: New Lead
  openNote: true
```

Mid-thread finding? Flag a **lead** (button above, or type an inline
`- [ ] … #lead` task where you are) and keep working — see [[CONVENTIONS]] §Leads.
Questions: run **TaskNotes: Create new task** and tag it `#question`
(see [[CONVENTIONS]] §Questions).

## The spreadsheets

[[Facts]] · [[People]] · [[Organizations]] · [[Documents]] · [[Entities]] ·
[[Issues]] · [[Leads]] · [[Research]] · [[Transcripts]] · [[Reports]]

Full views: [[chronology.base|Chronology]] · [[cast.base|Cast]] ·
[[documents.base|Documents]] · [[issues.base|Issues]] · [[leads.base|Leads]] ·
[[research.base|Research]] · [[evaluation.base|Evaluation]] ·
[[questions.base|Questions]] · [[timeline.base|Timeline]]

## What's new (14 days)

![[chronology.base#New in last 14 days]]

## Open leads

![[leads.base#Open leads]]

## Open questions

![[questions.base#Open questions]]
