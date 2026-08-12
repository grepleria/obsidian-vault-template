# Leads

The investigation's working edge. Mid-thread you hit something important — flag it here
and get back to the thread; the flag waits, organized by issue, and dated leads appear on
the case timeline alongside facts.

Two ways to capture (see [[CONVENTIONS]] §Leads):

1. **Inline, zero friction** — wherever you're working, type
   `- [ ] Chase the 5/14 wire ref [[ABC-000123]] #lead` and keep going. Convert it to a
   TaskNote later (right-click → convert); the `#lead` tag rides along.
2. **Structured** — the button below prompts (title, issues, event date, clipboard quote)
   in under 15 seconds.

When a lead proves out, **promote it to a fact** (➕ New fact, reuse the quote and cite),
link the fact in the lead's Resolution section, and mark the lead done.

```meta-bind-button
label: ⚑ Flag lead
style: primary
action:
  type: templaterCreateNote
  templateFile: Templates/lead.md
  folderPath: Case/Leads
  fileName: New Lead
  openNote: true
```

![[leads.base]]
