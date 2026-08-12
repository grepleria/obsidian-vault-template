# LexisNexis CaseMap Ecosystem — Research Findings

Research date: 2026-08-11. Scope: the companion applications, server components, reporting engine, and integrations surrounding the core CaseMap desktop application (core CaseMap spreadsheets/fields covered by a separate researcher).

---

## 0. Ecosystem at a glance

- **Origin**: CaseMap launched 1998 as a Microsoft Access application built by CaseSoft (founded by a Florida attorney); acquired by LexisNexis (2004-era); grew into the "CaseMap Suite" [62].
- **The classic suite (desktop, Windows-only)**: CaseMap (fact/issue/document analysis), **TimeMap** (timeline graphing), **TextMap** (transcript management), **NoteMap** (outlining), **DepPrep** (witness preparation, a LexisNexis CourtLink product), plus **Sanction** (trial presentation, acquired 2012) and **Concordance** (document review, sold off 2018) [5][48][50][62][66].
- **Server tier**: **CaseMap Server + CaseMap Admin Console** put CaseMap and TextMap cases into Microsoft SQL Server with role-based multi-user administration [28][29].
- **Add-ons**: **DocPreviewer** (Acrobat add-in; Bates stamping, email-to-PDF, Send-to-CaseMap from PDFs) and **DocManager** (near-native viewer, sold separately) [24][25].
- **Current state (2025-2026)**: Development moved to **CaseMap Cloud** (launched Feb 1, 2022), rebranded **CaseMap+ AI** (March 4, 2025), which folds TextMap and TimeMap functionality into one cloud platform. Classic desktop versions are on legacy support with no announced hard end-of-life date [4][23][57][58][60].

---

## 1. TimeMap (litigation timeline/chronology visualization)

**What it is**: "A timeline graphic tool that helps you transform case facts into high quality visual timelines in seconds," used for hearings, trials, client meetings, depositions [7]. Latest desktop version: **TimeMap 6** (downloads still offered for TimeMap 3–6) [56].

**Timeline building blocks** (4 structural elements) [7]:
- **Fact boxes** — "flags that denote the events in your chronology"; each connects by a drop-line to the time scale. Adding a fact box opens a New Fact dialog for date + fact text [7][8].
- **Text boxes** — "labels used for titles and legends" (titles, labels, legends — not tied to the time scale) [7].
- **Pictures** — inserted images/graphics to boost impact [7].
- **Time scale** — auto-generated from fact box dates; begin/end dates can be set independently of fact dates [7] (tm_time_scale_dates_changing.htm).

**Date handling (fuzzy/partial dates)** [8]:
- Formats: complete dates ("8/1/00"), dates with times ("8/1/00 5:25 p.m."), partial dates with question marks ("8/??/00 5:?? p.m."), year- or month-only entries ("99", "3/99"), and date/time ranges ("8/1/00 5:15 p.m. to 8/1/00 5:19 p.m.").
- **Date status symbols**: `~` Around, `<` Before, `=<` On or Before, `=` On, `=>` On or After, `>` After; same symbols apply to times. Auto-Arrange stacking takes date status into account.
- Date ranges mark both begin and end dates on the scale by default; a "Draw Date Range" checkbox in Fact Box Properties can limit to the begin date.
- **Custom date text**: you can replace the displayed date with text like "Mid-September 2008" while the drop line still anchors to the actual date (tm_fact_date_text_customizing.htm).
- 12-hour or 24-hour (military) time displays; times down to the second [8].

**Import**: facts sent from CaseMap (see below); copy/paste facts from an Excel spreadsheet or .csv (first column = date data); Import button for text files; spell-check tools [7] (tm_using_spell_check.htm).

**Fact import from CaseMap** [2]:
- Whole filtered views: Reports menu > "Send Current View to" > LexisNexis TimeMap (SHIFT+CTRL+T).
- Single records: right-click > Send To > LexisNexis TimeMap > Current Record (CTRL+T).
- For Documents/Events spreadsheets the Date field must be visible; sub-object spreadsheets need a Date-type field added first.

**Styling/templates**: 30+ pre-built templates; customizable colors and fonts; over 30 preset templates claimed in marketing; page border/header/footer graphics; overlapping fact box management with Auto-Arrange [1][7] (tm_fact_boxes_managing_overlaps.htm).

**Export formats**:
- **Send to Microsoft PowerPoint**: auto-creates a title slide; separate slides per fact; options to fade/hide flags (including future flags), create hyperlinks to Windows files, page-break mode; requires PowerPoint installed; page border frame (header/footer graphics) is not sent [1][9].
- **Image export**: high-resolution .jpg, .gif, .bmp; vector .wmf/.emf (Windows metafile / enhanced metafile — .emf can be further edited in PowerPoint) [10].
- **PDF** generation and printing (including large-format "enlarged and mounted timelines" for presentation mode use) [1].

**Current status**: TimeMap 6 desktop remains downloadable and on legacy support; TimeMap was bundled into CaseMap Cloud (Feb 2022) and its successor timeline feature in CaseMap+ AI is web-based — facts move via a two-column card UI, and the modern timeline exports **SVG or PNG** [6][56][57]. UNVERIFIED: no official TimeMap desktop end-of-life date has been published.

---

## 2. TextMap (transcript management)

**What it is**: Transcript management software to "efficiently search, annotate, add notes, create summary reports or cull key transcript passages" from depositions/examinations; each imported transcript becomes a database; multi-user access when the case is on a shared network location [11]. Latest desktop version: **TextMap 9** (downloads offered for TextMap 2–9) [56].

**Import formats (TextMap 9)** [12]:
- `.txt` ASCII text (also Amicus and Summation flavors) — the most common route; preserves original page/line numbering
- `.ptf` LiveNote Portable Transcript File (with `.vid` for video)
- `.pcf` LiveNote Portable Case File
- `.lef` LiveNote Evidence Format (per court-reporting industry documentation of TextMap-supported formats)
- `.xmef` **TextMap Exhibit Package / "TextMap Evidence Format"** — searchable transcript + optionally linked exhibits and even synchronized deposition video
- `.xmptf` TextMap Portable Transcript File
- `.mdb` Sanction transcript databases; YesLaw CDs (.mdb + .vid); `.evp` Esquire Video Project [18]
- `.pdf` transcripts
- **RealLegal E-Transcript (.ptx)**: NOT directly imported — must be converted via RealLegal Legal Binder/Viewer first [12]
- Also: clipboard import, batch case imports via CaseViewNet, annotation imports from CSV (columns: Transcript Name, Page From, Line From, Page To, Line To, optional Notes and Issues), CaseMap issue-list import, opposing designations import [12] (xm_annotations_importing.htm, xm_issues_importing.htm)

**Exhibit linking**: **TextMap Exhibit Linker** — free companion tool "provided to court reporters, vendors, and law firm staff"; workflow: open transcript file, import linked exhibits, save as `.xmef`, email the package for import into TextMap. It builds a word index and lets the operator search exhibit references and hyperlink them by page/line [13].

**Annotations → CaseMap facts** [14][15]:
- Annotations record page/line span, notes, linked case issues, annotated text, author, timestamp.
- **Send to CaseMap** creates a fact (or research extract): "For each transcript passage sent to CaseMap, TextMap automatically creates a source that references the transcript and the page and line numbers of the selection." Annotated text + notes populate the Fact Text field (Facts spreadsheet) or Extract Text (research spreadsheets).
- The Annotations pane has a **Linked Fact Yes/No column** showing which annotations were already sent.
- **Auto Send to CaseMap** annotation mode for bulk fact-sending.

**Search**: full-text search across all transcripts in a case; **TextMap 7 (announced Feb 25, 2014) added full-text searching of transcript annotations and exhibits** [22 – press release]; automatic **word index** for every transcript (printable with reports) [16].

**Reports** [16][17]:
- Print single or multiple transcripts as **full-size, condensed, or note-taking** versions, with or without the word index.
- **Annotation Digest** ReportBooks (wizard-driven): annotation transcript text, notes, linked issues, linked files; selectable transcripts/groups, custom section order, option to include linked CaseMap facts.
- Reports print to paper or PDF; can cover transcripts only, annotations only, or both.

**Video**: plays synchronized deposition video ("cursor scrolling through the text in synch with the video"); needs video file (.mpeg/.wmv) + text + timecoding — TextMap does not synchronize video itself (court reporter/videographer service); create/edit video clips (adjust start/stop) and export clips; annotations become media clips when sent to Sanction [18][47].

**Export** [19]: single transcripts to `.ptf`, Amicus `.txt`, Page Image `.txt`, Summation `.txt`, Sanction `.mdb`, `.xmptf`; batch export via portable case format `.pcf` (all or selected transcripts).

**iPad app** (launched June 2013): review/annotate transcripts on iPad; import multiple transcripts with issues, annotations, linked exhibits via email attachment; edits emailed back and merged into the master case [20][21].

**Server option**: TextMap SQL cases hosted via CaseMap Server (TextMap v6.0+ client required); TextMap role permissions administered in the CaseMap Admin Console [28][29] (ac_role_permissions_textmap.htm).

**Current status**: No formal public sunset announcement found. TextMap became an integrated component of CaseMap Cloud on Feb 1, 2022 (previously a separate subscription) and its transcript functionality now lives in CaseMap+ AI (deposition summarization etc.); TextMap 9 desktop remains downloadable on legacy support [23][56][57]. UNVERIFIED: any specific TextMap end-of-support date.

---

## 3. CaseMap DocPreviewer / DocManager (PDF & document review)

**DocPreviewer** — CaseMap's add-in for Adobe Acrobat/Reader (CaseMap v8.0+) [24]:
- **Basic (free with CaseMap)**: import PDFs into cases; **Review PDFs workflow** — "review a set of linked PDFs in Adobe Acrobat or Reader without opening multiple documents and switching back and forth from CaseMap" via toolbar buttons that step through linked documents; send selected PDF text to create fact records; send whole PDFs as case records (specifying object type, full name, short name); edit document field data from within Acrobat; batch print linked PDFs; navigate from PDFs to linked CaseMap records.
- **Premium (subscription, 30-day free trial)**: **Bates stamping** ("Bates stamp a PDF file or a folder of PDFs using Acrobat" — the CaseMap Bates Stamp Utility opens each PDF and stamps each page) and **email-to-PDF conversion** ("Convert emails in selected Microsoft Outlook folders to PDF documents") [24][26].

**DocManager** — near-native viewer sold separately, introduced with CaseMap v10 [25]:
- "Review and annotate documents and images without having to open the source file in its native application" — no Acrobat required; 80+ file formats (PDF, Word, Excel, PowerPoint, JPEG, TIFF, PNG, GIF, plus CAD: AutoCAD, SolidWorks, MicroStation).
- Annotations with searchable notes, customizable colors, edit/delete, annotation history; **create a new fact or research extract record from an annotation via Send to CaseMap** [25][46].
- Batch printing with Bates stamp application (customizable prefix, starting number, digit count, font, stamp location) [25].
- No redaction capability documented [25].

**OCR handling**: CaseMap 14-era release notes discuss OCR of linked image files (a license-dependent DocManager/CaseMap feature); notably "CaseMap will not OCR a PDF that contains text, even if most of the PDF is an image" [27]. DocPreviewer itself relies on Acrobat for text extraction. UNVERIFIED: exact version in which built-in OCR arrived (appears in CaseMap 12–14 era release notes).

**Email workflow (related)**: "Send Email to CaseMap" from Outlook 2007/2010 ribbon into CaseMap v10+ — default field mappings between Outlook fields and CaseMap spreadsheet fields (editable; remembered per case; .cmbulkmap mapping files); emails saved as **.msg files** to a chosen folder and linked to new records (opened via paperclip in DocManager); Bulk Send with data preview; the older **Outlook Email Linker** import tool was deprecated in favor of the Import Linked Files Wizard [45].

---

## 4. CaseMap Server + CaseMap Admin Console (multi-user SQL deployment)

**What it is**: "A software product that provides secure, remote access to CaseMap and TextMap case databases over a Wide Area Network (WAN)" — clients work "just as if they were accessing them from a local drive or server — there is no learning curve" [28].

**Architecture** [28]:
- **CaseMap Server** — one per organization, reachable by all CaseMap/TextMap users; "server class software" needing a dedicated server. Clients are pointed at a URL ending in **CMServerClient.svc** (WCF web service) at install time [68].
- **CaseMap Admin SQL Server Database** — stores users, case files, database servers, preferences.
- **CaseMap Admin Console** — "the Windows user interface to the CaseMap Server" for user management and case registration.
- **Case file databases** — on any SQL Server inside the organization (proximity/network speed affect performance); CaseMap SQL case databases require **Microsoft SQL Server 2005 SP2 or higher** (v1.x era); server OS support included Windows Server 2003/2008 64-bit [28 + Installation guide search results].
- **Clients**: CaseMap v10.0+ and TextMap v6.0+ required to open SQL cases [28]. CaseMap/TextMap licenses are separate from CaseMap Server.
- SQL Server admin credentials need **dbowner** (internal operations) and **dbcreator** (create case databases) roles [31].

**Roles/permissions model** [29]:
- Users must be created in the Admin Console and assigned to a **role** and to one or more **SQL cases** before access.
- Authentication: **Windows Authentication** (users must pre-exist in Active Directory with matching spelling) or simple/application authentication.
- Custom roles with varying permissions for both admin types (e.g., some admins only "add and modify user accounts for a set of assigned SQL cases," others "create the SQL databases and SQL cases") and case-user types; admin-level menu options are hidden or inaccessible for restricted roles.
- Separate permission matrices exist for CaseMap rights and TextMap rights (ac_role_permissions_casemap.htm / ac_role_permissions_textmap.htm).

**Case migration & replication** [29][30][32][33]:
- Local (Access-format) CaseMap/TextMap cases can be **migrated** to SQL; case staff lists auto-map to CaseMap Server user accounts (ac_migrating_case_files_about.htm).
- **Replication/synchronization** "permits case staff to work in different local copies of a master case (local or SQL) that can be merged to create one updated version of the master case" — the traveling-user feature. Create Replica Wizard produces a replica (optionally with copies of linked documents) that can be saved locally, to the network, or emailed; on return it is **synchronized** with the master, with conflict review of competing edits [32][33].
- SQL replicas: permission-gated in the Admin Console; at least one user must be assigned to the SQL case; all assigned users are exported with the replica [30].

**Versions**: documentation exists for CaseMap Server 1.0/1.5/1.8/2.0/2.1/2.2/2.3/**2.4** (latest documented) [29][30][34]. UNVERIFIED: 2.4 as the final released version.

**Developer surface**: LexisNexis published "**Developing with CaseMap Server**" programming documentation (versions 2.0/2.1 PDFs; CMServerAD and CMServer service references) — a documented web-services API over the admin/case layer [34].

**Hosted option**: the whole CaseMap Suite was also delivered via **Amazon AppStream 2.0** streaming (release notes dated August 21, 2018; known issue: Outlook integration required Exchange + Outlook installed in the AWS environment) [61].

---

## 5. ReportBooks and the reporting engine

**Three report families in CaseMap** [37][38]:
1. **Standard reports** — printing any spreadsheet view ("what you get when you click Print").
2. **Wizard-driven pre-built reports** (4): **Privilege Log**, **By Issue Report**, **By Object Report**, **Summary Judgment** [37][38].
3. **ReportBooks** — "compilations of case analysis spreadsheets rolled together in a polished package that includes a title page, table of contents, introduction page, and spreadsheet reports" [38].

**ReportBook structure** [35]: unlimited reports per book; optional cover page, table of contents, confidentiality statement, introduction, report-specific title pages; title pages customizable with graphics/branding; reports are **saved layouts independent of spreadsheet views** (spreadsheet changes don't alter ReportBook formats); filtering to selected rows; column selection/order per report.

**Pre-built ReportBooks**: CaseMap ships **eight pre-built ReportBooks** "included for use in every case" [35]. Documented names/contents (from the CaseMap 5-era launch coverage + help):
- **Case Summary** — "customized cover sheet, a confidentiality statement, a table of contents, introduction, issue outline, cast of characters (persons), cast of characters (organizations), fact chronology, document index, list of open questions, research authorities and research authority extracts" [36].
- A summary of issues, cast of characters, facts and key documents [36].
- Key issues fact chronologies [36].
- Key players fact chronologies [36].
- Summary list of key players, facts and documents [36].
- **What's New in the Last 14 Days** — the "What's New" report for team/client status updates [36][35].
- Plus a **Search ReportBook** (built from search results; cm_reportbook_search_reportbook.htm) and the **Intake Interview Jumpstart** form auto-creates a ReportBook of imported intake information [35].
- UNVERIFIED: the exact canonical list of all eight menu names in CaseMap 10–14 (help pages confirm the count "eight" but never enumerate; the six-plus names above are the documented ones).

**Privilege Log** (wizard report) [39]: prints documents "marked as privileged under attorney-client, attorney work product, or any privilege type you determine" (or non-privileged docs); pick privilege types; customize fields (show/hide, order) and 1–3 sort levels; output is **a table in Microsoft Word**, saveable as Word or PDF; settings persist per case.

**Trial Notebook**: not a built-in ReportBook name in the help; CaseMap marketing/training describes assembling trial notebooks from ReportBook components. UNVERIFIED: any product artifact literally named "Trial Notebook ReportBook."

**Output formats**: printer, **PDF** (with preview), email attachment; report exports to **Microsoft Word, Corel WordPerfect, HTML, PDF** [35][38].

**Embedded vs linked documents in PDF ReportBooks** [40]:
- Printing to PDF can **embed linked documents**: "spreadsheet records with linked documents or files will display a paperclip icon" that opens the native file — recipients don't need CaseMap.
- "Linked documents are embedded in their native file format; they are not converted to a PDF."
- Only files in the **Linked Files** field (object/research spreadsheets) or **Source(s)** field (Facts) are embedded; selective exclusion via "Documents to Embed in Report" dialog; warning when total exceeds 5 MB; DMS plug-in sources (e.g., Concordance, TextMap links) are NOT supported for embedding.

**Management** [41]: rename/copy ("Copy of..." duplicates)/delete ReportBooks (deletion recoverable only from case backup); per-report deletion; **export/import ReportBook definitions** between cases (`.cmrbk` ReportBook definition files [55]); "Hide ReportBooks from other users" option.

---

## 6. "Send to CaseMap" integrations

**Mechanics** [43]: standardized flow — "highlight the text you want to import, right-click on it and click Send to CaseMap." Links set "directly to the native source file or application record containing the information — whether it's in a document management system, a web site, or a native source file"; the paperclip icon on the case record reopens the source. Entity recognition auto-identifies Persons, Places, Organizations in PDFs and Word documents. 35+ litigation support programs integrate [43].

**What gets sent by source type** [43][44][45][46][14]:
- **Adobe Acrobat/Reader (via DocPreviewer)**: selected PDF text → new **fact** records (with doc link); whole PDFs → document/object records; premium: Bates stamping, email-to-PDF [24].
- **Microsoft Outlook**: emails (single or bulk) with mapped metadata fields → records + linked .msg files [45].
- **Microsoft Word**: selected document text → facts/objects with links to the .doc source [43][44].
- **TextMap**: annotations → facts with auto-created **source references including transcript name + page/line** [14].
- **Concordance and other DMS/review tools**: selected text of reviewed documents → facts linked back to the DMS record [43][44].
- **Research services (lexis.com, Lexis Advance / Lexis Advance.com, Quicklaw)**: authorities and extracts → CaseMap's three research spreadsheets (Authorities; Extracts from Authorities; Authorities and Extracts) "setting a link from the research record to the web page where the content resides" [46][44].
- **Westlaw / Internet Explorer**: LexisNexis help does not list Westlaw or a generic IE plugin; web capture is described via "case web sites" (lexis.com, lexisadvance.com) [44]. UNVERIFIED: any official Westlaw or standalone IE Send-to-CaseMap plugin.

**Full official integration list (CaseMap 14 help, "Send To CaseMap product integration")** [42]:
Acrobat; ALCoder; Binder; CaseLogistix; Discovery Radar; DocuMatrix; FileSite; Hummingbird DM5; iCONECTnxt; Interwoven FileSite; Interwoven Worksite; IPRO; JFS Litigator's Notebook; LexisNexis Applied Discovery; LexisNexis Concordance / Concordance Image / Concordance Native Viewer; LexisNexis CourtLink; LexisNexis File & Serve; LexisNexis FYI Reviewer; LexisNexis Lexis Advance.com; LexisNexis TextMap; LexisNexis TimeMap; LexisNexis Time Matters; LexisNexis Quicklaw; LiveNote; Nexidia; PDF Converter Enterprise; Prevail; Primafact; Relativity; Ringtail Legal; SmartDraw; Summation / Summation LG; Trial Director; WORLDOX; WorkSite (iManage); ZyIMAGE.
- Plug-in tiers: most work without extra purchase; **free plug-in** required for e.g. Binder and Summation LG; **plug-in sold separately by LexisNexis** for e.g. ALCoder, Hummingbird DM5, Interwoven FileSite/Worksite, Summation, WORLDOX, WorkSite (iManage) [42]. UNVERIFIED: exact tier for a few names (the help table's categorization is ambiguous for Concordance, CourtLink, File & Serve, Relativity, which appear in fetches under two categories).

**Outbound "Send" from CaseMap**: Send Current View To → **LexisNexis TimeMap** (facts → timeline), **LexisNexis NoteMap** (spreadsheet records → outline parent notes, selected fields → child notes, via clipboard paste), **LexisNexis Sanction** (linked documents → exhibits) [2][52][47][55].

---

## 7. Adjacent suite products and data flow

**Concordance** (document review/eDiscovery):
- LexisNexis-owned review platform (originally 1980s-era); part of the "Best of Breed" litigation set with CaseMap [62].
- Data flow: reviewers highlight text in Concordance → Send to CaseMap → fact/object records linked back to the Concordance record; Concordance-linked docs cannot be embedded in PDF ReportBooks [40][42].
- **Sold to CloudNine on March 26, 2018** together with LAW PreDiscovery and Early Data Analyzer; now "CloudNine Concordance" [50].

**Sanction** (trial presentation; acquired from Sanction Solutions, June 2012 [48]):
- Integration ("Integration with LexisNexis Case Analysis Products") [47]:
  - From **CaseMap 10.1+**: "Send linked documents as exhibits to Sanction" → Exhibit > Images > From CaseMap folder.
  - From **TextMap 7.2+**: text-only transcripts with linked exhibits; synchronized transcripts with exhibits; **annotations converted to media clips** (clip names = transcript acronym + start page/line, e.g. DOWV424).
  - From **TimeMap 5.1+**: "Send timeline visuals to Sanction" → Exhibit > Images > Timelines folder.
- **Still sold in 2026** (active product page with trial requests; "Pairs Well With CaseMap+ AI"); downloads for Sanction 2.9/3.6/4/5; also the export target of CaseMap+ AI for trial presentation [49][3][56].

**NoteMap** (outliner):
- Outlining tool (hoisting, hierarchical trees, drag-drop, auto numbering, checkboxes, hyperlinks; print/export to Word and HTML) [52-informer].
- Two-way flow with CaseMap: send any spreadsheet view to a NoteMap outline; **import a NoteMap outline into CaseMap's Issues spreadsheet** [51][52].
- **Discontinued — no longer sold or supported**; forum consensus dates discontinuation to ~2015 (outlining was reportedly ~2% of revenue) [53]. UNVERIFIED: official discontinuation date and final version (informer lists 2.1; forum posters cite a v12 build number, likely internal numbering).

**DepPrep** (witness preparation): "a witness preparation tool designed to groom witnesses for their depositions quickly and easily"; a LexisNexis CourtLink product bundled in suite marketing circa 2007; long since absent from downloads/support pages (quietly retired) [66][62]. UNVERIFIED: retirement date.

**LiveNote** (RealLegal/West product): not a LexisNexis product but a key interchange peer — TextMap imports LiveNote .ptf/.pcf/.lef and LiveNote is on the Send-to-CaseMap list [12][42].

---

## 8. File & interchange formats across the ecosystem

**Case files**:
- Local CaseMap cases: Access/Jet-based case files with versioned extensions (`.cm8` = CaseMap 8 case file, ..., `.cm14` = CaseMap 14 case file) [62][63].
- SQL cases: Microsoft SQL Server databases managed via CaseMap Server (no file extension; registered in Admin Console) [28].
- TextMap: each transcript imported "is created as a database"; cases local or SQL [11][28].

**Portable/interchange formats**:
- `.cpf` — **CaseMap portable file format** (export) [55]
- `.cmrbk` — CaseMap **ReportBook definition file** (export/import of report designs) [55]
- `.cmbulkmap` — saved Outlook→CaseMap bulk field-mapping configurations [45]
- `.cmp` — CaseMap plug-in files (e.g., Send-to-TimeMap plug-in) [64]
- `.xmef` — TextMap Exhibit Package ("TextMap Evidence Format"): transcript + optional exhibits + optional synced video [12][13]
- `.xmptf` / `.ptf` / `.pcf` — TextMap/LiveNote portable transcript & case formats [12][19]
- `.mdb` — Sanction transcript databases (import and export) [12][19]
- Replicas: replica case copies for offline work (local file, optionally bundled with linked documents), later synchronized [32][33]

**Tabular data in/out of CaseMap**: CSV (comma-delimited), comma/tab-delimited text, plain text, HTML, Microsoft Word, Excel, Corel WordPerfect; text exports cannot carry images/icons/checkbox/evaluation fields; **no load-file (DAT/OPT) export** documented — load-file work stayed in Concordance/LAW [55]. CaseMap 14 added export of case use history to CSV [27].

**Database schema/API**: no public schema documentation found for the Access-format case file; the documented programmatic surface is the **CaseMap Server web services** ("Developing with CaseMap Server," CMServerAD/CMServer service references) [34]. UNVERIFIED: any officially published case-file schema.

---

## 9. Current availability & migration (2025–2026)

- **CaseMap Cloud launched February 1, 2022** — first cloud version, including TextMap and TimeMap as integrated components (previously separate subscriptions) [57][58][23].
- **CaseMap+ AI announced March 4, 2025** — rebrand/expansion with generative AI: deposition transcript summarization, document summarization, auto-created timelines, fact surfacing, report building, Bates stamping/document production, iManage & RelativityOne integrations, export to Sanction; planned Protégé (LexisNexis AI assistant) integration [4][3].
- **Classic desktop products**: CaseMap 5–14, TimeMap 3–6, TextMap 2–9, Sanction 2.9–5 all still downloadable from the official downloads page; support hours/contacts still published [56]. Third-party reporting: "LexisNexis will continue to support the most recent versions 13 and 14, but will no longer push out updates"; "classic versions receive support but no further updates"; **no hard end-of-life date announced** [60]. UNVERIFIED: any formal LexisNexis EOL bulletin for CaseMap/TextMap/TimeMap desktop.
- **Migration path**: CaseMap 14 → CaseMap+ via Case Tools > "Export for Cloud Migration," then CaseMap+ Migration section > Migrate Case > Activate Case (admin access required; a compatible CaseMap 14 build from support). **Custom fields and unsupported documents do not migrate** (Migration Log records exclusions); missing linked documents are skipped; export folders must not be renamed/moved [59].
- **Still sold**: CaseMap+ AI (cloud), Sanction [3][49]. **Sold off**: Concordance/LAW/EDA → CloudNine (2018) [50]. **Discontinued**: NoteMap (~2015), DepPrep (undated) [53][66]. **Folded into cloud**: TextMap, TimeMap [23][57].
- CaseMap+ support portal: lexisnexis.com/en-us/support/casemap-cloud + supportcenter.lexisnexis.com/app/cmc [70].

---

## Sources

[1] https://m.lexisnexis.com/mobile/products/timemap.page
[2] https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm_send_data_timemap.htm
[3] https://www.lexisnexis.com/en-us/products/casemap.page
[4] https://www.artificiallawyer.com/2025/03/04/lexisnexis-launches-casemap-ai-for-timelines-transcripts-more/
[5] https://law.lexisnexis.com/casemap-2
[6] https://help.lexisnexis.com/Flare/casemaponline/US/en_US/Content/TimeMap/TimeMap.htm
[7] https://www.lexisnexis.com/Casemapsuitesupport/tm/tm6.0/tm_timemap_about.htm
[8] https://www.lexisnexis.com/Casemapsuitesupport/tm/tm6.0/tm_dates_entering.htm
[9] https://www.lexisnexis.com/Casemapsuitesupport/tm/tm6.0/tm_send_to_powerpoint.htm
[10] https://www.lexisnexis.com/Casemapsuitesupport/tm/tm6.0/tm_saving_timelines_images.htm
[11] https://www.lexisnexis.com/Casemapsuitesupport/xm/xm9.0/xm_textmap_about.htm
[12] https://www.lexisnexis.com/Casemapsuitesupport/xm/xm9.0/xm_importing_data_about.htm
[13] https://www.lexisnexis.com/Casemapsuitesupport/xm/xm9.0/xm_exhibits_linker_wizard.htm
[14] https://www.lexisnexis.com/Casemapsuitesupport/xm/xm8.0/xm_annotations_sending_casemap.htm
[15] https://www.lexisnexis.com/Casemapsuitesupport/xm/xm9.0/xm_annotations_viewing.htm
[16] https://www.lexisnexis.com/Casemapsuitesupport/xm/xm9.0/xm_reports_about.htm
[17] https://www.lexisnexis.com/Casemapsuitesupport/xm/xm9.0/xm_reports_annotation_digest.htm
[18] https://www.lexisnexis.com/Casemapsuitesupport/xm/xm9.0/xm_videos_about.htm
[19] https://www.lexisnexis.com/Casemapsuitesupport/xm/xm9.0/xm_transcripts_exporting.htm
[20] https://www.lexisnexis.com/Casemapsuitesupport/xm/xm9.0/xm_ipad_app_about.htm
[21] https://www.lexisnexis.com/community/pressroom/b/news/posts/lexisnexis-textmap-app-for-ipad-allows-litigators-to-review-transcripts-anytime-anywhere
[22] https://www.businesswire.com/news/home/20140225006129/en/LexisNexis%C2%AE-Introduces-TextMap%C2%AE-7-Now-Featuring-Full-Text-Searching-of-Transcript-Annotations-and-Exhibits
[23] https://www.legaltechnologyhub.com/vendors/textmap-by-lexisnexis/
[24] https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm_pdfs_docpreviewer_about.htm
[25] https://www.lexisnexis.com/Casemapsuitesupport/cm/cm11/cm_docmanager_about.htm
[26] https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm_bates_stamp_about.htm
[27] https://www.lexisnexis.com/Casemapsuitesupport/cm_docs/cm14/CaseMap_14.0_Release_Notes.pdf
[28] http://www.lexisnexis.com/Casemapsuitesupport/cm/cmserver_2.0/ac_casemap_server_about.htm
[29] http://www.lexisnexis.com/Casemapsuitesupport/cm/cmserver_2.4/ac_roles_and_users_about.htm
[30] https://www.lexisnexis.com/Casemapsuitesupport/cm/cmserver_2.4/ac_create_replica_case_sql.htm
[31] https://www.lexisnexis.com/Casemapsuitesupport/cm/cmserver_1.5/cm_register_sql_server_new.htm
[32] https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm_replicate_synch_about.htm
[33] https://www.lexisnexis.com/Casemapsuitesupport/cm/cm14/cm_replica_case_files_create.htm
[34] https://www.lexisnexis.com/Casemapsuitesupport/cm_docs/cmserver_2.1/Developing_with_CaseMap_Server.pdf
[35] https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm_reportbooks_about.htm
[36] https://www.llrx.com/2005/06/features-revolutionizing-client-relations-with-casemaps-new-reportbooks/
[37] https://sites.google.com/site/casemapthoughtware/08-reports
[38] https://www.lexisnexis.com/Casemapsuitesupport/cm/cm13/cm_reports_creating_about.htm
[39] https://www.lexisnexis.com/Casemapsuitesupport/cm/cm14/cm_reports_privilege_log.htm
[40] https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm_printing_embedding_linked_docs.htm
[41] https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm_reportbooks_manage.htm
[42] https://www.lexisnexis.com/Casemapsuitesupport/cm/cm14/cm_send_casemap_product_integration.htm
[43] https://www.lexisnexis.com/Casemapsuitesupport/cm/cm13/cm_sendtocasemap_about.htm
[44] https://sites.google.com/site/casemapthoughtware/05-getting-data-into-casemap
[45] https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm_send_emails_casemap.htm
[46] https://www.lexisnexis.com/Casemapsuitesupport/cm/cm14/cm_research_about.htm
[47] http://www.lexisnexis.com/Casemapsuitesupport/sanction/integration_with_casemap.htm
[48] https://www.esquiresolutions.com/about-us/news/lexisnexis-acquires-sanction-solutions/
[49] https://www.lexisnexis.com/en-us/products/sanction.page
[50] https://www.lexisnexis.com/community/pressroom/b/news/posts/cloudnine-acquires-ediscovery-product-lines-from-lexisnexis
[51] https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm_notemap_outline_import.htm
[52] https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm_send_data_notemap.htm
[53] https://www.outlinersoftware.com/topics/viewt/7044/0/demise-of-notemap
[54] https://www.lexisnexis.com/en-us/support/TOTG-CaseMap/default.page
[55] https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm_exporting_data_about.htm
[56] https://www.lexisnexis.com/en-us/products/litigation/downloads.page
[57] https://www.lexisnexis.com/community/pressroom/b/news/posts/lexisnexis-launches-casemap-cloud-for-enhanced-matter-and-case-management
[58] https://www.lawnext.com/2022/02/at-long-last-casemap-moves-to-the-cloud.html
[59] https://help.lexisnexis.com/Flare/casemaponline/US/en_US/Content/CaseMapmigration.htm
[60] https://www.casefleet.com/comparisons/casemap-alternative
[61] https://www.lexisnexis.com/Casemapsuitesupport/casemapsuite_appstream2.0/release_notes.htm
[62] https://en.wikipedia.org/wiki/CaseMap
[63] https://www.pcmatic.com/company/libraries/fileextension/detail.asp?ext=cm14.html
[64] https://www.file-extensions.org/cmp-file-extension-casemap-send-to-timemap-plug-in
[65] https://www.lexisnexis.com/pdf/Litigation/TextMap7.pdf
[66] https://www.lexisnexis.com/documents/pdf/20071213111421_large.pdf
[67] https://www.lexisnexis.com/Casemapsuitesupport/xm/xm7.0/xm_system_requirements.htm
[68] https://www.lexisnexis.com/pdf/CaseMap/TOTG/Installing_TextMap.pdf
[69] https://www.lexisnexis.com/Casemapsuitesupport/cm_docs/cm10/CaseMap_Administration_Guide.pdf
[70] https://www.lexisnexis.com/en-us/support/casemap-cloud/default.page
