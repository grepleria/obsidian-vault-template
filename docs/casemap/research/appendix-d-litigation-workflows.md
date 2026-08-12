# How Litigation Teams Actually Use CaseMap-Style Case Analysis Tools
## Research on methodology and end-to-end workflows (for designing a replacement system)

Research date: 2026-08-11. Primary sources: the original CaseSoft-era methodology white papers by Greg Krehel (co-founder of CaseSoft, 15 years running trial-consulting firms, consulted on 300–2,000+ cases), LexisNexis CaseMap/TextMap documentation, bar-journal and litigation-support practitioner literature, and modern fact-management vendors (Everchron, DISCO, Opus 2, MasterFile) whose founders codified the same practices. Inline [n] citations map to the Sources section.

---

## 0. The underlying methodology (what CaseMap is a tool *for*)

CaseMap was built (1998, CaseSoft; acquired by LexisNexis 2005) by two litigation consultants, Bob Wiss and Greg Krehel, who observed that when asked for timelines, chronologies, or an assessment of which facts were good or bad, trial teams "typically only had anecdotal information" [3][35]. Their method organizes every case into four linked categories: **Facts, Cast of Characters (objects: persons, organizations, documents, evidence), Issues, and Questions** [4]. The tool is a multi-user relational database whose entire value proposition is **linking**: facts ↔ issues, facts ↔ people/documents (via "short names" typed inside the fact text), facts ↔ sources (documents, deposition page:line), issues ↔ research authorities [4][6][24].

Krehel's framing of the payoff (Chronology Best Practices) [1]:
- "Chronologies are thinking tools. The very act of getting facts down ... clarifies thinking and makes the story of the case clear."
- "Chronologies help ensure complete discovery. Which facts are disputed? Which still need sources that will be acceptable in court?"
- "A chronology is a communication aid ... makes it easy for everyone on the trial team to share case knowledge."
- Uses: deposition prep, summary-judgment and pretrial motions, settlement conferences, and trial.

The core design tension the methodology addresses: **facts, not documents**. "A document index organizes knowledge by document rather than by fact. This approach ends up concealing facts rather than achieving the primary goal of a chronology—making case facts explicit." [1] Modern tools restate this as document-centric timelines "bury the actual narrative under a mountain of metadata" [21].

Scale of historical adoption: the U.S. Attorney's Office held 15,000 CaseMap/TimeMap/TextMap license sets; the SEC an enterprise license for 1,100 users [1]. ABA 2022 TechReport put CaseMap at 28.4% usage among respondents for litigation support software [24]. Companion tools in the CaseSoft suite: TimeMap (timeline graphics), TextMap (transcripts), NoteMap (outlining), DepPrep (witness preparation) [1][2].

---

## 1. Case setup

### 1.1 Start immediately, not after discovery
"Start a chronology as soon as you hear from a client... You should begin to create the case chronology immediately upon returning from your first client meeting." Bring the draft chronology to the *second* client meeting to verify facts, fill missing dates, ask which witnesses/documents could source each fact, and probe "sins of omission" (favorable/unfavorable facts not yet listed) [1][3]. The same advice appears for trial notebooks: begin at case intake, with the caution not to lock into "a version of the facts that may not prove to be correct" [14].

### 1.2 Issue outline from the pleadings
Teams build a hierarchical issue outline of claims, counterclaims, and defenses, then decompose each into its legal **elements** — "for the elements of a claim or affirmative defense, the best place to start is the jury instructions" [34-UNVERIFIED phrasing, concept corroborated by 16]. CaseMap's Issues spreadsheet is an outline: insert issues at any hierarchy level; "the Issues outline allows you to build your case to cover the elements of each claim and defense" [24][34]. Krehel adds a crucial expansion: **include persuasive issues, not just legal ones** — e.g., a defense team might add the issue "The Plaintiff Is Motivated by Greed, Not a Desire for Justice" to see which facts would let jurors reach that conclusion on their own [1]. A companion white paper, "Creating and Using Issue Analysis Memos," covered per-issue memos (title verified; text unrecoverable — casesoft.com is dead) [31].

### 1.3 Cast of Characters intake (Krehel's three steps) [2]
1. **Think outside the witness box.** It is "far more than a witness list": include organizations, physical evidence ("Klein bought the Glock G32 at Engle Pawn & Gun"), the few documents that are *topics* of facts (e.g., "the Employment Agreement"), case-specific **jargon** (Delta V, plumes, derivatives — making the cast double as a case lexicon reusable across similar cases), and case-type-specific categories (diseases, medicines, procedures in a med-mal case).
2. **Throw in everything and the kitchen sink.** List every player likely to be mentioned in case facts — no Add/Don't-Add deliberation. This lets inexperienced staff jump-start it from documents without consulting the attorney: "No need to consult you about each new name. Just add it."
3. **Put some meat on those bones** — the canonical column set:
   - **Object Type** (person/organization/... — enables grouping/filtering)
   - **Full Name**
   - **Short Name** — see 1.4
   - **Key** (checkbox; flag the ~10–15% most important players; decide by asking "are there or will there likely be important facts that relate to this player?"; deliberately named "Key" not "Critical" to save column width in reports)
   - **Role in Case** — one line stating the *nexus*, never a generic label: "Not 'police officer,' but 'first police officer to arrive at the accident site.' Not 'hospital,' but 'hospital where Mr. Arndt was taken following the accident.'"
   - **Description** — the exhaustive counterpart, excluded from most reports but included when onboarding new team members ("It's less work adding these descriptions than it is answering repetitive questions")
   - **Creation TimeStamp** — enables "what players were added while I was in trial on another matter" reports
   - **Linked Files** (expert's CV, website, photos)
   - **Custom columns** per case type (age/gender/race in a discrimination case)
   - Develop one "for every case, not just the large ones... when case knowledge is stored in your head, it's hidden from others on the team."

### 1.4 Short-name discipline (the linchpin of the whole system)
"Refer to one person, organization, or document by one name." Otherwise a med-mal team ends up with facts referencing "Hyde, Hyde Memorial, HMH, HM Hospital, and Hyde Memorial Hospital," and filtering the chronology for one player becomes "an hour-long chore" of compound queries. Fix: define one short alias per player in the cast of characters ("HMH"), distribute the cast to the whole team, and require short names in all fact text and document descriptions [1][2]. In CaseMap the short name is auto-generated on entry (Anstar Biotech Industries → "ABI") and typing a short name in any fact auto-creates the blue underlined link to that object, which is how facts-per-player counts and per-witness filters work [2][6]. "Don't expect your database software to guess that the 'Anstar Biotech Industries' mentioned in one fact is the same entity as the 'ABI' discussed in another." [2]

### 1.5 Case Jumpstart / intake interview
CaseMap's Case Jumpstart Wizard fires after the New Case Wizard: paged categories of people/organizations to enter (parties, counsel, witnesses...); finish and entries land on the right spreadsheets. Documented best practice: "enter as much information as you can initially, and then augment the data as the case moves forward." An "Intake Interview Jumpstart Form" lets a client/attorney interview populate the case skeleton [7][32]. Firms also create **case templates** (pre-built issue trees, fields, pick lists) for repeat case types [7].

---

## 2. Fact chronology discipline

### 2.1 What a well-formed fact entry is
- **A fact, not a document.** "Documents can be the subjects of facts, e.g., 'The contract was signed on 5/10/99.' And they can be sources of facts, e.g., Internal Memo #2 is the source of fact 'Construction of Hyde Memorial Hospital began on 08/02/99.' But documents are not facts in and of themselves." Read each document, cull discrete facts, enter each as its own row, cite the source [1].
- **One discrete fact per record**, written so it stands alone. Example fact texts from the methodology papers: "Hawkins started work at ABI the day after he resigned from Syntech." / "Hawkins and Lang argued about the Employment Agreement." / "Walsh's face struck the Mustang's A-pillar." (Note short names throughout.) [2]
- **"Get Stupid" — complete-transfer test.** "Your chronology should be a memory replacement, not a memory jogger." After entering, re-read as if you were a new team member: does the text carry your total knowledge of the fact? Then apply the **"So what?" test** — if the implications aren't clear, edit; if there's no answer to "so what?", question whether the fact belongs at all [1][3].
- **Source citation discipline.** Every fact carries a Source(s) entry: document name or **starting Bates number**, "consider entering a page and line reference also"; for testimony, "the deposition's name, as well as the volume, page and line number" [1]. CaseMap adds a **Source Quote** field (verbatim language) and **Privilege Notes** kept out of reports [6]. The separate-statement literature reinforces verbatim discipline: "Evidentiary citations must actually support the proposition, ideally in the precise language" [17].
- **Fuzzy dates.** Substitute question marks for unknown portions: March 1999 → `3/?/99`; sometime in 1998 → `?/?/98`; the 7 o'clock hour → `7:??`. "Fuzzy dating allows you to capture what you do know about a date and makes what you don't know explicit" — and doubles as a research to-do list. Generic databases (Access, Excel) reject such values — a stated reason litigation-specific tooling exists [1].
- **Dateless facts belong too** ("smoking causes cancer") — date = "N/A" so they group together on sort. "A good chronology is much more than a diary of events. It is really a knowledge base of facts." [1]

### 2.2 Classification fields on every fact
- **Disputed status:** Krehel's pick list: *Disputed by Opposition, Disputed by Us, Undisputed, Unsure* [1]. Shipping CaseMap adds *Prospective* to the Status field [6].
- **Material:** Yes / No / Unsure — the material-vs-background switch used later for summary judgment [6].
- **Key:** checkbox — "a Key Fact column ... so that I can see at a glance which facts are likely to make or break my case" (practitioner quote) [4].
- **Evaluation:** fused criticality+valence scale: *Heavily For Us / For Us / Neutral / Against Us / Heavily Against Us*. With multiple litigators, one evaluation column per attorney so software can "isolate those facts where evaluations vary widely" [1].
- **Linked Issues** (+ auto "# Issues" count) [6].

### 2.3 Prospective and disputed facts are deliberately IN
"Include prospective facts and disputed facts in your chronology... Facts without court-acceptable sources are opportunities." Enter the hoped-for fact, brainstorm candidate sources into Source(s), then at deposition time "filter the chronology down to those facts you were hoping to source from this individual, and develop a line of questioning that will elicit the facts." Excluding them is "a vestige of using word-processing software" — with a database, a pristine undisputed-facts report is just a filter [1].

### 2.4 How the chronology grows; who does what
- Facts arrive from: client meetings, witness interviews (see Cast of Characters Debriefing, §4.0), document review (§3), deposition transcripts (§4), discovery responses, and issue-driven brainstorming (§8).
- **Division of labor is explicit in the methodology:** "Junior members of the team can cull facts from documents and depositions. Senior members of the team can make links between facts and issues." And "Junior members ... enter the facts. Senior members ... evaluate them." [1] Evaluation and issue-linking can be deferred and done in a "ripple through" pass [1].
- Paralegals are the default maintainers of chronology/cast/exhibit data structures; trial-binder practice literature: "Instead of just gathering the pleadings and discovery ... you can be identifying and extracting key names into a Players List and key dates into a Case Chronology" [15]. Attorneys own issue linkage, evaluation, and dispute status; associates are often assigned chronology ownership as training (see §7.3).
- Modern restatement: chronology is "a living document ... your understanding of those facts will evolve throughout the case"; teams should "continuously add and refine entries" and keep the chronology "trial-ready" at all times [20].

### 2.5 Non-document facts matter
"Facts can carry as much and in some cases more weight than documents. For example, uncovering the existence of an oral agreement contrary to one party's claims can completely change the course of a dispute." Facts also *drive* discovery: they "generate leads: custodians to target ... document troves to explore, and search terms to run" [19]. A document-anchored timeline also mis-dates reality (a Friday email describing a Tuesday meeting gets anchored to Friday) — fact-centric records date the *event* and attach the document as evidence [21].

---

## 3. Document workflow (production intake → review → facts)

### 3.1 Intake and indexing
- Productions arrive Bates-numbered; documents are bulk-imported/linked with metadata mapped to the Documents object spreadsheet (Import Linked Files wizard; DocManager bulk import with OCR) [10][32].
- The document index is "analogous to a library card catalog" — bibliographic control over 100s–100,000s of documents so items "of potential interest can be located for further use and review" — explicitly a *different artifact* from the chronology [2].
- Krehel's "The Bell Curve & Document Indexing/Imaging" white paper argued effort allocation across documents should follow importance, not uniform full indexing (UNVERIFIED: title confirmed [1][2], full text unrecoverable).

### 3.2 Review → hot docs → fact extraction
- In-tool review (DocManager): "view, annotate, hit-highlight, Bates stamp, batch print" without native applications; document coding via sidebar; wizard-based **production sets with applied Bates stamps** [10].
- The pivotal move: **annotation → fact.** "When reviewing documents ... you can create a new fact or research extract record from an annotation using the Send to CaseMap tool, with the annotated text and any notes displaying in the Fact Text field ... The document is linked to the case record and the page number for the annotation location displays in the Source(s) field" [11]. Send-to-CaseMap also works from Outlook, Word, Acrobat, and legal-research services (research hits land in Research/Authorities spreadsheets) [32].
- Hot documents are flagged (Key/Hot fields, tags); "copies often only made of hot documents when they are located"; hot docs are the ones that become *subjects* of facts and enter the Cast of Characters [2][a-Everchron evidence page].
- Every extracted fact keeps a pinpoint cite (Bates + page), so any report can be run "showing the facts coming from that source" — i.e., a per-document fact summary on demand [1].

### 3.3 Privilege workflow
- Privilege log = per-withheld-document record: date, type, author(s), recipient(s), general subject matter, privilege claimed; often also doc ID, custodian, beginning/ending Bates (for redacted docs), withheld-vs-redacted flag [26][27].
- Practice guidance: run withheld and redacted populations as **separate review streams** for consistency and speed [26]; slip-sheet each fully withheld document in the production as "a single-page Bates-stamped PDF displaying customized withholding language" [b-Unpredictable blog]. Description drafting walks a line: too vague → sanctions/compelled production; too detailed → waiver [27]. Described as "a painful manual experience for many paralegals and litigation support teams" [c-DigitalWarRoom]. In CaseMap, the fact-level **Privilege Notes** field keeps privileged annotations out of outbound reports [6].

---

## 4. Witness interviews and depositions

### 4.0 Interviews: the "Cast of Characters Debriefing" protocol [2]
1. Bring the printed cast of characters to the interview. 2. Conduct the normal interview, checkmarking players the witness mentions; jot unknown names phonetically. 3. Then work the list: (a) for each checkmarked player, "How does X fit into this case? What's your impression of X? What are the facts for which X may be a source? When you think about X, what other case players come to mind?"; (b) capture the new players; (c) **walk the unmentioned players** — "It almost always turns up facts that would have been missed otherwise." 4. Afterward, update the cast and the chronology.

### 4.1 Deposition prep
- Filter the chronology to **facts-by-witness** (all facts linked to the deponent) and to **prospective facts hoping to be sourced from this witness**, and build the examination outline from them [1].
- Filter to facts *expected to be disputed* and "see if you can obtain admissions regarding them during depositions" [1].
- Paralegals assemble the witness file/exhibit kit: key documents likely to be shown, prior statements, deposition exhibits tracked with the witness they'll be introduced through [15][25][d-Nextpoint].
- DepPrep existed as a dedicated witness-preparation tool in the suite [1][2].

### 4.2 Post-deposition
- Import the transcript (TextMap or CaseMap transcripts spreadsheet). Review and annotate; each annotation carries page/line, notes, linked issues, author, timestamp [8].
- "For each transcript passage sent to CaseMap, TextMap automatically creates a source that references the transcript and the page and line numbers of the selection"; an **Auto Send to CaseMap** mode exists for high-volume passes [8][9]. Cloud version: select testimony → "create a fact, assign an issue, and mark it as a designation" in one workflow [12].
- **Chronology replaces deposition summaries.** "Stop creating deposition summaries, and use your chronology instead... Anytime you want a summary of a particular witness's deposition, filter the chronology down to just those facts that were sourced from a particular deposition." Even with transcript-search software: "once you find a needle, doesn't it make sense to get it out of the haystack?" [1] (Traditional page-line summaries persist in practice; Opus 2 guide documents formats and the paralegal role [25].)
- **Errata:** on request for review, deponent has 30 days from court-reporter notice to submit signed corrections with reasons; errata supplements rather than replaces the transcript; courts split narrow-vs-broad on substantive changes, and changes filed close to dispositive motions that contradict testimony get rejected — so teams track errata against any facts cited to the original testimony [28][29].
- Annotation digests (per-witness or per-issue extracts of marked testimony) are standard outputs [8].

---

## 5. Motion practice

### 5.1 Summary judgment
- The chronology is the factory for the **separate statement of undisputed material facts**: filter Status = Undisputed AND Material = Yes (optionally by issue/element), and the numbered statement follows. "Instead of creating a last-minute list of facts to which you are willing to stipulate, you simply filter your chronology down to the undisputed items and print." [1] CaseMap documentation names "Summary Judgment Reports" for disputed-vs-undisputed output [6].
- Separate-statement drafting discipline (CA/CEB + Rule 56 practice): every fact **material** ("tend to prove or disprove an element"), **necessary** (excess proposed facts create attack surface: "Motions can be lost when an opposing party ... can show that a dispute exists"), and **accurate** (citations "must actually support the proposition, ideally in the precise language"). One sentence per numbered fact; pinpoint cites ("page 2, lines 3–12 of plaintiff's deposition"); two-column format with response column; organize **by element, not chronologically** [17][37]. Drafting-order tip: write the separate statement first, then the brief [18].
- Opposition-side mirror: filter to the movant's facts you can dispute, with sources.

### 5.2 Brief-writing support
- Research spreadsheets hold **Authorities** and **Extracts (quotes) linked to issues**; ReportBooks include "research authorities and research authority extracts" sections [5][32]. Facts and cast data can be sent to Word "for inclusion in briefs" [2]. Facts-by-issue reports supply the fact section; the "# Issues"/by-issue filters supply argument support [6].

---

## 6. Trial preparation

### 6.1 Trial notebook (the printed degradation target) [14][15]
Saylor & Small (Mass Lawyers Weekly): minimum contents — witness outlines/scripts, exhibit lists + key exhibits; complex cases add chronology, summary charts, cast of characters; optional case summary, pleadings index, elements of claims, key rulings, objection/foundation cheat-sheets (e.g., business-records litany). Design for courtroom retrieval: large font, white space, color, cross-references to transcripts and exhibits. Explicit graceful-degradation stance: "Three-ring binders never run out of power, never go blank... You may want to develop and monitor the documents electronically, but then print to a three-ring binder."
Paralegal Bootcamp's 14-section binder: Reference (contact list, case summary, **proof chart**), Pleadings/Discovery, Pending Motions, Voir Dire, Opening, **Order of Proof**, Witness Examination (alphabetical, with exhibits per witness), Exhibits, Trial Motions, Closing, Jury Instructions, Verdict Forms, Legal Research, Notes [15].

### 6.2 Order of proof / proof chart
"A five-column chart for each claim or affirmative defense, with each row reflecting each element of the claim (e.g., duty, breach, causation, damages)" mapping element → supporting facts → witnesses → exhibits → foundation; maintained through discovery "to ensure the evidence you need to win is available at summary judgment or trial." The order-of-proof maps witness order and evidence introduction so "they can see if there are any gaps in how a piece of evidence will get introduced" [16][15]. This is the trial-side twin of facts-by-issue.

### 6.3 Witness kits and exhibit lists
Per-witness sections: direct/cross outline, expected testimony summary, prior deposition testimony for impeachment, exhibits to introduce through that witness [14][15][d]. Exhibit list tracks description, foundation reference, sponsoring witness, and admitted/not-admitted status during trial [14][15].

### 6.4 Chronology and timeline at trial
Chronology reports educate the jury in opening and organize closing [1]; TimeMap turns selected facts into timeline graphics for hearings and trial (horizontal/vertical, side-by-side comparison timelines — e.g., defendant's version vs. law-enforcement version of events via tags) [4][12][13]. ReportBooks assemble complete "trial notebooks for entire teams" [5].

---

## 7. Collaboration cadence, QC, and knowledge sharing

### 7.1 Authorship and freshness tracking is built into the method
Database "can also automatically stamp each fact with the name of the individual entering it and the date and time when the fact was entered" [1]; Creation TimeStamp filtering yields **what's-new reports** ("facts entered while you were in trial on another matter") [1][2].

### 7.2 Reporting cadence (ReportBooks) [5]
- Standard "Case Summary" ReportBook: cover sheet, confidentiality statement, TOC, introduction, **issue outline, cast of characters (persons), cast of characters (organizations), fact chronology, document index, list of open questions, research authorities, authority extracts**.
- Stock templates include "**What's new in the last 14 days**," key-issues chronologies, key-players chronologies, key-players/facts/documents summaries.
- Documented cadences: weekly team/client updates ("On a weekly basis, I sent them updated ReportBooks, including a report on what was new" — practitioner David Wolowitz); on-demand during client calls ("Give me about twenty seconds and I'll email you a full report"); quarterly client chronology with **new-since-last-report icons** [1][5].
- Stated purposes: "bring new members of the team up to speed quickly, minimize the losses of a team member leaving your firm and ensure that all team members are on the same page"; brief experts and outside advisors [5].

### 7.3 Quality control
- Entry-time QC = the Get Stupid / So-What tests (§2.1) [1].
- Structural QC = short-name enforcement via the distributed cast of characters [1][2].
- **Associate training loop:** assign each new associate a case chronology; monthly, they submit a report of only their new facts; the partner critiques "the verbiage used to describe each fact, their determination of whether the fact is disputed or undisputed, their evaluation, and their analysis of the issues on which the fact bears" [1].
- Divergence detection: per-litigator evaluation columns; "isolate those facts where evaluations vary widely" for discussion [1].
- Issue-driven review meetings 1–2x/year (§8.2) double as chronology QC [1].

---

## 8. The analytical payoff (why the linked structure exists)

### 8.1 Compound filtered queries
The canonical asks, all one-click once data discipline holds: "all disputed evidence on the issue of causation or all undisputed evidence on likelihood of confusion" [4]; facts that are Heavily Against Us on issue X; undisputed+material facts per element (SJ); facts by witness; facts by source document; facts added since date D [1][6]. Per-player fact counts appear automatically in the cast of characters — click the count to get that player's chronology (a crude witness-importance/credibility measure) [2].

### 8.2 Gap analysis and the fact wish list
"Take an issue-driven approach": at case start and 1–2x/year, print a mini-chronology per issue, brainstorm facts not yet captured, then "think about the facts you wish you had for this issue. If you think there's any chance of developing such a fact, enter it in the chronology and list any potential sources" — turning the chronology into the discovery plan. Issues with thin/no supporting facts surface as gaps; early on this organizes discovery, later "a great way to reflect on case strengths and weaknesses and develop strategies in light of them" [1]. The proof chart serves the same gap function on the trial side [16].

### 8.3 Case evaluation and settlement
Rated facts + dispute status + issue links = case strength assessment: "Assessing the strength or weakness of your case is really an exercise in assessing your strength or weakness in relation to each of the issues in it" [1]. At settlement conferences the chronology is shown (with Evaluation columns hidden) to "show them that you're organized and will be a formidable opponent" [1]. CaseMap Cloud adds a dashboard **Heatmap** showing "if the case is trending in favor of your client or the opposing party based on how you score each fact" [12]. ECA practice ties early chronology + strengths/weaknesses to settle-vs-fight decisions and settlement ranges [36].

---

## 9. Failure modes and what successful teams do differently

### 9.1 Documented failure modes
1. **The word-processor death spiral** (the original one): "the effort to create a case chronology was abandoned during the discovery process ... because the word-processing document containing it became an unwieldy epic. There was no way to isolate facts of particular interest" — all-or-nothing reports [1]. Still the norm: a MasterFile survey found "a majority of respondents said they use Excel and/or Word to build their case chronologies" [22-UNVERIFIED exact figure]; DISCO describes teams "desperately copying dates from email headers, pasting text fragments into spreadsheets, and attempting to manually map Bates numbers to a narrative," with "fragmented local Excel sheets caus[ing] version-control problems and institutional knowledge loss" [21].
2. **Document index masquerading as chronology** — facts stay "trapped within a document summary" [1].
3. **Data-entry burden / weak entries** — facts entered as memory-joggers ("critical part of the meaning ... still hidden in your head") defeat team value [1]; associates historically "spent weeks reading thousands of pages just to establish the basic case story" [21].
4. **Naming drift** breaks filtering, the payoff feature (§1.4) [1][2].
5. **Tool friction and cost (CaseMap-specific, from user reviews):** "Commands are scattered around in different places" (learning curve); the desktop→cloud migration produced "a clumsy, inconsistent shell ... so inferior to CaseMap 14"; reliability complaints ("The Make a Fact feature fails to open a dialog box about every 7 attempts," broken document links, sync/data-loss reports); "way too expensive" for small firms [23][34-UNVERIFIED detail].
6. **Nobody maintains it / stale chronology** — implied everywhere the literature insists the chronology be "a living document" and "trial-ready" [20][21]; onboarding/turnover knowledge loss is the stated risk ReportBooks mitigate [5].
7. **Fact vs. document date confusion** mis-orders the story [21].

### 9.2 What successful teams do differently (synthesis of the sources)
- Start at intake (chronology + cast in hours, not weeks) and keep the artifacts small-case-cheap: "For large cases, the work is small. For small cases, the work is tiny" [1][2].
- Make the chronology the **single container** replacing depo summaries, witness files of scribbled facts, and parallel Word timelines: "Instead of searching multiple places for critical case knowledge, you will always have the case facts at your fingertips" [1].
- Enforce a tiny, fixed vocabulary of fields with pick lists (dispute status, evaluation, material) rather than free text [1][6].
- Split labor by seniority: capture (junior) vs. link/evaluate (senior) — data entry is not partner work, and analysis is not paralegal work [1].
- Run the cadence: weekly what's-new to team/client, periodic issue-driven review sessions, monthly critique of new entries for training [1][5].
- Standardize per matter type via templates and reusable lexicons [7][2].
- Print well: every analytical view must degrade to a clean, filterable, client-safe PDF/binder (hide evaluation/privilege columns) — the courtroom still runs on paper [1][14].
- Role-scoped training on actual daily tasks, with follow-up Q&A after real-case use [e-Oraclaim, generic].

### 9.3 Implications for a replacement system (jobs-to-be-done distilled)
- The atomic unit is the **sourced, classified fact** (text with entity links; date incl. fuzzy/N-A; source with pinpoint cite; dispute status incl. Prospective; material; evaluation; issues; author+timestamp). Everything else — chronology, depo summary, SJ separate statement, witness kit, order of proof, what's-new report, timeline graphic — is a **filtered, formatted view** of facts plus the issue tree and cast.
- Short-name/entity discipline must be near-zero-cost (auto-aliasing, dedupe) because it is the historical point of failure and the precondition for every payoff query.
- Capture friction is the adoption killer: the winning interactions are highlight-in-source → fact-with-auto-cite (document page, transcript page:line) and interview/meeting-driven quick entry.
- Freshness must be visible (what's-new by person/date) because trust in the chronology is what keeps teams feeding it; once stale, it dies.
- Reports are first-class: polished, filtered, redacted-by-audience (client, opposing counsel, expert, court), printable.

---

## Sources

Primary methodology (full text read):
- [1] Greg Krehel, "Chronology Best Practices" (CaseSoft/LexisNexis Litigation Services white paper, © 2006). https://www.lexisnexis.com/documents/pdf/20080131092528_large.pdf
- [2] Greg Krehel, "Making the Most of a Cast of Characters" (CaseSoft/LexisNexis white paper, © 2006). https://www.lexisnexis.com/documents/pdf/20080131092725_large.pdf
- [14] F. Dennis Saylor IV & Daniel I. Small, "Tips for putting together the all-important trial notebook," Mass. Lawyers Weekly (Feb. 4, 2016), via Holland & Knight. https://www.hklaw.com/files/Uploads/Documents/Articles/0204_TipsforTrialNotebook.pdf

Bar journals / practitioner articles:
- [3] Krehel, "Chronology Best Practices," Michigan Bar Journal edition. https://www.michbar.org/journal/Details/Chronology-Best-Practices?ArticleID=140
- [4] Dennis Kennedy, "CaseMap at 4: The Best Litigation Software Gets Even Better," LLRX (Aug. 2002). https://www.llrx.com/2002/08/features-casemap-at-4-the-best-litigation-software-gets-even-better/
- [5] Dennis Kennedy, "Revolutionizing Client Relations with CaseMap's New ReportBooks," LLRX (June 2005). https://www.llrx.com/2005/06/features-revolutionizing-client-relations-with-casemaps-new-reportbooks/
- [16] ABA Litigation Section, "The Trial Bible: An Outline of Proof." https://www.americanbar.org/groups/litigation/resources/newsletters/commercial-business/the-trial-bible-an-outline-of-proof/ (direct fetch 403; details from search excerpts — partially UNVERIFIED)
- [17] CEB (California), "How to Prepare the Separate Statement for a Summary Judgment Motion" (2018). https://cebca.wordpress.com/2018/04/02/how-to-prepare-the-separate-statement-for-a-summary-judgment-motion/
- [37] "Mastering the separate statement," Advocate Magazine (Dec. 2018). https://www.advocatemagazine.com/article/2018-december/mastering-the-separate-statement (search excerpt)
- [18] Clearbrief, "Mastering Rule 56 Summary Judgment Motions." https://clearbrief.com/blog/mastering-rule-56-summary-judgment-motions-a-legal-writing-guide-for-small-firm-litigators (search excerpt)
- [28] ABA Litigation Section, "Preventing Errors in the Errata Process." https://www.americanbar.org/groups/litigation/resources/newsletters/mass-torts/preventing-errors-errata-process/ (search excerpt)
- [29] U.S. Legal Support, "What Is an Errata Sheet?" https://www.uslegalsupport.com/blog/what-is-an-errata-sheet/ (search excerpt)

Vendor documentation (CaseMap suite):
- [6] LexisNexis CaseMap help, "Analyzing and linking facts." https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm_analyze_link_facts.htm
- [7] LexisNexis CaseMap help, "Using the Case Jumpstart Wizard" / "Creating case templates." https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm_case_jumpstart_wizard.htm ; https://www.lexisnexis.com/Casemapsuitesupport/cm/cm12/cm_case_templates_create.htm
- [8] LexisNexis TextMap help, "Sending facts to CaseMap" / "Viewing annotations." https://help.lexisnexis.com/litigation/ac/xm/xm8.0/xm_annotations_sending_casemap.htm
- [9] LexisNexis CaseMap help, "Sending transcripts to CaseMap." https://www.lexisnexis.com/Casemapsuitesupport/cm/cm14/cm_transcripts_send_import.htm
- [10] LexisNexis CaseMap help, "About DocManager." https://www.lexisnexis.com/Casemapsuitesupport/cm/cm14/cm_docmanager_about.htm
- [11] LexisNexis CaseMap help, "Creating new facts/extracts from annotations." https://www.lexisnexis.com/Casemapsuitesupport/cm/cm10/cm_annotations_send_new_facts_extracts.htm
- [33] CaseMap User Guide (v14 PDF). https://www.lexisnexis.com/Casemapsuitesupport/cm_docs/cm14/CaseMap_User_Guide.pdf
- [32] "CaseMap Thoughtware" training site (Getting Data Into CaseMap; Navigating & Cast of Characters). https://sites.google.com/site/casemapthoughtware/05-getting-data-into-casemap

Reviews / market coverage:
- [12] TechnoLawyer/TopLaw, "Buyer's Guide Report on CaseMap Cloud." https://www.toplaw.news/technolawyer/casemap-cloud-1463396.html
- [13] Above the Law, "Collaborate And Litigate With LexisNexis CaseMap Cloud" (Apr. 2024). https://abovethelaw.com/2024/04/collaborate-and-litigate-with-lexisnexis-casemap-cloud/
- [23] Software Advice, CaseMap+ AI reviews. https://www.softwareadvice.com/legal/casemap-profile/
- [24] Wikipedia, "CaseMap." https://en.wikipedia.org/wiki/CaseMap
- [39] LawSites, "CaseMap ... Gets Gen AI" (Mar. 2025). https://www.lawnext.com/2025/03/casemap-the-lexisnexis-case-management-platform-gets-gen-ai-for-summaries-timelines-and-more.html
- [34] Grokipedia, "CaseMap." https://grokipedia.com/page/casemap (direct fetch 403; history/criticism/jury-instruction details from search excerpts — UNVERIFIED)
- [35] TopLaw, "A Tribute to Greg Krehel" (Dec. 2007). https://www.toplaw.news/blog/2007/12/a-tribute-to-gr.html

Modern fact-management practice literature:
- [19] Everchron, "Fact Management: Why Non-Document Facts Matter." https://everchron.com/blog/the-importance-of-fact-management
- [20] Everchron, "6 Ways to Simplify Case Chronologies." https://everchron.com/blog/6-ways-to-simplify-case-chronologies
- [21] DISCO, "The Shift to Fact-Centric Legal Timelines." https://csdisco.com/blog/fact-based-legal-timelines
- [22] MasterFile, "How to create better case chronologies and legal timelines." https://masterfile.biz/blog/timeline-case-chronology-software/ (TLS error on direct fetch; survey claim from search excerpt — UNVERIFIED)
- [25] Opus 2, "The ultimate deposition summary guide." https://www.opus2.com/en-us/deposition-summary-guide/ (search excerpt)
- [36] Logikcull, "Early Case Assessment: How to Decide When to Settle and When to Fight." https://www.logikcull.com/blog/early-case-assessment-how-to-decide-when-to-settle-and-when-to-fight (search excerpt)

Paralegal / trial-prep training:
- [15] Paralegal Bootcamp, "Trial Notebook to the Rescue." https://paralegal-bootcamp.com/last-minute-trial-prep-emergency-2/
- [40] Paralegal 411 interview, Amy Bowser-Rollins (Litigation Support Guru; Georgetown Paralegal Studies). https://www.paralegal411.org/interviews/amy-bowser-rollins/ (search excerpt)
- [d] Nextpoint, "Deposition Preparation Checklist." https://www.nextpoint.com/ediscovery-blog/deposition-preparation-checklist-strategies/ (search excerpt)

Privilege / production workflow:
- [26] Everlaw, "Best Practices for Privilege Review and Privilege Log Workflows." https://support.everlaw.com/hc/en-us/articles/39478894950555-Best-Practices-for-Privilege-Review-and-Privilege-Log-Workflows (search excerpt)
- [27] Integreon, "Creating Privilege Logs: A Best Practices Guide." https://www.integreon.com/privilege-logs-best-practice-guide/ (search excerpt)
- [b] Unpredictable (Rachi Messing), "An Update on Making a Document Production." https://www.unpredictableblog.com/blog/productions-2 (search excerpt)
- [c] Digital WarRoom, "8 Crucial Tips To Improve Your Privilege Log Workflow." https://www.digitalwarroom.com/blog/privilege-log-workflow-8-tips (search excerpt)
- [a] Everchron, "Dynamic Case Chronology Software for Hot Documents." https://everchron.com/evidence (search excerpt)
- [e] Oraclaim, "AI Case Management Software: Integration Guide." https://oraclaim.com/feeds/blog/legal-ai-platforms-integrate-case-management-systems (search excerpt, generic training advice)

Unrecoverable primary sources (titles verified, text lost):
- [30] Krehel, "CaseMap — One-Stop Shopping for Critical Case Knowledge," (2006, via AustLII). https://classic.austlii.edu.au/au/journals/BalJlNTLawSoc/2006/35.pdf (403)
- [31] Krehel, "Creating and Using Issue Analysis Memos" (CaseSoft). https://www.casesoft.com/download/Issue_Analysis_Memos.pdf (dead; casesoft.com redirects to LexisNexis) — UNVERIFIED content. Krehel wrote eight case-analysis white papers total, incl. "The Bell Curve & Document Indexing/Imaging" [2].
