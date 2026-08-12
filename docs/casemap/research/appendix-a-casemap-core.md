# LexisNexis CaseMap (Classic Windows Desktop) — Complete Technical Inventory

Research date: 2026-08-11. Primary basis: the official **CaseMap 14 User Guide** (709-page PDF, © 2019 RELX, release date January 14, 2019) [1], the LexisNexis CaseMap Suite support help sites for versions cm10–cm14 (lexisnexis.com/Casemapsuitesupport) [2]–[15], release notes [16][17], and contemporary press/industry coverage [18]–[24]. Facts drawn from the User Guide PDF or help.lexisnexis-hosted pages are **primary-source confirmed**; items from press or third-party commentary are marked as secondary. Unresolved items are flagged `UNVERIFIED`.

---

## 1. Product lineage, architecture, and status

### 1.1 History and version timeline

| Version | Date | Notes | Source class |
|---|---|---|---|
| CaseMap 1.0 | 1998 | Created by litigation consultants **Bob Wiss and Greg Krehel** (Ponte Vedra Beach, FL); sold by **CaseSoft**. Companion products: TimeMap, TextMap, NoteMap, DepPrep. | Secondary [19][20] |
| CaseMap 4 | 2002 | LLRX review era ("CaseMap at 4") | Secondary [20] |
| — | 2006 | **LexisNexis acquires CaseSoft**; CaseMap becomes a LexisNexis litigation product | Secondary [18][19] |
| CaseMap 10 | announced Feb 2012 | Added **case-wide full-text search**, bulk document importing (Import Linked Files Wizard), optional **DocManager** near-native viewer add-on; Search Link Assistant added in v10.1 | Secondary press [21] + primary (v10 help exists [2], guide notes "Search Link Assistant is new in CaseMap v10.1+" [1]) |
| CaseMap 11 | announced Jan 13 2015 | Ribbon UI (customizable), new Reports menu | Secondary [22] |
| CaseMap 12 | announced Sep 29 2015 | Document review/production features for small cases ("light eDiscovery") | Secondary [23] |
| CaseMap 12.1 | ~Mar 2016 | **SmartAssist** search assistant introduced | Secondary [24] |
| CaseMap 13 / 13.1 | ~2017 (13.1 Build 301 later) | Lexis Advance research integration, object auto-identification on Send-to-CaseMap | Primary release notes exist [16]; date approximate — UNVERIFIED exact release date |
| CaseMap 14.0 | Build 097 — **January 14, 2019** | Fact Dashboard; shared custom spreadsheet views; Use History CSV export; production Bates enhancement (Prod Bates Range appended per production); Fact Card enhancements; admin Case Unlocker; per-entity removal in object recognition; DocManager in-viewer search | Primary [1][17] |
| CaseMap 14.1 | Build 015 — **August 23, 2019** | Final documented desktop feature release | Primary [17] |
| CaseMap Cloud | Canada July 2021; US launch Feb 2022 | Web rewrite folding in TimeMap + TextMap functions; LexisNexis states it "will no longer push out updates" for desktop 13/14 but continues to support them; free migration assistance | Secondary [18] |
| CaseMap+ AI | 2025 (unveiled Mar 2025) | AI relaunch of the cloud product (doc/transcript summarization, timelines, heatmaps); classic desktop cases can be imported "preserving facts, issues, and document links" | Secondary [19][25][26] |

- `UNVERIFIED`: no CaseMap 14.2/14.3/14.4 release notes could be found; the official release-notes index lists only 14.0 and 14.1 [17]. Any reference to "14.4" appears unsupported. Desktop development effectively froze at 14.1 (2019).
- As of 2026 the classic desktop product is still installable/supported for existing customers but is legacy; all development is in CaseMap+ AI (cloud) [18][25][26].

### 1.2 Storage architecture

- **A "case" is a database file.** Local cases "still write to a Microsoft® Access database" (Jet/MDB engine) even in v13+ [8]. One case = one file stored on a network share (or local disk for solo use); multiple users open the same file concurrently over the LAN [1].
- **File extensions are versioned**: `.cm3`, `.cm4`, `.cm8`, `.cm9`, `.cm10`, `.cm12`, `.cm13`, `.cm14` … (one per major version) [8][27][28]. Opening an older case triggers a conversion wizard that **copies** data into a new-format file and renames the old file's extension to `.001` to prevent accidental reopening; conversion is one-way (no backward compatibility) [8].
- **SQL option (high level — CaseMap Server)**: with CaseMap Server installed, cases live in SQL Server (`.mdf`/`.ldf`), are registered/assigned to users in a **CaseMap Admin Console**, support Active Directory logon, mandatory per-user passwords, and admin-grantable permissions (e.g., right to create/delete spreadsheet fields can be revoked in SQL cases). The desktop client opens local and SQL cases interchangeably. A "CaseMap SQL Import Utility" migrates local cases to SQL [1][8]. (Details of Server itself are out of scope here.)
- **Replicas**: a case can be copied as a **replica** for offline work and later **synchronized** with the master; a replica can be synchronized only once; custom spreadsheets/fields cannot be added in replicas; some master-case operations are blocked while replicas are outstanding; annotations made in replicas merge on sync [1]. Use History records the replica number for each session [1].
- **Concurrency**: cell-level saving with a conflict error if two users type in the same cell simultaneously; several utilities (custom fields, bulk copy/update, custom spreadsheets) require **exclusive** open; v14 added an admin **Case Unlocker** to clear stale locks [1].
- **Time zone is a case-level property fixed at creation** and cannot be changed later; each date value can carry its own time-zone offset via the Date Stamper [1].
- **Case properties**: File > Case Properties stores court case number, opposing counsel, judge, description, plus a **Use History** tab (user, computer, login/logout timestamps, replica #; printable, CSV-exportable) [1].
- **Users**: staff are added per case as **Authors** or **Scribes** (a scribe enters data "on behalf of" an author; both identities are stamped). Local-case passwords are optional (not case sensitive); SQL-case passwords are mandatory [1].
- **Licensing**: sold per-user through LexisNexis sales (quote-based). Third-party estimates put CaseMap subscription pricing at roughly $50–$100/user/month (ITQlick, low reliability — `UNVERIFIED`); historically desktop was sold as per-seat licenses with annual maintenance (`UNVERIFIED` — no primary source found) [29].

---

## 2. Data model overview

- A case contains **five top-level spreadsheet families**: **Facts, All Objects (with 11 sub-spreadsheets), Issues, Questions, Research (3 spreadsheets)** [3][1].
- Terminology: columns = **fields**; rows = **records**; a field's cell set + record set intersect in **cells**. Data **auto-saves** on leaving a cell/record [3][1].
- **Field categories** (every spreadsheet's fields fall into four groups, also reflected as bars in the record Detail dialog) [4][1]:
  1. **Trait fields** — objective data (text, dates, lists, check boxes).
  2. **Evaluation fields** — per-user assessment values on fixed symbol scales.
  3. **# fields (Link Summary)** — read-only computed link counts; double-click opens a **List dialog** of the linked records (printable/exportable).
  4. **Update History fields** — read-only Creation/Last-Update Author, Scribe, Time Stamp.
- **Field data types** available for custom fields (v14): **Check box, Date, Description, Evaluation, Fixed list, Open-ended list, Numeric, Text** [1]. The v10 help also documents a **Currency** type ($ + 2 decimals, non-removable formatting) [4]. Type behaviors:
  - Text: up to 35 characters, sortable, no short-name recognition [4].
  - Description: up to **10,000 characters** (~5.5–6 pages), **recognizes short names** (chain-link icon in header), **not sortable** [4].
  - Numeric: integers; drops leading zeros, rounds decimals [4].
  - Open-ended list: header shows **`+`** (e.g., `Status+`, `Type+`); users can add values inline. Fixed list: closed value set. Admins can **convert open-ended → fixed** (and custom fixed back to open-ended) via Field Properties > Status tab, editing the value list there [1][4].
  - Evaluation: fixed symbol scale (see §7.3).
- **Visual indicators**: gray background = read-only field; chain-link icon = short-name-aware description field; `+` = open-ended list; paperclip icon on a record = linked file present [4][1].
- **Field-level security**: per-field, per-user **revoke edit rights** (Field Properties > Security > Modify). Field create/delete can be centrally restricted in SQL cases [1].
- **Custom fields** display in views and detail dialogs, are filterable/taggable, print on reports; creating one is an exclusive operation. Recommended to create in the specific object spreadsheet rather than All Objects [1].
- **Field admin**: insert/hide fields per personal view; drag-to-reorder; rename fields; delete fields (blocked while an outstanding replica contains the field); **Verify field use and history** utility shows where a field is used [1].
- **Custom spreadsheets**: users can add whole new object sub-spreadsheets (from an existing spreadsheet's column layout or from the default object template). New custom spreadsheets start with five fields: **Full Name, Short Name, Role In Case, Key, # Facts**. Requires exclusive access; unavailable in replicas; allowed in SQL cases. Sub-object spreadsheets (not the four primary ones) can be **renamed** (singular + plural, ≤25 chars, unique) and **reordered**; renames propagate through the UI, Send-to-CaseMap dialogs, and reports [1].

---

## 3. Spreadsheets and complete field inventories

Legend: type "Description (10k)" = short-name-aware 10,000-char text; "List+" = open-ended dropdown; "Fixed list" = closed dropdown; "#" = read-only count with drill-down list dialog; "Stamp" = read-only system value. All tables below are from the v14 field listings (User Guide ch. 4 [1] and the per-spreadsheet help pages [5][6][7]).

### 3.1 Facts spreadsheet

Purpose: the chronology. One row per fact; default sort = Date & Time ascending; undated facts show **TBD** ("To Be Determined") and sort to the top [1][9].

| Spreadsheet | Field | Type | Purpose |
|---|---|---|---|
| Facts | Date and Time | Date/Time (fuzzy-capable) | When the fact occurred. Supports fuzzy dates (`07/??/97`), date **status indicators** such as `<06/15/97` ("before 6/15/97"), date ranges, times, per-fact time zone, and `#n` sequence numbers for same-moment ordering [1] |
| Facts | Fact Text | Description (10k) | The fact statement; typing short names here auto-links objects |
| Facts | Linked Issues | Link field (issue short names) | Issues linked to the fact; unlimited links; maintained by Issue Linking pane or typing issue short names |
| Facts | Potential Source(s) | Description (10k) | Sources you hope to develop (e.g., upcoming depo) |
| Facts | Source(s) | Description (10k) | Definitive sources + cites (e.g., "ArndtDepo, Pg. 112, Line 14"); short-name aware |
| Facts | Source Quote | Description (10k) | Verbatim text captured by Send-to-CaseMap from an external app |
| Facts | Status+ | List+ (default values: **Undisputed, Disputed by: Us, Disputed by: Opposition, Prospective, Unsure**) | Dispute posture of the fact [1][10] |
| Facts | Status Description | Description (10k) | Why the fact is disputed |
| Facts | Material (a.k.a. Material+) | List (values **Yes / No / Unsure**) | Material-relevance flag; ships hidden in later versions but drives the Summary Judgment wizard's Material filter [10][1] |
| Facts | Key | Check box (Evaluation category) | Marks pivotal facts; toggle via double-click or SPACEBAR |
| Facts | Eval by [author initials] | Evaluation (Weight scale) | Optional per-user evaluation column(s) added by users (see §7.3) |
| Facts | Privilege Notes | Description (10k) | Confidential notes kept out of ordinary reports (referenced as an analysis field; ships hidden) [1][10] — `UNVERIFIED whether pre-built vs. conventionally-created custom field` |
| Facts | Attorney Notes | Description (10k) | Same caveat as Privilege Notes [10] |
| Facts | Related Files | File links (read-only, ellipsis-managed) | Extra manually attached files; excluded from search results and reports; discouraged in favor of Linked File on source objects |
| Facts | # Issues | # | Count of linked issues |
| Facts | # Objects | # | Count of objects mentioned by short name in the record |
| Facts | # Open Questions | # | Linked questions with Answer Status Unaddressed/In Progress |
| Facts | # Questions | # | All linked questions |
| Facts | # Source(s) | # | Objects cited by short name in Source(s) |
| Facts | Creation Author / Creation Scribe / Creation Time Stamp | Stamp | Who authorized / physically entered / when |
| Facts | Last Update Author / Last Update Scribe / Last Update Time Stamp | Stamp | Most recent change attribution |

**Fact date & time entry spec** (Facts Date & Time plus every fuzzy-capable date field) [9][1]:
- Default parse order MMDDYYYY; display of day-of-week and time toggleable (File > Options > Date).
- Fuzzy dates: `8/99` → `08/??/1999` (sorts as Aug 1 1999); `99` → `??/??/1999` (sorts as Jan 1 1999); day-unknown `05/??/2008` style supported everywhere fuzzy dates are allowed.
- Ranges: `7/1/08 - 7/4/08` (hyphen-separated; sorts by first date).
- Times: 12h or 24h; require a date; fuzzy time `4:??` → 4:00 a.m.
- Same-moment ordering: append `#1`, `#2` … sequence numbers.
- No date → **TBD**, sorts to top. `NA` is also an indexable date value.
- Before/after indicators: `<06/15/97` [1].
- **Date Stamper** dialog (ellipsis button) sets date, time, and **per-record time zone** (incl. GMT offsets like GMT+5:45); available in exactly six fields: Facts Date & Time; Persons Deposition Date; Documents Date; Events Begin/End Date and Time; Questions Due Date [1].

### 3.2 All Objects and the 11 object sub-spreadsheets

The object list ("nouns" / Cast of Characters). **Primary object spreadsheets (fixed, non-renamable): All Objects, Persons, Organizations, Documents.** **Renamable/reorderable sub-spreadsheets: Other Physical Evidence, Events, Places, Pleadings, Proceedings, Other Discovery, Demonstrative Evidence, Other Objects.** Total = All Objects + 11 sub-level spreadsheets [1][3]. (Help pages in some versions label "Other Physical Evidence" simply "Physical Evidence" in field-listing headers [1][5].) All Objects shows fields common to every type; sub-level-only fields are reachable via the **Record Detail** dialog from All Objects. Default All Objects sort: Object Type, then Full Name [1].

Recommended uses (from the guide): Events aggregate fact subsets; Places can be rooms/alleys/parcels; Other Discovery tracks interrogatories/RFPs/interviews; Demonstrative Evidence tracks exhibit graphics production; Other Objects for lexicons/glossaries; Other Physical Evidence as catch-all [1].

**Fields common to all object types** [5][1]:

| Spreadsheet | Field | Type | Purpose |
|---|---|---|---|
| All Objects | Object Type | Fixed list | Person, Organization, Document, etc.; determines sub-spreadsheet |
| All Objects | Full Name | Text (255) | Canonical name |
| All Objects | Short Name | Text (30, no spaces/punct.) | Unique link token (see §4) |
| All Objects | Role in Case | Description (10k) | The object's connection to the case |
| All Objects | Description | Description (10k) | Free description |
| All Objects | Key | Check box | Importance flag; primary categorization field for objects |
| All Objects | Eval by [author initials] | Evaluation (Weight scale) | Per-user for/against evaluation (addable on All Objects; **not** on subtype spreadsheets) [1] |
| All Objects | Linked File | File reference + viewer id | Attached source file (path + registered file viewer); paperclip icon on record |
| All Objects | Related Files | File links (read-only) | Extra attachments (same caveats as Facts) |
| All Objects | # Facts | # | Facts mentioning the object by short name |
| All Objects | # Key Facts | # | Linked facts with Key checked |
| All Objects | # Undisputed Facts | # | Linked facts with Status = Undisputed |
| All Objects | # Prospective Facts | # | Linked facts with Status = Prospective |
| All Objects | # Sourced Facts | # | Facts citing this object in Source(s) |
| All Objects | # Issues | # | Linked issues |
| All Objects | # Questions / # Open Questions | # | Linked questions / open ones |
| All Objects | Creation & Last Update Author/Scribe/Time Stamp | Stamp | Attribution (6 fields) |

**Type-specific fields** [5][1]:

| Object type | Field | Type | Purpose |
|---|---|---|---|
| Persons | Addresses | Description (10k) | Business/home/other addresses |
| Persons | Address: Email | Text/Description | Email address |
| Persons | Phone Numbers | Description (10k) | All phone numbers |
| Persons | Title | Description (10k) | Person's title |
| Persons | Gender | Fixed list (Female/Male) | Fixed values only |
| Persons | Works For+ | List+ (org short names) | Employer |
| Persons | Counsel | Description (10k) | Representing counsel |
| Persons | Deposition Date | Date (fuzzy, Date Stamper) | Scheduled/actual depo |
| Persons | Deposition Status+ | List+ | Deposed or not, etc. |
| Persons | At Trial+ | List+ | Will appear at trial / testimony method |
| Persons | Calling Party+ | List+ | Which party calls the witness |
| Documents | Bates - Begin | Alphanumeric (35) | Beginning Bates number (also default short-name source) |
| Documents | Bates - End | Alphanumeric (35) | Ending Bates number |
| Documents | Date | Date (fuzzy, Date Stamper) | Document date |
| Documents | Author+ | List+/Description | Author(s), by short name |
| Documents | Recipient(s) | Description (10k) | Recipients, by short name |
| Documents | Copied To | Description (10k) | CC recipients |
| Documents | Mentioned In | Description (10k) | Where the doc is referenced |
| Documents | Type+ | List+ | Document type |
| Documents | Producing Party+ | List+ | Producing party |
| Documents | Sent Via+ | List+ | Delivery method |
| Documents | Depo Ex. # / Trial Ex. # | Text (35) | Exhibit numbers |
| Documents | Privilege(+) | List+ (default values: **Atty Work Product; Atty-Client; Atty-Client and Atty Work Product; Not Privileged**; extensible) | Privilege coding driving the Privilege Log wizard (ships hidden) [1] |
| Documents | Source of Doc / Review Status / Reviewed By / Attachments | List/Text fields | Review-workflow coding fields present on Documents (documented in "Analyzing and linking documents") [1] |
| Documents (v14) | Prod Bates Range | Text (appended per production) | Production Bates audit trail added in v14 [1][17] |
| Other Physical Evidence | Bates # | Text (35) | Bates range for the item |
| Other Physical Evidence | Trial Ex. # | Text (35) | Exhibit number |
| Events | Begin Date and Time / End Date and Time | Date/Time (fuzzy, Date Stamper) | Event window |
| Events | Location | Description (10k) | Where |
| Events | Attendees | Description (10k) | Who attended (short names) |
| Organizations | Address: Business / Address: Email | Description | Addresses |
| Organizations | Phone Numbers | Description | Numbers |
| Places | *(no unique pre-built fields documented)* | — | — |
| Pleadings | Date | Date (fuzzy) | Pleading date |
| Pleadings | Type+ | List+ | Complaint, Answer, Reply, … |
| Proceedings | Date / Notice Date | Date (fuzzy) | Proceeding + notice dates |
| Proceedings | Type+ | List+ | Deposition, grand jury, arraignment, … |
| Proceedings | Status+ | List+ | Completed or not |
| Proceedings | Attendees | Description (10k) | Attendees |
| Proceedings | Subpoena Served | Check box | Subpoena status |
| Other Discovery | Type+ | List+ | Interrogatory, RFP, RFA, Interview, … |
| Other Discovery | Service Date / Response Date | Date (fuzzy) | Service/response tracking |
| Other Discovery | Response Received | Check box | Response flag |
| Demonstrative Evidence | Type+ | List+ | Blow-up, chart, model, video, … |
| Demonstrative Evidence | Production Status+ | List+ | Production progress |
| Demonstrative Evidence | Estimated Cost | Text (35) | Cost estimate |
| Demonstrative Evidence | For Use By | Description (10k) | Who will use it |
| Demonstrative Evidence | Mission Statement | Description (10k) | Intended persuasive impact |
| Demonstrative Evidence | Trial Ex. # | Text (35) | Exhibit number |
| Other Objects | *(no unique pre-built fields documented)* | — | — |

### 3.3 Issues spreadsheet

Purpose: hierarchical issue outline (claims/counterclaims/arguments). **Unlimited depth**; auto outline numbering **1, 1.1, 1.1.1 — hard-coded, not customizable**. Promote/demote/move via arrow buttons; new issues can also be added from the Issue Linking pane [1][11]. Link counts **roll up: a link to a child issue counts on every ancestor** [1].

| Spreadsheet | Field | Type | Purpose |
|---|---|---|---|
| Issues | Full Name | Text (255) | Issue name |
| Issues | Short Name | Text (30, single word) | Auto-generated link token |
| Issues | Description | Description (10k) | Explanation |
| Issues | Burden of Proof+ | List+ | e.g., preponderance |
| Issues | Jury Instruction | Description (10k) | Proposed/actual instruction text |
| Issues | Legal Flag | Check box | Legal vs. factual issue |
| Issues | Subject of MSJ Flag | Selection list | Candidate for summary-judgment motion |
| Issues | Key (v14: "Important") | Check box | Marks issues surfaced in Fact Dashboard/assessment tools [1][6] |
| Issues | Eval by [author initials] | Evaluation (Weight) | Per-user (evaluation fields addable on Issues) [1] |
| Issues | Related Files | File links (read-only) | Attachments |
| Issues | # Facts / # Key Facts / # Undisputed Facts / # Prospective Facts | # | Linked-fact metrics |
| Issues | # Facts Disputed by Opposition / # Facts Disputed by Us | # | Dispute metrics |
| Issues | # Objects / # Persons / # Documents / # Demonstrative Evidence | # | Linked-object metrics |
| Issues | # Questions / # Open Questions | # | Linked questions |
| Issues | # Authorities / # Extracts | # | Linked research |
| Issues | Creation & Last Update Author/Scribe/Time Stamp | Stamp | Attribution |

### 3.4 Questions spreadsheet

Purpose: open questions + task management (assignments, due dates, depo prep) [7][1].

| Spreadsheet | Field | Type | Purpose |
|---|---|---|---|
| Questions | Question Text | Description (10k) | The question; short-name aware (mentions create links) |
| Questions | Assigned To | Staff list | Case user responsible |
| Questions | Due Date | Date (Date Stamper) | Deadline |
| Questions | Answer | Description (10k) | The answer |
| Questions | Answer Status | List (Unaddressed → In Progress → Answered) | Workflow state; default Unaddressed |
| Questions | Answered On | Stamp | Auto-set when Answer Status becomes Answered |
| Questions | Criticality | Evaluation (Criticality scale, e.g. "A - Extremely Critical") | Ships by default on Questions |
| Questions | Category+ | List+ | Fact/object/issue or user-defined category |
| Questions | Question For | Description (10k) | Witnesses/persons to ask (short names) |
| Questions | Research Notes | Description (10k) | Assignee's working notes |
| Questions | Other Staff Thoughts | Description (10k) | Notes from non-assignees |
| Questions | Linked Issues | Link field | Issue links |
| Questions | Linked Elements | Read-only | Shows the fact/object/issue the question is about + "Objects Mentioned" from short names in Question Text |
| Questions | Related Files | File links (read-only) | Attachments (a document can be attached to a question) |
| Questions | # fields | # | (per field listing: link counts; guide details not exhaustive) |
| Questions | Creation & Last Update Author/Scribe/Time Stamp | Stamp | Attribution |

### 3.5 Research spreadsheets (three)

1. **Authorities** — one row per authority (case law, statute, regulation, ruling, article), organized by Type and Jurisdiction, linked to issues [12].
2. **Extracts from Authorities** — passages pulled from an authority; each belongs to one authority [12].
3. **Authorities and Extracts** — a **split-screen view** combining both: pick an authority on top, its extracts below [12].

Workflow: enter/import authorities first (from Lexis Advance or other sites — creating a link to the web page or an attached PDF), then capture extracts [12][1]. Shepard's Signals for cited research surface in the Fact Dashboard [1].

**Authorities fields** [1]:

| Spreadsheet | Field | Type | Purpose |
|---|---|---|---|
| Authorities | Name | Text (255) | Your name for the authority; the key used to attach extracts |
| Authorities | Citation | Description (10k) | Citation(s) |
| Authorities | Jurisdiction+ | List+ | Court/jurisdiction (N/A for statutes) |
| Authorities | Type+ | List+ | Case law, statute, etc. |
| Authorities | Date Verified | Date (fuzzy, Date Stamper) | Last cite-check date |
| Authorities | Description | Description (10k) | What the authority stands for |
| Authorities | Notes | Description (10k) | Comments |
| Authorities | Linked Issues | Link field | Issue links |
| Authorities | Linked File | File reference | Attached PDF / web link |
| Authorities | Related Files | File links (read-only) | Extra attachments |
| Authorities | Criticality | Evaluation (Criticality scale) | Importance (e.g., "A - Extremely Critical") |
| Authorities | # Authority Extracts | # | Extracts under this authority |
| Authorities | # Issues / # Questions / # Open Questions | # | Link counts |
| Authorities | Creation & Last Update Author/Scribe/Time Stamp | Stamp | Attribution |

**Extracts from Authorities fields** [1]:

| Spreadsheet | Field | Type | Purpose |
|---|---|---|---|
| Extracts | Authority Name | List (pick existing or "New Authority") | Parent authority |
| Extracts | Extract Text | Description (10k) | The passage (auto-filled when sent from a research site) |
| Extracts | Description | Description (10k) | Summary/relevance |
| Extracts | Notes | Description (10k) | Comments |
| Extracts | Order | Numeric (auto-assigned, editable) | Display order of extracts within their authority |
| Extracts | Linked Issues | Link field | Issue links (breaking = remove short name or uncheck in pane) |
| Extracts | Linked File | File reference | Attached source |
| Extracts | Related Files | # of related files (read-only) | Attachments count |
| Extracts | Eval by [author initials] | Evaluation (Weight: e.g., "For Us", "Heavily Against Us") | Per-user weighing |
| Extracts | Criticality | Evaluation (Criticality scale) | Importance |
| Extracts | # Issues / # Questions / # Open Questions | # | Link counts |
| Extracts | Creation & Last Update Author/Scribe/Time Stamp | Stamp | Attribution |

---

## 4. Short names and automatic linking

### 4.1 Generation rules (automatic, from Full Name) [13][1]

- **Persons**: last name + first initial — "Philip Hawkins" → `HawkinsP`. Titles, middle initials, and suffixes (Jr., Sr., II) are dropped.
- **Organizations**: "The"/"Inc." removed; ≤2 words → concatenated into one word (trimmed to 30 chars); ≥3 words → initials/acronym ("Anstar Biotech Industries" → `ABI`).
- **Documents**: default = value of **Bates - Begin**; if no Bates number, derived from Full Name (≤30 chars).
- **Other objects** (proceedings, pleadings, etc.): derived from Full Name with the same word removals (e.g., "Deposition of Linda Collins" → `DepositionOfLindaCollins`, user-editable to `DepoCollins`).
- **Issues**: single-word short name auto-created from Full Name.
- General constraints: **unique within the case; max 30 characters; no spaces or punctuation** (hyphens count as characters; brackets break recognition); "The", spaces, commas stripped; each remaining word capitalized (CamelCase); matching is case-insensitive.

### 4.2 Recognition & linking behavior [13][14][1]

- Typing a short name in any **description field** (chain-link icon: Fact Text, Source(s), Role in Case, Question Text, Extract Text, etc.) creates a live link to the object record; while editing, links render as blue dashed-underlined short names; on leaving the cell the display can revert to full names (configurable "short name display" per user).
- Links power the **# fields**, filtering ("all facts mentioning CollinsL"), and reports.
- **Link Assistant** (autocomplete): in every description field, keystrokes are matched against existing short names; a popup suggests completions; **Ctrl+Space** opens it manually; right-click lists all short names; sensitivity (minimum typed characters) and enable/disable per objects/issues configurable at File > Options > Spreadsheet [14].
- **Add Object on the fly**: highlight an unrecognized name in text, right-click > Add Object; set Object Type/Full/Short Name; only Full+Short are created (fill in details later) [1].
- **Rename**: short names are user-editable at any time; **changing a short name does not break existing links** (links survive renames) [13].
- **Merge short names** utility: combine duplicate objects into one [13-adjacent help "Merging short names"].
- **Delete**: deleting an object removes it everywhere; text shows "deleted object" and all its links are destroyed (recovery only via backup or manual find/replace) [13].
- **Short Name Assistant** (Case Tools): batch utility run **after bulk imports**; scans description fields for short-name text that isn't yet linked and sets the links. It does **not** link full names — full names must be find/replaced to short names first [15].
- **Object Recognition for Fact Entry** (v13+; "Analyze and Link" style batch recognition): when sending a fact from PDFs/Word, an optional scan detects candidate **Persons, Organizations, Places** in the selected text, color-codes them (yellow/green/pink), suggests matches to existing objects, and lets the user accept/re-type/reject each or manually mark new spans; v14 added removing individual recognized entities [1].
- **Search Link Assistant** (v10.1+): full-text queries automatically expand to matching object/issue names so searches find records linked via short names; can be disabled at File > Options > Searching [1].

---

## 5. Issue linking

- **Issue Linking pane** (Home ribbon, available on Facts, Objects, Questions, Research spreadsheets): checkbox list of the issue outline beside the spreadsheet; check/uncheck to link/unlink the selected record; Move to Next/Prior buttons walk records; "Add a new Issue" creates issues inline [1].
- **Typing issue short names** directly into a Linked Issues field links too ("just keep typing issue short names") [1].
- **Bulk Issue Linker** (Case Tools): links **all records in the current (filtered) spreadsheet view** to one or more chosen issues at once; guide recommends a backup first (no undo) [1].
- **Issue Linker pane in Send To CaseMap**: link content to issues at import time [1].
- **Roll-up counting**: child-issue links count for parents; filters "Linked to Issues" optionally include sub-issues [1].
- **Breaking links**: uncheck in the Issue Linking pane (issue links) or delete the short name from the text field (object links); permanent, no undo [1].

---

## 6. Search

- **Automatic case index**: built/updated on import; OCR and indexing run as background processes with status icons in the status bar. Index covers **spreadsheet fields, linked files' text, and annotation notes**; noise words (and, but, is, if, the) excluded [1].
- **Basic search**: single Search bar (Case Shortcuts pane); results in a **Search Results navigation pane** (Search field, **Narrow Results** checkboxes: Spreadsheet Field Hits / Linked File Text Hits / Annotation Note Hits, **Results** per-spreadsheet hit counts, **Resources** = 3 search reports) plus a results spreadsheet capped at **20,000 records displayed** per spreadsheet [1].
- **Full Text Search dialog**: bigger query box, Link Assistant enabled inside queries, **Terms tab + Spreadsheets tab** (restrict which spreadsheets are searched), recent-searches list [1].
- **Operators** (searching is case-insensitive) [1]:
  - Boolean: `AND`, `OR`, `AND NOT`.
  - Linked-file-only scope: `"//text" CONTAINS term` (or `"//text" :: term`).
  - Word-level: `BEFORE`, `BEFOREn`, `NEAR`n, `LIKE` (thesaurus synonyms), `#word` (phonetic), `word~` (stemming).
  - Field-level: `"Field Name" CONTAINS value` or `"Field Name" :: value` (field name quoted; not combinable with NEAR/BEFORE; matches the field across all spreadsheets sharing it).
  - Character wildcards: `?` single char, `*` multi-char.
  - Numeric: `<`, `>`, `<=`, `>=`, `=`, `<x and >x`, `10~~20` range, `10 TO 20`.
  - Dates: `"date(nov 11 2005)"` syntax in any format; ranges `"Date & Time" CONTAINS "date(01/01/2003 TO 01/01/2006)"`; date fields indexed both as dates and as their component numbers; times not indexed; TBD/NA indexed literally; check boxes indexed as Yes/No; hyphenated words indexed with and without hyphens.
  - Precedence: LIKE → numeric → implied BEFORE1 (phrases) → NOT → CONTAINS → OR → BEFORE/NEAR → AND; parentheses override.
- **SmartAssist** (v12.1+): natural-language assistant in the title bar; searches CaseMap tasks/features ("print PDF") and can direct searches at LexisNexis research [1][24].
- **Search reports** (Resources pane): Search ReportBook; Linked File Text Hits report; Review Linked File Hits report (latter two require the DocManager add-on) [1].
- Search results can be tagged, filtered further, or sent to a ReportBook [1].

---

## 7. Evaluation & analysis features

### 7.1 Flags and statuses
- **Key** check box on Facts, Objects, Issues ("Important" in v14 Dashboard vocabulary) [1].
- **Material** (Yes/No/Unsure) on Facts [10].
- **Status+** on Facts (5 defaults, extensible) [10][1].
- Object-side workflow statuses: Privilege, Review Status, Reviewed By, Source of Doc on Documents; Deposition Status, At Trial, Calling Party on Persons; etc. (§3.2).
- "**Winning fact**" (Fact Dashboard definition): substantiated + material + undisputed [1].

### 7.2 Per-user Evaluation fields
- Type "Evaluation": fixed symbol scales; displayed as symbol columns; usable on **Facts, All Objects, Issues, Research** (user-added, named e.g. "Eval by GK") and **Questions** (default **Criticality** field). **Not addable on object subtype spreadsheets** [1].
- **Ownership**: only the creating author (or a scribe signed in as them) can set values in their evaluation field; everyone can *see* all evaluation columns [1].
- **Scales**: Questions/Research Criticality scale — sample documented value "**A - Extremely Critical**"; custom Evaluation fields use the **Weight** scale — sample documented values "**For Us**", "**Heavily Against Us**" [1][4]. `UNVERIFIED`: the complete value lists (shown only as screenshots in the docs); by strong implication the Weight scale is a 5-ish step For-Us↔Against-Us ladder and Criticality an A/B/C… ladder.
- **Evaluation Comparison** tool (Records menu): pick evaluation fields A and B → matrix; green cells = agreement, red = divergence; hover for counts; double-click a cell for the underlying records; optional "Apply Filter" to compare only filtered records. Works identically on facts, objects, issues, questions [1].
- Evaluation fields are sortable, filterable, taggable [1].

### 7.3 Fact Cards (v14)
Card-based Facts view (Home > Fact Cards): vertical chronology of cards (same-date facts on one row, undated at bottom); **Issues tab** and **Evaluations tab**; filter by issue/evaluation/unassigned/unevaluated; assign by drag-and-drop (single issue) or click-to-buttons mode (multi-issue checkboxes, evaluation radio buttons); card shows date, evaluation status, expandable text, and a detail button [1].

### 7.4 Fact Dashboard (v14)
Home > Fact Dashboard: donut + bar charts of fact counts per **Important** issue segmented by evaluation values (switchable between staff members' evaluation fields); bottom statistics: WINNING ISSUES (Shepard's Signal color counts across cited research), WINNING FACTS (winning/total), TOTAL DOCUMENTS, TOTAL PEOPLE, TOTAL QUESTIONS; also used to gauge recent activity [1].

### 7.5 Sorting
- Per-user, persistent per spreadsheet; independent of filters/tags.
- Single-field ascending/descending via right-click; **Advanced Sort = up to 3 levels**, with numbered badges in headers.
- Sortable: Date & Time, check box, evaluation, list, numeric, text. **Not sortable**: description fields (Fact Text, Source(s), Question Text…), Linked Issues, Linked Elements, # fields [1].

### 7.6 Filtering
- Records failing the filter are hidden (not deleted); a **Filter status bar** shows criteria + count with Cancel/Save buttons.
- **Instant filter**: right-click a value/selection → Filter by Selection (keyword or field value); stackable to **37 levels**; root words match derivatives.
- **Guided filters** (Sort & Filter menu, same options on every spreadsheet): Linked to People/Documents/etc. (pick object), Linked to Issues (pick issue; optional sub-issues), Containing Text (all description fields or one chosen field), Added in the last Day/Week/Month/Three Months, My Saved Filters, Cancel/Save Filter, Advanced Filter.
- **Combining Two Filters** dialog: AND/OR with a Venn-diagram preview whenever a second filter is applied.
- **Advanced Filter pane**: build multi-level filters on **any field including hidden ones**; special filter areas **"What's New"** (since-date + include-updated) and **"All <spreadsheet> Description Fields"**; per-criterion editing with relational operators (=, ≠, ≥, ≤ Date operators like Dated =/</>=, To Be Determined); buttons Filter, **Tag**, Edit, Cancel, Cancel Tag, Save Filter; saved-filters sub-pane (rename/delete/rerun).
- **Saved filters**: per-user, per-spreadsheet ("My Saved Filters"); pre-built filters ship per spreadsheet; rerunning a saved filter cancels the current one [1].

### 7.7 Tagging
- Tag = mark records matching criteria with a **red/maroon tag icon** while keeping all records visible; per-user; persists until canceled or case close; tag via right-click "Tag by Selection" or Advanced Filter pane Tag button; tags print in reports unless canceled; CaseWide shows tagged vs. untagged as stacked bars [1].

### 7.8 Views, detail dialogs, split screens
- **Spreadsheet views**: named field layouts (visible fields, order, sort). Define/clone/rename/delete via View > Current View > Define Views; per-user; **sharable to other staff (v14)**; views double as report layouts (WYSIWYG); reusable across cases via case templates or report import [1].
- **Detail dialog** (Home > Detail): one record's full field set as rows with expandable bars per category (Trait / Evaluation / # Link Summary / Update History); editable; record-to-record navigation arrows; used to reach subtype fields from All Objects [1].
- **List dialogs**: read-only field-column lists opened by double-clicking any **#** cell (or CaseWide bar / Evaluation Comparison cell); customizable columns; printable and exportable [1].
- **Split-screen**: the **Authorities and Extracts** research spreadsheet is an explicit split-screen master/detail view [12]. DocManager can be **docked** inside the spreadsheet window for side-by-side record+document review [1].
- **CaseWide fact timeline**: bar-graph strip over the Facts spreadsheet (View > CaseWide); Year/Month/Day zoom; double-click bars to zoom/open the fact list for a date; respects filters and shows tag split; fuzzy-date sidebar graph; gridlines/average line/custom date range [1].
- **Show all facts linked to a set of objects** (Case Tools > Analyze > Facts Linked to Selected Objects): from any filtered object view, produces a Fact List of every fact linked through the chosen link fields (e.g., chronology of facts sourced from documents authored by X) [1].
- **Use history / activity**: File > Case Properties > Use History (per-session log, CSV export); "What's New in the Last 14 Days" pre-built ReportBook [1].

---

## 8. Data entry aids

- **Auto-save on cell exit**; Insert key or New Record button adds records; "Revert" removes the last-entered record; Delete Record removes with link-cascade warnings; **Delete All Records in View** bulk-deletes the filtered set (Case Tools > Update Records) [1].
- **Typing into an occupied cell appends after the last period** rather than overwriting; simultaneous-edit conflicts produce an error message [1].
- **Date Stamper** (see §3.1 spec).
- **Auto Number Records** (Case Tools > Update Records): sequentially numbers records in the current (filtered) view into a chosen text field — parameters: start number, increment, total digits (min 5), optional prefix; overwrites destination values; no undo [1].
- **Bulk Field Copy** (Case Tools > Update Records): copies one field's values into another field for all records in view (exclusive open required) [1].
- **Bulk Field Update**: writes a specified value into a field for all records in view, with update modes (set value / insert / append / replace text); exclusive open; no undo [1].
- **Change Linked Field Values** — the guide's "Changing field values" topic covers editing list-field value sets via Field Properties (add/delete values; converting open↔fixed); global data corrections are done with Find/Replace and the bulk utilities above [1]. `UNVERIFIED`: no tool literally named "Change Linked Field Values" was found in v14 docs.
- **Find and Replace**: per-field find/replace with Case Sensitive and Whole Words Only options [1].
- **Copy/paste**: dedicated copy/paste of data and whole records (Editing chapter); copying spreadsheet views; case copy/move [1].
- **Spelling tools**: on-demand spell check (one text/description field at a time; skips short names), Live Spell Check (red wavy underline; in notes), AutoCorrect + Dual-Initial-Cap correction, dictionaries: standard English + **legal (on by default)** + medical (optional) + custom/addable dictionaries (Addictive Software format) [1].
- **Insert Symbol** support for special characters [1].
- **Case Jumpstart Wizard**: on new-case creation (and rerunnable from the Jumpstart Guide), pages for categorized parties (judge, opposing counsel, clients, etc.); Type + Party entries; populates All Objects + subtype spreadsheets; no duplicate checking [1].
- **Intake Interview Jumpstart Form**: a hard-coded-table **Microsoft Word** form (customizable text/branding but tables immutable except row add/remove) emailed to clients via an Outlook wizard; on return, the Intake Interview Wizard imports it, populating **All Objects (+ sub-levels) and Facts** with auto-linking; **max five forms per case**; best practice: find/replace full names → short names in description columns before import (name columns are converted automatically); the import auto-generates a review ReportBook [1].
- **Case templates**: create template from an existing case (optionally clearing selected record types); templates carry issues, questions, research, staff, custom fields, views, reports; new cases can be created from template; default template ships in the New Case Wizard [1].

---

## 9. Reporting from core CaseMap

- **WYSIWYG principle**: the current spreadsheet view (fields, order, filter, sort, tags, row heights) *is* the report; Print/Print Preview from any spreadsheet [1].
- **Outputs**: paper; **PDF** (with optional **embedded linked documents** — paperclips in the PDF open the files); **Microsoft Word**; **Corel WordPerfect**; **HTML** ("Web Pages" with nav bar; Zip; Zip-and-email); **Microsoft Excel** (Send Current View To); **LexisNexis TimeMap** (facts/documents/events → timeline) [1].
- **Print options**: default title pages (customizable content/branding), page setup incl. "shrink field widths to fit one page wide", repeated fields on overflow pages, data-overflow asterisk convention, field wrapping, fonts, row heights, tag icons print unless canceled, hide-documents option, **Batch Print** of linked documents [1].
- **Four pre-built report wizards** (Reports ribbon; output to Word/WordPerfect/HTML; settings persist per user) [1]:
  1. **Privilege Log** — pick privilege types (Atty Work Product, Atty-Client, …); choose/customize document fields; up-to-3-level sort; outputs a Word table. Also reachable via DocPreviewer.
  2. **By Issue Report** — any spreadsheet except Issues; per-issue sections listing linked records; choose issues, extra fields, current-view vs. selected fields.
  3. **By Object Report** — pre-sets: Facts by Document, Facts by Person, Facts by Proceeding, Documents by Person, or Custom (any object spreadsheet, with/without links); grouped tables.
  4. **Summary Judgment Report** — select issues; **By Status filter** (default Undisputed) and **Material filter**; table or list arrangement; produces motion-ready statements of undisputed material facts (also usable for Statements of Disputed Material Facts / Opposition memoranda).
- **Filtered reports**, **emailing a report of questions** (e.g., per assignee), search-result reports, and **ReportBooks** (title page + TOC + intro + multiple spreadsheet reports; pre-built set incl. "What's New in the Last 14 Days"; custom ReportBooks; export/import of `.cmrbk` definition files) — ReportBooks are covered in depth by the ecosystem researcher [1].

---

## 10. Import / export & interchange (core desktop)

**Import** [1]:
- **Import Records from a Text File** wizard: CSV/tab/semicolon/other-delimited (from Word tables or Excel saved as text); first-row-headers option; preview; choose destination spreadsheet (incl. object subtype); **field mapping UI**; error log; recommends backup + exclusive access; short names should be substituted in the source first.
- **Import Linked Files Wizard**: bulk-attach network files, creating one record per file in Documents (or another object spreadsheet) with optional **metadata→field mapping**; triggers OCR/indexing.
- **Intake Interview Form** import (§8).
- **Import Issues from NoteMap**: paste/import a NoteMap outline into the Issues spreadsheet.
- **Send to CaseMap** (basics; ecosystem researcher covers depth): right-click/ribbon utilities in Outlook, Word, Acrobat/Reader, TextMap, TimeMap, Concordance, lexis.com/Lexis Advance, etc.; sends selected text as a **Fact** (filling Source Quote + Source(s) and creating/linking the source **Document** record), sends documents/emails as object records, sends authorities/extracts to Research (incl. `.cmdocpkg` CaseMap Document Package deliveries from Lexis Advance); per-send **Issue Linker** and **Object Recognition**; bulk-send variants for review platforms (Concordance, Relativity, Summation, iManage/Worksite, Worldox, etc. — some needing paid plug-ins); field-mapping files saved as `.cmbulkmap`.
- **Import reports** (saved spreadsheet-view/custom-field definitions) from another case.

**Export** [1]:
- File > Export of the current (filtered) view; also export from any List dialog.
- Formats: **`.CPF` CaseMap Portable Format** (re-importable into another CaseMap case), **`.CSV`**, delimited text (comma/tab `.txt`), non-delimited text, **HTML**, plus Send-Current-View-To Word / WordPerfect / Excel / TimeMap / Sanction / NoteMap. ReportBook definitions as `.cmrbk` (v5.0+ compatible).
- Limitations: text exports drop tag icons; check boxes and evaluation values export as text, not symbols; no images.

**Linked files / viewers** [1]:
- Each object/question/research record's **Linked File** stores a file path + assigned viewer. DocManager (subscription add-on since v10) is the near-native embedded viewer (annotate, redact, Bates-stamp display, coding data, search hits, create facts/extracts from annotations); without it, files open in registered native applications via a **File Viewers** registry (default viewer Microsoft Word; DDE/ActiveX/command-line launch supported; ~40 supported apps incl. Acrobat, Concordance, TextMap, TrialDirector, Excel, WordPerfect, Sanction).

---

## 11. Multi-user attribution model

- Every record carries six stamps: **Creation Author, Creation Scribe, Creation Time Stamp, Last Update Author, Last Update Scribe, Last Update Time Stamp** (short names of staff). If an author enters their own data, author = scribe [1].
- Evaluation columns are per-author writable (see §7.2); field security is per-user revocable (§2); sorting/filtering/tagging/views/saved filters are all per-user state [1].
- Use History log per session (§2). "Reviewing use history" + What's-New filters/ReportBook = activity monitoring [1].

---

## 12. Known gaps / conflicts

- `UNVERIFIED`: exact full value lists of the **Weight** and **Criticality** evaluation scales (docs show them only in screenshots; documented samples: "For Us", "Heavily Against Us"; "A - Extremely Critical").
- `UNVERIFIED`: existence of any desktop release after 14.1 (Aug 2019); "14.4" could not be substantiated anywhere.
- `UNVERIFIED`: exact CaseMap 13 GA date (~2017) and CaseMap 10 GA date (announced Feb 2012; possibly late 2011 availability).
- `UNVERIFIED`: historical perpetual-license pricing; current pricing is quote-only (ITQlick figures are estimates).
- `UNVERIFIED`: whether **Privilege Notes**/**Attorney Notes** on Facts and **Attachments/Source of Doc/Review Status/Reviewed By** on Documents are pre-built hidden fields versus fields present in the Hawkins example/DocPreviewer-installed cases — they are referenced as standard analysis fields in the official guide [1] but absent from the field-listing tables.
- Naming conflict between sources: the object subtype is labeled **"Physical Evidence"** in field-listing headers but **"Other Physical Evidence"** in the spreadsheet-management topics of the same v14 guide; the shipping spreadsheet name is "Other Physical Evidence" [1].
- Wikipedia's claim that CaseMap launched as a Microsoft Access application by "a Florida attorney" [30] conflicts with LLRX/TopLaw (litigation consultants Wiss & Krehel) [19][20]; the consultant account is better sourced. The Access-based storage itself is confirmed by LexisNexis help [8].

---

## Sources

Primary (LexisNexis official):
- [1] CaseMap 14 User Guide (PDF, 709 pp., Jan 14 2019) — https://www.lexisnexis.com/Casemapsuitesupport/cm_docs/cm14/CaseMap_User_Guide.pdf
- [2] CaseMap 10 help root — https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm10ac_content.htm
- [3] About spreadsheets (cm10) — https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm_spreadsheets_about.htm
- [4] About spreadsheet fields (cm10) — https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm_fields_about.htm
- [5] Objects spreadsheet field list (cm14) — https://www.lexisnexis.com/Casemapsuitesupport/cm/cm14/cm_field_listing_objects.htm
- [6] Issues spreadsheet field list (cm14) — https://www.lexisnexis.com/Casemapsuitesupport/cm/cm14/cm_field_listing_issues.htm
- [7] Questions spreadsheet field list (cm14) — https://www.lexisnexis.com/Casemapsuitesupport/cm/cm14/cm_field_listing_questions.htm ; Facts field list — https://www.lexisnexis.com/Casemapsuitesupport/cm/cm14/cm_field_listing_facts.htm
- [8] Converting local cases (cm13) — https://www.lexisnexis.com/Casemapsuitesupport/cm/cm13/cm_case_files_convert.htm
- [9] Setting the date and time for facts (cm10) — https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm_date_time_set.htm
- [10] Analyzing and linking facts (cm10) — https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm_analyze_link_facts.htm
- [11] About issues (cm14) — https://www.lexisnexis.com/Casemapsuitesupport/cm/cm14/cm_issues_about.htm ; Creating outlines — https://www.lexisnexis.com/Casemapsuitesupport/cm/cm14/cm_outlines_creating.htm
- [12] About research (cm14) — https://www.lexisnexis.com/Casemapsuitesupport/cm/cm14/cm_research_about.htm
- [13] About short names (cm10) — https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm_short_names_about.htm ; Changing short names — https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm_short_names_change.htm ; Merging short names — https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm_short_names_merge.htm
- [14] Using the Link Assistant (cm13) — https://www.lexisnexis.com/Casemapsuitesupport/cm/cm13/cm_link_assistant_use.htm
- [15] Using the Short Name Assistant (cm13) — https://www.lexisnexis.com/Casemapsuitesupport/cm/cm13/cm_short_name_assistant_use.htm
- [16] CaseMap 13.0 Release Notes — http://help.lexisnexis.com/litigation/ac/cm_docs/cm13/CaseMap_13.0_Release_Notes.pdf
- [17] CaseMap 14 Release Notes overview — https://www.lexisnexis.com/Casemapsuitesupport/cm_docs/cm14/Release_Notes/Overview.htm ; What's New (cm14) — https://www.lexisnexis.com/Casemapsuitesupport/cm/cm14/cm_whats_new.htm
- [25] Evaluation fields (cm14) — https://www.lexisnexis.com/Casemapsuitesupport/cm/cm14/cm_evaluation_tools_about.htm ; (cm10) — https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm_evaluation_tools_about.htm
- [26] CaseMap+ AI product page — https://www.lexisnexis.com/en-us/products/casemap.page

Secondary:
- [18] "At Long Last, CaseMap Moves to the Cloud", LawSites (Feb 2022) — https://www.lawnext.com/2022/02/at-long-last-casemap-moves-to-the-cloud.html
- [19] TopLaw tribute to Greg Krehel / CaseSoft history — https://www.toplaw.news/blog/2007/12/a-tribute-to-gr.html ; Legaltech Hub CaseMap+ AI vendor page — https://www.legaltechnologyhub.com/vendors/casemap-ai-by-lexisnexis/
- [20] "CaseMap at 4", LLRX (2002) — https://www.llrx.com/2002/08/features-casemap-at-4-the-best-litigation-software-gets-even-better/
- [21] "LexisNexis Introduces CaseMap 10…", Legal IT Professionals (Feb 2012) — https://www.legalitprofessionals.com/global-news/3970-lexisnexis-introduces-casemap-10-with-full-text-search-and-bulk-importing
- [22] "LexisNexis Rolls Out CaseMap 11…", PRWeb (Jan 2015) — http://www.prweb.com/releases/lexisnexis/casemap-11/prweb12430495.htm
- [23] "LexisNexis CaseMap 12 Delivers…", press release (Sep 2015) — https://www.streetinsider.com/Press+Releases/LexisNexis+CaseMap+12+Delivers+Expanded+Document+Review+and+Production+Capabilities+for+Small+Cases/10927778.html
- [24] "5 Things to Know About the New CaseMap Version 12.1", Business of Law Blog (Mar 2016) — https://businessoflawblog.com/2016/03/casemap-12-1/
- [27] CaseMap file extensions — https://www.file-extensions.org/casemap-file-extensions
- [28] .cm13 file extension — https://www.pcmatic.com/company/libraries/fileextension/detail.asp?ext=cm13.html
- [29] CaseMap pricing estimates, ITQlick — https://www.itqlick.com/casemap/pricing
- [30] Wikipedia: CaseMap — https://en.wikipedia.org/wiki/CaseMap
- [31] "LexisNexis Unveils CaseMap AI" (Mar 2025 press coverage) — https://markets.financialcontent.com/ms.intelvalue/article/gnwcq-2025-3-4-lexisnexis-unveils-casemap-ai-transforming-litigation-case-management-and-analysis-with-ai-powered-solutions
