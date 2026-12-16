# Rewrite requirement texts, part 2: frontmatter, preview, tables, trust

Short name: `req-rewrite-2`. Destination: running batch `batch-15` (`02-answers.md` Q1). One CR of
the rewrite of the requirement texts, which runs as a chain, each CR on the branch of the one
before:

1. CR-620 `restructure-requirements-pure-gfm-scope` (`req-restructure`): delivers the scopes, the
   new ids, the guidelines and the wording check this CR applies;
2. CR-621, part 1 `rewrite-requirement-texts-under-the-new-`: gfm, markdown-extensions, myst,
   diagrams;
3. this CR, part 2: `frontmatter`, `preview`, `tables`, `trust`;
4. CR-622, part 3 `rewrite-requirement-texts-part-3-editing`: editing;
5. part 3b `rewrite-requirement-texts-part-3b-review`: review;
6. part 4 `rewrite-requirement-texts-part-4-workspa`: workspace, embed, delivery, and the switch of
   the wording checks to blocking.

`depends.json` names part 1 (Q2). This CR's base is part 1's branch head, or `main` once part 1 has
merged. The relayed text in `intake/request.md` says `batch-01`, `CR-101` and "four parts": read
`batch-15`, CR-620 and the chain above.

## Goal

Every in-force requirement of the scopes `frontmatter`, `preview`, `tables` and `trust` reads the
way the requirements guidelines delivered by CR-620 say. A person or an agent who opens one of them
finds a short third-person title, one statement with one SHALL and "Markdown OKF Studio" as its
subject, a user need in the third person, the cases of the behaviour as scenarios with their kind,
and the implementation details (message names, attributes, setting keys, pixels, milliseconds, code)
in the verification notes, not in the title or the statement. A SwRS that holds two behaviours
becomes two SwRS. Nothing the extension does changes: only the texts, and the markers that follow a
split.

Folders: `requirements/tiers/strs/<scope>/` and `requirements/tiers/swrs/<scope>/` for the four
scopes, eight in all.

## What this specification relies on

Read on `main` at `cb488e09` (2026-12-15), before CR-620 merges. Ids below are the old ones,
shortened (`<tier>-<token>-<n>`); the coder reads every new id from
`requirements/id-mapping-2026-12.csv` (and its `.md`), delivered by CR-620, at the base.

### What CR-620 delivers

- The 13 scopes and their ids; the id mapping; the sections "Scopes", "Identifiers", "StRS or SwRS",
  "Structure", "Actors", "Statement", "User need", "Title" and "Examples to follow" of
  `requirements/guidelines/project.guidelines.md`; the glossary entries "Markdown OKF Studio", "the
  page", "the host" and the actors (writer, reader, reviewer, agent, host application developer) in
  `.agents/glossary/common.md`.
- `scripts/check_requirement_wording.py`, run by `just requirements-lint`: it warns
  `<path>: <id>: <rule>: <detail>` for the rules `one-shall`, `description-length`,
  `implementation-detail`, `title-length` and `title-imperative`, and exits 0 unless `--strict`.
- `test/build/test_check_requirement_wording.py`. CR-620's Evidence 4 has it expect shipped-bundle
  warnings only on StRS-LIFE-025 (`embed`, part 4) and SwRS-REVIEW-252..255 (`review`, part 3b):
  none in the four scopes of this CR.

Where the merged guidelines say more or otherwise than this specification, the guidelines win and the
PR says so.

### Which requirements

| Scope | Comes from (CR-620, sections 1 and 2) |
| --- | --- |
| `frontmatter` | `frontmatter-schema` and `frontmatter-editing` |
| `preview` | the rest of `rendering-core`, `layout-width`, `theme-zoom`, `toolbar-navigation`, and the setting part of the split SwRS-CODE-039, which CR-620 writes under the new rules |
| `tables` | the editing part of `table-editing`; the table-rendering SwRS leave for `gfm` or `myst` |
| `trust` | `trust-security`, minus SwRS-TRUST-074, 075 and 092..095 (`delivery`) and SwRS-TRUST-098..101 (`embed`) |

The scope at the base decides which requirement is in this CR. Other CRs of the batch may change or
add requirements of these scopes before the base is cut (CR-612, CR-614, CR-618, CR-619): the coder
rewords each requirement as it stands at the base, never from the text quoted here.

### What the rules see today

A read-only count at `cb488e09`, after the moves of CR-620 that name their ids. The
table-rendering moves and the new part of SwRS-CODE-039 are not in it. The script at the base is the
reference.

In force: 40 StRS (frontmatter 7, preview 18, tables 8, trust 7) and 152 SwRS (frontmatter 34,
preview 69, tables 27, trust 22).

| What | Found today |
| --- | --- |
| Description with no SHALL or more than one | 27 SwRS: FMSCHEMA-005, 093; CORE-070, 071, 072, 079, 090; LAYOUT-032, 043, 044; THEME-034; TOOLBAR-010, 012, 129, 130, 136, 137; TABLE-064, 094, 122, 123, 124; TRUST-002, 005, 059, 097, 104. 1 StRS: StRS-TABLE-002 |
| Description of more than 60 words | 80 SwRS (frontmatter 16, preview 38, tables 15, trust 11). 7 StRS: FMEDIT-005, 008; FMSCHEMA-001; THEME-004; TOOLBAR-006; TABLE-001 (approved), 008 |
| Title of more than 70 characters | 39 SwRS (8, 14, 6, 11). 9 StRS: FMEDIT-008; THEME-004; TOOLBAR-001, 009, 011, 013; TRUST-001, 009, 014 |
| Backticks, pixels or milliseconds in a title or description | 25 SwRS: FMSCHEMA-001, 004, 005, 006, 019, 023, 043, 046, 050, 055, 063, 067, 073; CORE-010, 012, 022; LAYOUT-007, 011, 022, 032; TOOLBAR-037, 129, 130; TABLE-006, 064 |
| A setting key, message name, field name or attribute in a title or description, with or without backticks | At least FMEDIT-016; FMSCHEMA-004, 050; LAYOUT-002; THEME-038; TOOLBAR-001, 007, 018, 033, 077, 079, 085, 117, 120, 128, 138; TABLE-018; TRUST-042, 052, 086, 102 |
| First-person user need ("As a writer, I ...") | 35 of the 40 StRS. The other 5: StRS-CORE-001, 002, 003; StRS-TOOLBAR-002, 003 ("Writers need ...") |
| "the Studio", "the extension" or "the preview" as subject | All 40 StRS and 131 SwRS (34, 63, 26, 8) |
| `### Normative behavior` text that differs from `description` | 35 SwRS: FMSCHEMA-050, 063, 067, 084; CORE-072; LAYOUT-011, 043; THEME-034; TOOLBAR-001, 037, 059, 079, 085, 090, 128, 138; TABLE-006, 025, 122..127; TRUST-001, 002, 007, 011, 012, 036, 042, 065, 091, 102, 104. 1 StRS: StRS-TRUST-001 |
| `### Preserved stakeholder intent` that differs from `user_need` | 10 StRS: CORE-001, 003 and the 8 of `tables` |
| `## ` heading that differs from `title` | SwRS-TRUST-011 |
| Known issues or Related requirements before the Verification notes | 108 SwRS (28, 38, 26, 16) |
| A template comment (`<!-- ... -->`) left in the body | SwRS-TABLE-007, 094; SwRS-TRUST-096 |
| A "Use case diagram" in a SwRS | SwRS-CORE-090, if it is in `preview` at the base |
| A scenario heading without a kind; a "Rationale" section in a SwRS | None |

Approved StRS in these scopes (5): StRS-CORE-001, StRS-LAYOUT-001, StRS-LAYOUT-003, StRS-TABLE-001,
StRS-TRUST-015. The coder checks the mapping for any other approved StRS placed in the four scopes.
Every other requirement of the four scopes is `proposed` or `draft`.

### Two requirement files are also a test's input

`test/core/render/incrementalCorpus.ts` lists, in `REAL_SPLITTABLE_FILES`, the files of
SwRS-LAYOUT-023 (`preview`) and SwRS-TABLE-122 (`tables`).
`test/core/security/incrementalSanitizeCorpus.test.ts` reads them at the head under test and expects
each to be rendered in chunks, which needs a body (without its frontmatter) of at least 16,384
characters (`INCREMENTAL_MIN_CHARS`, `src/core/render/incrementalRender.ts`) and no footnote,
reference or label syntax. At `cb488e09` the two bodies have about 17,270 and 17,180 characters: a
margin of about 800. Their paths change with the scopes, which is CR-620's to follow.

### Other facts

- StRS Main paths cite SwRS of other scopes and the reverse: StRS-LAYOUT-003 cites SwRS-LIFE-169 and
  170 and is the parent of SwRS-DIAG-021.
- Ids of these scopes are cited outside `requirements/`, `src/` and `test/` (besides the history
  files) in `.agents/glossary/common.md`, `CONTRIBUTING.md`, `docs/VISION.md`,
  `docs/how-we-test.md`, `docs/security-evidence.md` (the most, some with a scenario), three clip
  texts and one clip scenario under `docs/demo-video/clips/`, one file of
  `.agents/skills/markdown-studio-exploratory-qa-claude/`, `scripts/check-marker-companions.mjs`,
  `scripts/check-use-case-diagrams.mjs` and `scripts/myst-patches.mjs`.
- Rules that hold, unchanged by this CR: constitution section 1 (requirements say what the extension
  does today, checked against the source and tests; a known bug is specified as it behaves, "Known
  issue: ..."; markers move with the code in the same commit; ids by `okfreq new` only);
  `requirements.guidelines.md` ("Granularity": one SwRS is one observable behaviour with all its
  scenarios, nominal, refusals and boundaries); `project.guidelines.md` ("Scenarios of a SwRS":
  scenario ids start at `S1` in body order, are never reused, gaps allowed; "Scenario and path
  markers"; "Marker placement": at most 3 ids per marker block; "Approved requirements"; "During a
  change").

## Decisions carried

| Source | Decision | Where |
| --- | --- | --- |
| `02-answers.md` Q1, Q4 | Destination: running batch `batch-15`; the relayed `batch-01` is stale | Header |
| `02-answers.md` Q2 | `depends.json` on part 1, which follows the restructure CR; both are grilled before this CR is specified (they are: CR-621, CR-620) | Header |
| `02-answers.md` Q3 | Approved StRS: yes, form only (same meaning, new form). A meaning correction is not made on them, only reported. The PR lists each one changed (old and new title, description, need) with `approved_by` and `approved_at` set, and the owner reviews before the merge | 4; Evidence 6 |
| Relayed 3(a) | A refusal, boundary or failure that becomes a scenario and has no test: listed in the PR as uncovered, no new test | 2; Out of scope; Evidence 5 |
| Relayed 3(b) | No shared wording test across the parts: this part proves its scopes by the wording script output filtered to them (zero warnings), searches for the rules the script cannot see, the `okfreq trace` before/after comparison, and a diff check that only requirement files and marker, comment or test-title lines change | Evidence 1 to 4 |
| Relayed 3(c) | A requirement in the wrong scope after the restructure (for example SwRS-CORE-090, TRUST-096, TRUST-097) is left in place and listed in the PR; moving it is a later decision | 2; Out of scope; Evidence 5 |
| Relayed 4 | The wording test must not pin shipped-bundle warnings the rewrite removes. A part that finds such an expectation on one of its requirements moves that case to a prepared text inside the test, the only change to the test it may make; no title is kept imperative to please the test. None is expected here | 6; Evidence 4 |
| Intent | Titles in one third-person form | 1 |
| Intent | Description: one EARS sentence, one SHALL, at most 60 words, the system name as subject | 1 |
| Intent | User needs in the third person ("A writer needs ... so that ..."), nothing in the first person | 1 |
| Intent | Refusals, boundaries and failures as scenarios, not extra SHALLs | 2 |
| Intent | SwRS with several behaviours split: new ids by `okfreq new`, markers moved with the code and tests | 3 |
| Intent | Implementation details moved from titles and descriptions to the verification notes | 1 |
| Intent | Every scenario carries a kind; no use case diagram and no "Rationale" section in a SwRS | 2 |
| Intent | Markers move with any split; verification by `okfreq trace` before and after | 3; Evidence 3 |
| Intent | The wording checks stay advisory warnings in this CR | 6 |
| CR-620, its Q3 | Each `tables` SwRS names the table form it covers: "for a pipe table", "for a list-table", "for any table form" | 1; Evidence 2 |

## What changes

The coder works scope by scope (`frontmatter`, `preview`, `tables`, `trust`), one commit per scope,
then one commit per split if that reads better; commit messages follow
`.agents/guidelines/git-commit-message.guidelines.md`. Every in-force StRS and SwRS (`draft`,
`proposed`, `approved`) of the eight folders is read against the code and tests it cites before it is
reworded: the text says what the extension does today.

### 1. Frontmatter and statement of every requirement

- **Title** (`title` and the `## <title>` heading, made identical): third person, present tense,
  subject first, no final period, at most 70 characters, no imperative, no bare noun phrase, no
  implementation detail. A StRS title names its actor from the glossary's closed list; today
  StRS-LAYOUT-001 ("The preview never scrolls sideways ...") and StRS-TRUST-015 ("The extension
  collects no data ...") name none.
- **Statement** (`description` and the text of `### Normative behavior`, made identical): one EARS
  sentence (When / While / Where / If ... then) with one SHALL, at most 60 words. Subject "Markdown
  OKF Studio"; "the page" or "the host" only in a SwRS whose actor is the page or the host, as the
  glossary defines them. "The Studio SHALL", "the extension SHALL" and "the preview SHALL" are gone
  from these scopes.
- **The 36 requirements whose two texts differ today**: both texts are read before they are made
  one. Each clause that only one of them holds goes to a scenario, to the Verification notes or to
  Related requirements, unless it is already there. Examples: the body of SwRS-TRUST-104 says when
  the sanitizer cache does not answer for a chunk, SwRS-TRUST-002 points to SwRS-TRUST-091, and
  SwRS-LAYOUT-043 defines running text and boxes.
- **Details**: no message name, attribute, class name, setting key, pixel or millisecond value,
  inline code or backticks in `title` or `description`. Each detail removed goes to `### Verification
  notes` (for a StRS, to `### Rationale and constraints`), unless a scenario already carries it;
  nothing is lost. A setting is named in the statement by what it does, its key in the Verification
  notes. What a writer types or presses (a key, a JSON Schema keyword such as those of
  SwRS-FMSCHEMA-046, a table form) is not one of the listed details: it may stay, without backticks.
- **User need** of a StRS (`user_need` and the need in `### Preserved stakeholder intent`, made
  identical): "A <actor> needs <need> so that <benefit>.", the actor from the glossary's list,
  nothing in the first person (no I, me, my, we, our). A need that names two actors today
  (StRS-LAYOUT-003: a writer or team, and a reader) keeps both, the StRS's own actor first. In the 10
  StRS whose two texts differ, what only the section holds is kept in the third person, there or in
  `### Rationale and constraints`.
- **Tables**: every SwRS of `tables` says in its title or statement which table form it covers: "for
  a pipe table", "for a list-table" or "for any table form"; one that covers two named forms names
  both ("for a pipe table or a list-table"). The coder reads the code and tests of each to name the
  form it really covers; many name none today (for example SwRS-TABLE-006, 013, 018, 025, 123).

### 2. Body of every requirement

- A clause removed from a description because it is a refusal, a boundary or a failure becomes a
  scenario `### Scenario S<n> (<kind>): <title>`, unless an existing scenario already says it (then
  the clause is only removed). A new scenario takes the next unused id, with its entry in
  `scenarios:`. A clause that is the rationale of a StRS goes to its `### Rationale and constraints`.
- Every scenario heading has a kind (`nominal`, `boundary`, `refusal`, `failure`) that matches what
  it says; the `scenarios:` entries follow the headings; existing scenario ids keep their numbers.
- A test that already checks a new scenario gets `@tests_req <SwRS-ID>#S<n>` (one line per scenario,
  per "Scenario and path markers"), only when reading the test shows it checks that case; never a
  fragment by guess. A new scenario that no test checks is listed in the PR under "Uncovered
  scenarios" (requirement id, scenario id, title); no new test is written (3(a)).
- Section order per "Structure". A StRS: Normative behavior, Preserved stakeholder intent, Rationale
  and constraints, Use case diagram, Main paths, generated Links. A SwRS: Normative behavior,
  scenarios, Verification notes, then the optional Known issues and Related requirements, then the
  generated Links (108 SwRS reordered today). A note that stands outside these sections (the
  `### Several triggers in one frame (verification note)` of SwRS-LAYOUT-023) joins the Verification
  notes.
- A template comment in the body is removed. Verification notes that hold nothing else get the
  method and criteria read from the tests the SwRS cites.
- A SwRS loses any "Use case diagram" section (SwRS-CORE-090, if it is in `preview` at the base):
  what it explains of the behaviour goes to the Verification notes. A SwRS "Rationale" section, if
  one is found at the base, goes to its StRS's "Rationale and constraints", or to its own
  Verification notes when it is about how the behaviour is checked.
- The StRS `### Main paths` keep their states and citations, except where a split (section 3) or a
  new scenario kind changes what they cite.
- A requirement that reads as belonging to another scope stays where it is, with its id. The PR lists
  it under "Requirements in the wrong scope" with the scope it seems to belong to (3(c)). Candidates:
  SwRS-CORE-090 (the lint of use case diagrams, `delivery`), SwRS-TRUST-096 and 097 (the standalone
  and framed pages, `embed`), any table-rendering SwRS left in `tables`.
- A text found wrong against the code is corrected to what the code does and listed in the PR under
  "Meaning corrected". A behaviour that is a bug stays as it behaves, under "Known issues", and is
  reported to the Chief of Staff for the backlog. No code changes. On an approved StRS, a meaning
  correction is not made (Q3): it is reported in the PR and to the Chief of Staff.

### 3. Splits of SwRS that carry two behaviours

Two distinct observable behaviours make two SwRS; the cases of one behaviour (refusals, boundaries,
failures) stay its scenarios and are never split off ("Granularity"). The coder reads each of the 27
SwRS listed above, and any other whose description, Normative behavior or title joins two outcomes,
decides by that rule from the SwRS and its code, and lists every SwRS read in the PR with "split" or
"one behaviour: clauses made scenarios" and the reason. For example, SwRS-TABLE-122 (a table converts
to another form, or nothing changes and a reason is given) is one behaviour whose refusals are
scenarios.

For each split:

1. The original keeps its id, `uuid`, parents, its main behaviour and the ids of the scenarios it
   keeps (gaps allowed, never reused).
2. Each other behaviour is a new SwRS created with
   `uv run --no-sync --group requirements okfreq new swrs TITLE --description ... --project
   markdown-okf-schema-studio --scope <scope> --derives-from <the same StRS> --lifecycle proposed`,
   in the same scope, never a hand id. Its scenarios are numbered from `S1` in body order. It keeps
   the `depends_on` and `relates_to` of the original that serve it; the two parts `relates_to` each
   other, both directions.
3. Markers follow the scenarios, in the same commit: every `@tests_req <old>#S<n>` (and
   `@accepts_req`, if any targets it) on a moved scenario is rewritten to the new id and fragment; a
   marker without fragment is set to the part or parts whose behaviour the test checks. The new SwRS
   gets its own `@implements_req` at the code that produces its behaviour; the original keeps its
   marker only on code that still produces its behaviour. A marker block keeps at most 3 ids, and
   `scripts/marker-baseline.json` does not grow.
4. Every other citation of the original id that means the moved behaviour follows: Main paths of StRS
   (in any scope), `depends_on`, `relates_to`, Related requirements, comments, test titles, and the
   files listed under "Other facts". The coder searches the repository for the original id. History
   files (`CHANGELOG.md`, `docs/releases-notes/`, past entries of `requirements/tiers/log.md`, the
   id mapping of CR-620) are not edited.
5. A StRS is never split by this CR: StRS-TABLE-002, whose statement does not hold exactly one SHALL,
   is reworded into one.
6. New ids are added only in the four scopes, so `just requirements-ids-check` holds along the chain.

### 4. Approved StRS

The five approved StRS (StRS-CORE-001, StRS-LAYOUT-001, StRS-LAYOUT-003, StRS-TABLE-001,
StRS-TRUST-015 by old id, and any other the mapping places in the four scopes) are reworded under
sections 1 and 2 with their meaning kept: no scenario, criterion or Main path state added, removed or
changed in meaning. This rests on the owner's agreement in `02-answers.md` Q3 ("yes, form only"), per
`project.guidelines.md`, "Approved requirements":

- `approved_by` is set to the owner's email (`owner_email`, else `default_owner_email`) and
  `approved_at` to the date and time of the change (ISO 8601 with its UTC offset);
- the PR body lists them under "Approved requirements changed", with old and new title, description
  and user need side by side;
- the agent that opens the PR requests the owner's review, which comes before the merge.

If one of them cannot reach the rules without a change of meaning, its meaning stays, its remaining
warning is listed in the PR, and the case is reported to the Chief of Staff. It is then the only
accepted exception to Evidence 1.

### 5. Log

One dated entry in `requirements/tiers/log.md` (`## YYYY-MM-DD`,
`### Rewrite of the requirement texts, part 2: frontmatter, preview, tables, trust`): the four scopes
reworded under the guidelines; each split (original id, the scenarios that moved, the new id and its
scenarios, the markers rewritten or added); the approved StRS changed and the agreement they rest on
(this CR's Q3); the "Meaning corrected" and "Known issues" lists; the change to the wording test, if
section 6 made one; the warning counts of Evidence 1. Then `just requirements-update` (generated
fields, Links blocks, indexes, coverage).

### 6. Wording check, and the tests that read requirement files

No change to `scripts/check_requirement_wording.py` nor to the `requirements-lint` recipe: the checks
stay advisory in this CR (the switch of `one-shall` and `description-length` to blocking is part 4).
The four scopes reach zero warnings of every rule; the other scopes' counts do not change except
where a split citation edit touches them.

`test/build/test_check_requirement_wording.py`, read at the base: no change is expected. If it does
expect, on the shipped bundle, a warning for a requirement of the four scopes that this CR removes,
this CR moves that case to a prepared text inside the test that gets exactly that one warning, and
removes that id from the shipped-bundle expectation. That is the only change to a test's content this
CR may make (relayed decision 4).

SwRS-LAYOUT-023 and SwRS-TABLE-122 are reworded like the others. After rewording each, the coder
measures its body and runs `test/core/security/incrementalSanitizeCorpus.test.ts`. No text is padded
to stay above the limit. If a body falls under it, the coder stops on that file and reports to the
Chief of Staff (question 1); the test is not changed without an answer.

## Out of scope

- The other nine scopes (parts 1, 3, 3b, 4), except a citation in them that a split of this CR
  changes (section 3, step 4); the switch of the wording checks to blocking (part 4); the
  shipped-bundle expectations of the wording test on StRS-LIFE-025 (part 4) and SwRS-REVIEW-252..255
  (part 3b).
- Moving a requirement to another scope, changing a scope, a token or the mapping (3(c)).
- Any change of behaviour, code (other than marker lines, comments and test titles that cite a split
  id), test assertion, setting or UI; any new test, including for an uncovered new scenario (3(a),
  3(b)). The one exception is the fallback change of the wording test in section 6.
- The guidelines, the glossary (except a split id it cites) and the wording script; a gap found in
  them is reported.
- Near-duplicates, export consolidation and odd parents (restructure audit D4 to D6).

## Evidence

All at the head under test, on the shipped files; the PR quotes each command and its output.

1. **Wording check clean in the four scopes.** `just requirements-lint` passes. The lines of
   `scripts/check_requirement_wording.py` (its default run) whose path is under
   `requirements/tiers/{strs,swrs}/{frontmatter,preview,tables,trust}/`: none, for every rule. The PR
   also quotes the warning count per rule for the whole bundle at the base and at the head: the four
   scopes go to 0, the other scopes' counts do not grow.
2. **Rules the script cannot see**, each a search of the eight folders, quoted with its result:
   - every `description` holds "Markdown OKF Studio SHALL", "the page SHALL" or "the host SHALL", and
     none holds "the Studio SHALL", "the extension SHALL" or "the preview SHALL";
   - no setting key (`markdownOkfSchemaStudio.`), no `data-` attribute and no message name of the
     protocol in a `title` or `description`; each other camelCase word found is listed with the
     reason it stays;
   - every StRS `user_need` starts with "A " or "An " followed by an actor of the glossary and holds
     "needs" and "so that"; no first-person word (I, me, my, we, our) in a `user_need` or a
     "Preserved stakeholder intent" section, which holds the `user_need` text;
   - no SwRS scenario heading without a kind (`### Scenario S<n>:`), no `### Use case diagram` and no
     `### Rationale` in a SwRS;
   - in every SwRS, `### Verification notes` comes before `### Known issues` and
     `### Related requirements`, and no template comment is left; in every StRS, the order of
     section 2;
   - every StRS and SwRS has `title` equal to its `## ` heading and `description` equal to its
     Normative behavior text, line breaks aside;
   - in `tables`, every SwRS title or description holds "pipe table", "list-table" or "any table
     form".
3. **No marker lost, by trace.** `uv run --no-sync --group requirements okfreq trace requirements
   --json` at the base and at the head. For every requirement not split, in every scope, the sets of
   implementing, testing and accepting files and the count of marker lines per verb and fragment are
   equal, apart from the `@tests_req` lines added on existing tests for new scenarios (section 2),
   each listed. For each split, a table: base scenarios and marker counts of the original against the
   head counts of the original plus its new parts, each fragment followed to its new id; the only
   differences are the added `@implements_req` lines of the new parts and those listed `@tests_req`
   lines. `just check-markers` passes with no growth of `scripts/marker-baseline.json`;
   `okfreq validate --check-links --project-root .` passes.
4. **No behaviour change.** `git diff --name-only <base>...HEAD` lists only:
   - requirement files of the four scopes;
   - generated fields and Links blocks of other requirement files (from `just requirements-update`);
   - Main paths, `depends_on`, `relates_to` or Related requirements of other requirements that cite a
     split id (each listed);
   - `requirements/tiers/log.md` and the generated indexes;
   - source, test, doc, glossary, skill or script files whose `git diff -U0` changes only marker
     lines, comments, test titles or citations of a split id;
   - only in the fallback case of section 6, `test/build/test_check_requirement_wording.py`, whose
     `git diff -U0` the PR quotes.
5. **Decisions listed.** The PR lists: per scope, each requirement with its old and new title and
   statement (a generated table is fine); for each of the 36 requirements whose two texts differed,
   where each extra clause went; every SwRS read under section 3 with "split" or "one behaviour" and
   the reason, and for each split its scenarios, where each went and the `relates_to` pair; the table
   form of each `tables` SwRS; the "Uncovered scenarios", "Meaning corrected", "Known issues" and
   "Requirements in the wrong scope" lists (each may be empty, and says so); whether the wording test
   was left untouched or took the fallback change.
6. **Approved StRS.** The PR section "Approved requirements changed" (section 4), with `approved_by`
   and `approved_at` set at the head (`okfreq validate` passes) and the owner's review requested on
   the PR before the merge.
7. **Gate.** `just requirements-ids-check` (against the refs in flight at push time), `just check`
   and `just preflight` (on Windows the static and security stages) pass. The runs of
   `test/build/test_check_requirement_wording.py` and
   `test/core/security/incrementalSanitizeCorpus.test.ts` at the head are part of it; the PR quotes
   the body length of SwRS-LAYOUT-023 and SwRS-TABLE-122 at the base and at the head.

## Questions for the Chief of Staff

1. **If SwRS-LAYOUT-023 or SwRS-TABLE-122 becomes shorter than 16,384 characters, what does the
   render corpus use instead?** Moving details out of a statement keeps the body's length, but
   removing repeated clauses or splitting one of them can use up the margin of about 800 characters,
   and `incrementalSanitizeCorpus.test.ts` then fails. The answers allow no test change but the
   wording test's. Proposed: allow one more, in `test/core/render/incrementalCorpus.ts`: replace that
   file's path with another repository Markdown file the renderer splits or, if there is none, with a
   frozen copy of the text under `test/fixtures/`, the assertions unchanged. Until this is answered,
   section 6 says stop and report.
