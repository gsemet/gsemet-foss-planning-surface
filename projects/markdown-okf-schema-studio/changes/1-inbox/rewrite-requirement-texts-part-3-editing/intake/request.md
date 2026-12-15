# Rewrite requirement texts, part 3: editing, review

Relayed on the owner's order from the Chief of Staff of a stray local planning folder (`.agents/changes/` of the repository, `1-inbox/rewrite-requirement-texts-part-3-editing`); nothing here was ever run on this surface. Read the text below whole; the specification was written and critiqued there, judge it again before use.

Order: runs after the CR `restructure-requirements-pure-gfm-scope` (this relay's first item).

## Intent

# Rewrite requirement texts, part 3: editing, review

Rewrite the in-force requirements of the scopes below so they follow the requirements guidelines delivered by the restructure CR (restructure-requirements-pure-gfm-scope-): titles in one third-person form; descriptions as one EARS sentence with a single SHALL (60 words at most) and the system name chosen by the owner as subject; user needs in the third person ("A writer needs ... so that ..."), nothing in the first person; refusals, boundaries and failures as scenarios, not extra SHALLs; SwRS that carry several behaviours split (new IDs by `okfreq new`, markers moved with the code and tests); implementation details (message names, attributes, pixels, milliseconds, code) moved from titles and descriptions to the verification notes; every scenario carries a kind; no use case diagram in a SwRS; no "Rationale" section in a SwRS (moved to the StRS or to the verification notes).

Constraint: markers (@implements_req / @tests_req / @accepts_req) move with any split or renumbering; verification by `okfreq trace` counts before and after; approved StRS follow the owner's agreement recorded in the restructure CR. The wording checks stay advisory warnings in this CR unless stated below.

Why four CRs: the owner asked (2026-12-15) to cut the rewrite of about 100 StRS and 560 SwRS into several reviewable CRs, all in the running batch batch-01, one after the other in a stack. Parts: 1 syntax scopes (gfm, markdown-extensions, myst, diagrams); 2 frontmatter, preview, tables, trust; 3 editing, review; 4 workspace, embed, delivery and the switch of the wording checks to blocking.

This CR: part 3 of 4. Scopes: editing, review.

Depends on: part 2 of the rewrite (rewrite-requirement-texts-part-2...).


## Answers

Short name: `req-rewrite-3`

1. req-rewrite-3-Q1: **Destination and split.** Owner: running batch batch-01, cut into several CRs (part 3 of four, see 01-intent.md). Destination: running batch batch-01.
2. req-rewrite-Q2: **Approved StRS.** Owner: yes, form only. The rewrite may reword approved StRS (same meaning, new form); the CR lists each approved StRS it changed in the PR body for the owner's review before the merge. The agreement is recorded here as the project guideline "Approved requirements" asks.
3. Griller's decisions on the writers' questions (routine gaps, said to the owner): (a) a refusal, boundary or failure that becomes a scenario and has no test: the PR lists it as uncovered, no new test (behaviour unchanged, constitution); (b) no shared wording test across the four parts: each part proves its scopes by the wording script output filtered to them (zero warnings), searches for the rules the script cannot see (subject name, third-person needs, scenario kinds, section order), the `okfreq trace` before/after comparison, and a diff check that only requirement files and marker, comment or test-title lines change; (c) a requirement that sits in the wrong scope after the restructure is left in place and listed in the PR (for example SwRS-CORE-090, TRUST-096 and TRUST-097 for `preview`/`trust`); moving it is a later decision, not this CR's.
4. Griller's decision (routine gap, said to the owner): the restructure CR's test `test/build/test_check_requirement_wording.py` must not hard-code warnings of the shipped bundle that the rewrite removes (the imperative titles of StRS-LIFE-025 and SwRS-REVIEW-252..255 under their new ids). The Chief of Staff is asked to have CR-101 use prepared texts for those cases from the start (option b). Whatever CR-101 does, a rewrite part that finds such a shipped-bundle expectation in the test moves that case to a prepared text inside the test, the only change to the test it may make (option a as the fallback); the four titles are reworded as planned, never kept imperative to please the test.


## Change specification (as written there)

# Rewrite requirement texts, part 3: editing, review

Short name: `req-rewrite-3`. Part 3 of 4 of the rewrite of the requirement texts, in the running
batch `batch-01` (Q1), one after the other in a stack: part 1
`rewrite-requirement-texts-under-the-new-` (gfm, markdown-extensions, myst, diagrams), part 2
`rewrite-requirement-texts-part-2-frontma` (frontmatter, preview, tables, trust), this CR, part 4
`rewrite-requirement-texts-part-4-workspa` (workspace, embed, delivery, and the switch of the
wording checks to blocking). All four come after the restructure CR
`restructure-requirements-pure-gfm-scope-` (CR-101, short name `req-restructure`), which delivers
the scopes, the new ids, the guidelines and the wording check this CR applies. This CR's base is
part 2's branch head (or `main` once part 2 has merged).

## Goal

Every in-force requirement of the scopes `editing` (token `EDIT`) and `review` (token `REVIEW`)
reads the way the requirements guidelines delivered by the restructure CR say: a person or an agent
who opens one of them finds a short third-person title, one statement with one SHALL and "Markdown
OKF Studio" as its subject, a user need in the third person, the cases of the behaviour as
scenarios with their kind, and the implementation details (message names, attributes, setting
keys, pixels, milliseconds, code) in the verification notes, not in the title or the statement. A
SwRS that holds two behaviours becomes two SwRS. Nothing the extension does changes: only the
texts, and the markers that follow a split.

Folders: `requirements/tiers/strs/editing/`, `requirements/tiers/swrs/editing/`,
`requirements/tiers/strs/review/`, `requirements/tiers/swrs/review/`.

## What this specification relies on

Read on `main` at `abe058dd` (2026-12-15), before the restructure CR merges (its branch has no
commit yet). Ids below are the old ones, shortened (`<tier>-<token>-<n>`); the coder reads every new
id from `requirements/id-mapping-2026-12.csv` (and its `.md`), delivered by the restructure CR, at
the base.

- The restructure CR delivers: the 13 scopes and their ids; the id mapping; the sections "Scopes",
  "Identifiers", "StRS or SwRS", "Structure", "Actors", "Statement", "User need", "Title" and
  "Examples to follow" of `requirements/guidelines/project.guidelines.md`; the glossary entries
  "Markdown OKF Studio", "the page", "the host" and the actors in `.agents/glossary/common.md`;
  `scripts/check_requirement_wording.py`, run by `just requirements-lint`, which warns
  `<path>: <id>: <rule>: <detail>` for the rules `one-shall`, `description-length`,
  `implementation-detail`, `title-length`, `title-imperative` and exits 0 unless `--strict`; and
  `test/build/test_check_requirement_wording.py`. Its specification (Evidence 4, as read on
  2026-12-15) has that test assert on the shipped bundle that the imperative titles of
  StRS-LIFE-025 and SwRS-REVIEW-252..255 (under their new ids) each get a `title-imperative`
  warning; `02-answers.md` 4 asks the Chief of Staff to have CR-101 put those cases on prepared
  texts from the start instead (section 6 covers both outcomes). Where the merged guidelines say
  more or otherwise than this specification, the guidelines win and the PR says so.
- The two scopes take from these old scopes (restructure spec, sections 1 and 2): `editing` from
  `block-editing`, `palette-slash`, StRS-GFM-003 (moved from `gfm`) and the `editing` part of the
  split SwRS-GFM-021 (written by the restructure CR); `review` from `review-annotations`. The
  embed requirements leave them for `embed` (part 4): SwRS-BLOCK-287, 288, 289 and SwRS-REVIEW-256.
  The scope at the base decides which requirement is in this CR.
- In force in those old scopes, without the named moves: about 27 StRS (block-editing 9,
  palette-slash 9, review-annotations 8, StRS-GFM-003 1) and 209 SwRS (block-editing 70,
  palette-slash 62, review-annotations 76, the `editing` part of SwRS-GFM-021 1). This is the
  largest of the four parts.
- What the wording rules see today in them (a rough read-only count; the script is the reference):
  - a description with no SHALL or more than one: 50 SwRS (BLOCK-004, 109, 259, 261, 263, 271,
    278..286, 290, 291; PALETTE-114, 272; REVIEW-003, 006, 012, 049, 054, 119, 152, 215, 217, 218,
    220..222, 225, 227, 229, 232..234, 237..240, 242..246, 248..250, 252, 257) and 1 StRS
    (StRS-BLOCK-011, approved);
  - a description of more than 60 words: about 92 SwRS and 17 StRS;
  - a title of more than 70 characters: about 78 SwRS and 9 StRS;
  - backticks, pixels or milliseconds in a title or description: about 12 SwRS (BLOCK-014;
    PALETTE-115, 125, 127, 132, 133, 136, 256; REVIEW-167, 207, 232, 234); setting keys written in
    full in a description (for example SwRS-BLOCK-278, `markdownOkfSchemaStudio.preview.rawCopy.balanceEdges`)
    are an implementation detail too, even where the script does not see them;
  - imperative titles: SwRS-REVIEW-252 ("Change the frames of an image comment"), 253, 254, 255;
  - a first-person user need: all 26 StRS of the three old scopes;
  - "the Studio", "the extension" or "the preview" as subject: every StRS and about 116 SwRS
    (61 of the 62 `palette-slash` SwRS); "the page SHALL" in some SwRS (for example
    SwRS-BLOCK-278) whose actor may not be the page;
  - a scenario heading without a kind: 22 SwRS (BLOCK-264..286, except 270), with lowercase
    scenario titles (for example SwRS-BLOCK-278, "### Scenario S1: setting off");
  - a SwRS with a "Use case diagram": none;
  - a SwRS with a "Rationale" section: 2, the two named by the restructure CR (25c):
    SwRS-REVIEW-231 (the calibration of the performance maxima: runs, medians, margins) and
    SwRS-BLOCK-047 (an owner decision of 2026-10-29: a window blur commits and closes the open
    editor by design);
  - Known issues or Related requirements before the Verification notes: about 125 SwRS;
  - Verification notes left as the template comment (for example SwRS-BLOCK-278).
- Approved StRS in these scopes (8): StRS-BLOCK-003, BLOCK-011, BLOCK-025, PALETTE-015,
  REVIEW-001, REVIEW-003, REVIEW-012, REVIEW-015, re-approved by the restructure CR (its Q8). The
  coder checks the mapping for any other approved StRS placed in the two scopes. StRS-GFM-003 is
  not approved. Every other requirement of the two scopes is `proposed` or `draft`.
- Ids of these old scopes cited outside `requirements/`, `src/` and `test/` (besides the history
  files): `.agents/glossary/common.md`, `.agents/guidelines/ci.guidelines.md`,
  `.github/workflows/ci.yml` (a comment above the `perf` job, SwRS-REVIEW-231), `CONTRIBUTING.md`,
  `docs/VISION.md`, three `docs/demo-video/clips/*/clip.md`, `skills/review/SKILL.md`,
  `skills/review/scripts/comment.py`, `skills/review/scripts/watch.py`.
  `test/build/perfKpi.test.ts` reads the path of SwRS-REVIEW-231.
- `test/site/requirementsViewer/model.ts` `EXAMPLE_SWRS_ID` names the `editing` part of
  SwRS-GFM-021 (restructure 25d): a split here keeps the original's id, so that constant does not
  change.
- Rules that hold, unchanged by this CR: constitution section 1 (requirements say what the
  extension does today, checked against the source and tests; a known bug is specified as it
  behaves, "Known issue: ..."; markers move with the code in the same commit; ids by `okfreq new`
  only); `requirements.guidelines.md` ("Granularity": one SwRS is one observable behaviour with all
  its scenarios, nominal, refusals and boundaries); `project.guidelines.md` ("Scenarios of a SwRS":
  scenario ids start at `S1` in body order, are never reused, gaps allowed; "Scenario and path
  markers"; "Marker placement": at most 3 ids per marker block; "Approved requirements"; "During a
  change").

## Decisions carried

| Source | Decision | Where |
| --- | --- | --- |
| `02-answers.md` Q1 | Running batch `batch-01`; this CR is part 3 of four (editing, review), after part 2 | Goal; whole specification |
| `02-answers.md` Q2 | Owner: yes, form only. The rewrite may reword approved StRS (same meaning, new form); the PR lists each approved StRS changed for the owner's review before the merge. This is the recorded agreement "Approved requirements" asks for | 4; Evidence 6 |
| `02-answers.md` 3(a) | A refusal, boundary or failure that becomes a scenario and has no test: listed in the PR as uncovered, no new test | 2; Out of scope; Evidence 5 |
| `02-answers.md` 3(b) | No shared wording test across the four parts: this part proves its scopes by the wording script output filtered to them (zero warnings), searches for the rules the script cannot see (subject name, third-person needs, scenario kinds, section order), the `okfreq trace` before/after comparison, and a diff check that only requirement files and marker, comment or test-title lines change | Evidence 1..4 |
| `02-answers.md` 3(c) | A requirement in the wrong scope after the restructure is left in place and listed in the PR; moving it is a later decision | 2; Out of scope; Evidence 5 |
| `02-answers.md` 4 | The restructure's test must not pin shipped-bundle warnings the rewrite removes; the Chief of Staff asks CR-101 to use prepared texts for them (option b). Fallback (option a): a shipped-bundle expectation found in the test for SwRS-REVIEW-252..255 is moved by this CR to a prepared text inside the test, the only change to the test it may make. The four titles are reworded as planned, never kept imperative to please the test | 1; 6; Out of scope; Evidence 4, 7 |
| Intent | Titles in one third-person form | 1 |
| Intent | Description: one EARS sentence, one SHALL, at most 60 words, subject "Markdown OKF Studio" | 1 |
| Intent | User needs in the third person ("A writer needs ... so that ..."), nothing in the first person | 1 |
| Intent | Refusals, boundaries and failures as scenarios, not extra SHALLs | 2 |
| Intent | SwRS with several behaviours split: new ids by `okfreq new`, markers moved with the code and tests | 3 |
| Intent | Implementation details (message names, attributes, pixels, milliseconds, code) moved from titles and descriptions to the verification notes | 1 |
| Intent | Every scenario carries a kind; no use case diagram in a SwRS | 2 |
| Intent; restructure 25c (left to this part) | No "Rationale" section in a SwRS: those of SwRS-REVIEW-231 and SwRS-BLOCK-047 move to the StRS or to the Verification notes | 2 |
| Intent | Markers move with any split; verification by `okfreq trace` before and after | 3; Evidence 3 |
| Intent | The wording checks stay advisory warnings in this CR | 6 |

## What changes

The coder works scope by scope, one commit per old source scope inside `editing` if that reads
better (`block-editing`, then `palette-slash`, then StRS-GFM-003 and the `editing` part of
SwRS-GFM-021), then `review`, then one commit per split; commit messages follow
`.agents/guidelines/git-commit-message.guidelines.md`. Every in-force StRS and SwRS (`draft`,
`proposed`, `approved`) under the four folders is read against the code and tests it cites before
it is reworded: the text says what the extension does today.

### 1. Frontmatter and statement of every requirement

- `title` (and the `## <title>` heading of the body, kept identical): third person, present tense,
  subject first, no final period, at most 70 characters, no imperative, no bare noun phrase, no
  implementation detail. A StRS title names its actor from the glossary's closed list (writer,
  reader, reviewer, agent, host application developer): `review` StRS name the reviewer or the
  writer, as the use case says. The four imperative titles SwRS-REVIEW-252..255 become third-person
  titles (for example "A writer changes the frames of an image comment" or "The frames of an image
  comment change from its thread", whichever the behaviour reads as), whatever the restructure's
  wording test asserts at the base (`02-answers.md` 4; section 6).
- `description` (and the text of `### Normative behavior`, kept identical): one EARS sentence
  (When / While / Where / If ... then) with one SHALL, at most 60 words. Subject "Markdown OKF
  Studio"; "the page" or "the host" only in a SwRS whose actor is the page or the host, as the
  glossary defines them (each "the page SHALL" of today is checked against that definition). "The
  Studio SHALL", "the extension SHALL" and "the preview SHALL" are gone from these scopes.
- No message name, attribute, class name, setting key, pixel or millisecond value, inline code or
  backticks in `title` or `description`. Each detail removed goes to `### Verification notes` of the
  SwRS (for a StRS, to `### Rationale and constraints`), unless a scenario already carries it;
  nothing is lost. A setting is named in the statement by what it does ("the opt-in setting that
  balances the edges of a raw copy"), its key in the Verification notes. Verification notes that
  are only the template comment get the method and criteria read from the tests the SwRS cites.
- StRS `user_need` (and `### Preserved stakeholder intent`, kept identical): "A <actor> needs
  <need> so that <benefit>.", the actor from the glossary's list, nothing in the first person (no
  I, me, my, we, our). A need that names two actors today keeps both, in the third person, the
  StRS's own actor first.

### 2. Body of every requirement

- A clause removed from a description because it is a refusal, a boundary or a failure becomes a
  scenario `### Scenario S<n> (<kind>): <title>`, unless an existing scenario already says it (then
  the clause is only removed). A new scenario takes the next unused id, in body order, with its
  entry in `scenarios:`. A clause that is the rationale of a StRS goes to its
  `### Rationale and constraints`.
- Every scenario heading has a kind (`nominal`, `boundary`, `refusal`, `failure`) that matches what
  it says; the 22 SwRS of `block-editing` without kinds today get them, their scenario titles
  starting with a capital letter like the others; the `scenarios:` entries follow the headings;
  existing scenario ids keep their numbers.
- A test that already checks a new scenario gets `@tests_req <SwRS-ID>#S<n>` (one line per
  scenario, per "Scenario and path markers"), only when reading the test shows it checks that case;
  never a fragment by guess. A new scenario that no test checks is listed in the PR under
  "Uncovered scenarios" (requirement id, scenario id, title); no new test is written (3(a)).
- Section order per "Structure": a StRS: Normative behavior, Preserved stakeholder intent,
  Rationale and constraints, Use case diagram, Main paths, generated Links; a SwRS: Normative
  behavior, scenarios, Verification notes, then the optional Known issues and Related
  requirements, then the generated Links.
- The two SwRS "Rationale" sections go, by the "Structure" rule (a SwRS rationale goes to its
  StRS's "Rationale and constraints", or to its Verification notes when it is about how the
  behaviour is checked):
  - SwRS-REVIEW-231: the calibration of its maxima (the three CI runs, medians, margins and
    headroom) is about how the behaviour is checked; it goes to its Verification notes. Its parent
    StRS-REVIEW-003 is approved and is not touched for it.
  - SwRS-BLOCK-047: the owner decision of 2026-10-29 (a window blur commits and closes the open
    editor, by design) says why a behaviour is intended; it goes to `### Rationale and constraints`
    of the parent whose use case it bounds (StRS-BLOCK-006, not approved; or StRS-PALETTE-005 or
    013 if reading shows it belongs there), and the Verification notes of SwRS-BLOCK-047 keep one
    line saying the window-blur row is intended behaviour, citing that StRS.
- The StRS `### Main paths` keep their states and citations, except where a split (section 3) or a
  new scenario kind changes what they cite.
- A requirement of the two scopes that reads as belonging to another scope stays where it is, with
  its id; the PR lists it under "Requirements in the wrong scope" with the scope it seems to belong
  to (3(c)). Candidates to read: SwRS-REVIEW-232, 233, 234 (the review skill's watcher, comment CLI
  and self-containment: an agent skill, possibly `delivery` as the writing skill is); SwRS-REVIEW-231
  (a performance budget, possibly `preview`); SwRS-BLOCK-278 and other raw-copy SwRS (copy from the
  rendered page, possibly `preview`).
- A text found wrong against the code is corrected to what the code does and listed in the PR under
  "Meaning corrected"; a behaviour that is a bug stays as it behaves, under "Known issues", and is
  reported to the Chief of Staff for the backlog. No code changes. On an approved StRS, a meaning
  correction is not made (Q2 is form only): it is reported in the PR and to the Chief of Staff.

### 3. Splits of SwRS that carry two behaviours

Two distinct observable behaviours make two SwRS; the cases of one behaviour (refusals,
boundaries, failures) stay its scenarios and are never split off ("Granularity"). The coder reads
each SwRS of the 50 listed above, and any other whose description or title joins two outcomes (for
example SwRS-REVIEW-218, "Escape or a press outside closes a comment editor and asks before ...";
SwRS-REVIEW-228, "A comment action edits the open document as one undo step and writes no ...";
SwRS-REVIEW-234, "The review skill declares its two forms and stays self-contained"), decides by
that rule from the SwRS and its code, and lists every SwRS read in the PR with "split" or "one
behaviour: clauses made scenarios" and the reason. For example SwRS-BLOCK-278 (setting on: the copy
balances the edges; setting off, unset or not a boolean: the copy is verbatim) is one behaviour
whose off case is a scenario.

For each split:

1. The original keeps its id, `uuid`, parents, its main behaviour and the ids of the scenarios it
   keeps (gaps allowed, never reused).
2. Each other behaviour is a new SwRS created with
   `uv run --no-sync --group requirements okfreq new swrs TITLE --description ... --project
   markdown-okf-schema-studio --scope <editing|review> --derives-from <the same StRS> --lifecycle
   proposed`, in the same scope, never a hand id; its scenarios are numbered from `S1` in body
   order; it keeps the `depends_on` of the original that serve it; the two parts `relates_to` each
   other, both directions.
3. Markers follow the scenarios, in the same commit: every `@tests_req <old>#S<n>` (and
   `@accepts_req`, if any targets it) on a moved scenario is rewritten to the new id and fragment;
   a marker without fragment is set to the part or parts whose behaviour the test checks. The new
   SwRS gets its own `@implements_req` at the code that produces its behaviour (the original keeps
   its marker only on code that still produces its behaviour), within the 3-id cap of a marker
   block; `scripts/marker-baseline.json` does not grow.
4. Every other citation of the original id that means the moved behaviour follows: Main paths of
   StRS (in any scope), `depends_on`, `relates_to`, Related requirements, comments, test titles, and
   the lines of the files listed in "What this specification relies on" that name it (the comment
   of `.github/workflows/ci.yml` included, a comment only; `skills/review/` included, citations
   only); the coder searches the repository for the original id. History files (`CHANGELOG.md`,
   `docs/releases-notes/`, past entries of `requirements/tiers/log.md`, the restructure's id
   mapping) are not edited.
5. A StRS is never split by this CR: StRS-BLOCK-011, whose statement does not hold exactly one
   SHALL, is reworded into one, its meaning kept (section 4).
6. New ids are added only in `editing` and `review`, so `just requirements-ids-check` holds along
   the stack.

### 4. Approved StRS

The eight approved StRS (StRS-BLOCK-003, BLOCK-011, BLOCK-025, PALETTE-015, REVIEW-001,
REVIEW-003, REVIEW-012, REVIEW-015 by old id, and any other the mapping places in the two scopes)
are reworded under sections 1 and 2 with their meaning kept: no scenario, criterion or Main path
state added, removed or changed in meaning. This rests on the owner's agreement recorded in
`02-answers.md` Q2 ("yes, form only"), per `project.guidelines.md`, "Approved requirements":
`approved_by` the owner's email (`owner_email`, else `default_owner_email`), `approved_at` the date
and time of the change (ISO 8601 with its UTC offset); the PR body lists them under "Approved
requirements changed" with old and new title, description and user need side by side, and the
agent that opens the PR requests the owner's review before the merge. If one of them cannot reach
the rules without a change of meaning, its meaning stays, its remaining warning is listed in the
PR, and the case is reported to the Chief of Staff.

### 5. Log

One dated entry in `requirements/tiers/log.md` (`## YYYY-MM-DD`,
`### Rewrite of the requirement texts, part 3: editing, review`): the two scopes reworded under the
guidelines; the two "Rationale" sections moved and where; each split (original id, the scenarios
that moved, the new id and its scenarios, the markers rewritten or added); the approved StRS
changed and the agreement they rest on (this CR's Q2); the "Meaning corrected" and "Known issues"
lists; the change to the wording test, if section 6 made one; the warning counts of Evidence 1.
Then `just requirements-update` (generated fields, Links blocks, indexes, coverage).

### 6. Wording check and its test

No change to `scripts/check_requirement_wording.py` nor to the `requirements-lint` recipe: the
checks stay advisory in this CR (the switch of `one-shall` and `description-length` to blocking is
part 4). The two scopes reach zero warnings of every rule; the other scopes' counts do not change
except where a split citation edit touches them.

`test/build/test_check_requirement_wording.py` (`02-answers.md` 4), read at the base:

- If it already checks the `title-imperative` rule on a prepared text and expects no
  shipped-bundle `title-imperative` warning for SwRS-REVIEW-252..255 (CR-101 did option b), this
  CR does not touch the test.
- If it expects, on the shipped bundle, a `title-imperative` warning for any of
  SwRS-REVIEW-252..255 (under their new ids), this CR moves that case to a prepared text inside
  the test: a requirement text with an imperative title (for example "Change the frames of an image
  comment"), written in the test the way its other prepared texts are, that gets exactly one
  `title-imperative` warning; and it removes those four ids from the shipped-bundle expectation.
  That is the only change to the test: no other assertion, prepared text or shipped-bundle
  expectation changes. An expectation on StRS-LIFE-025 (`embed`, part 4) stays as it is: part 4
  handles it the same way. If the test's shipped-bundle expectation would then hold no imperative
  title at all, the test still runs the script on the shipped bundle and keeps its other
  assertions there.
- In both cases the four titles are reworded (section 1); none stays imperative so that the test
  passes.

## Out of scope

- The other eleven scopes (parts 1, 2, 4), except a citation in them that a split of this CR
  changes (section 3, step 4); the embed requirements SwRS-BLOCK-287..289 and SwRS-REVIEW-256 (part
  4, `embed`); the switch of the wording checks to blocking (part 4); the shipped-bundle
  expectation on StRS-LIFE-025 in the wording test (part 4).
- Moving a requirement to another scope, changing a scope, a token or the mapping (3(c)).
- Any change of behaviour, code (other than marker lines, comments and test titles that cite a
  split id), test assertion, setting or UI; any new test, including for an uncovered new scenario
  (3(a), 3(b)); the one exception is the fallback change of the wording test in section 6
  (`02-answers.md` 4).
- The guidelines, the glossary and the wording script; a gap found in them is reported.
- Near-duplicates, export consolidation and odd parents (restructure audit D4..D6).

## Evidence

All at the head under test, on the shipped files; each command and its output is quoted in the PR.

1. **Wording check clean in the two scopes.** `just requirements-lint` passes; the lines of
   `scripts/check_requirement_wording.py` (its default run) whose path is under
   `requirements/tiers/{strs,swrs}/{editing,review}/`: none, for every rule. The PR also quotes the
   warning count per rule for the whole bundle at the base and at the head: the two scopes go to 0,
   the other scopes' counts do not grow.
2. **Rules the script cannot see**, each a search of the four folders, quoted with its result:
   - no `description` without "Markdown OKF Studio SHALL", "the page SHALL" or "the host SHALL",
     and no "the Studio SHALL", "the extension SHALL", "the preview SHALL";
   - no setting key (`markdownOkfSchemaStudio.`) in a `title` or `description`;
   - every StRS `user_need` starts with "A " followed by an actor of the glossary and holds "needs"
     and "so that"; no first-person word (I, me, my, we, our) in a `user_need` or a "Preserved
     stakeholder intent" section;
   - no SwRS scenario heading without a kind (`### Scenario S<n>:`), no `### Use case diagram` and
     no `### Rationale` in a SwRS (SwRS-REVIEW-231 and SwRS-BLOCK-047 included, with the moved text
     found at its new place);
   - section order: in every SwRS, `### Verification notes` comes before `### Known issues` and
     `### Related requirements`, and is not only the template comment; in every StRS, the order of
     section 2;
   - every StRS and SwRS has `title` equal to its `## ` heading and `description` equal to its
     Normative behavior text.
3. **No marker lost, by trace.** `uv run --no-sync --group requirements okfreq trace requirements
   --json` at the base and at the head. For every requirement not split, in every scope, the sets
   of implementing, testing and accepting files and the count of marker lines per verb and fragment
   are equal. For each split, a table: base scenarios and marker counts of the original against the
   head counts of the original plus its new parts, each fragment followed to its new id; the only
   differences are the added `@implements_req` lines of the new parts and the `@tests_req` lines
   added on existing tests for new scenarios (section 2), each listed. `just check-markers` passes
   with no growth of `scripts/marker-baseline.json`; `okfreq validate --check-links --project-root
   .` passes.
4. **No behaviour change.** `git diff --name-only <base>...HEAD` lists only: requirement files of
   the two scopes; the StRS that receives the rationale of SwRS-BLOCK-047 (in `editing`);
   generated fields and Links blocks of other requirement files (from `just requirements-update`);
   Main paths, `depends_on`, `relates_to` or Related requirements of other requirements that cite a
   split id (each listed); `requirements/tiers/log.md` and the generated indexes; source, test,
   doc, skill, script or workflow files whose `git diff -U0` changes only marker lines, comments or
   test titles that cite a split id; and, only in the fallback case of section 6,
   `test/build/test_check_requirement_wording.py`, whose `git diff -U0` the PR quotes: the four
   SwRS-REVIEW-252..255 ids gone from the shipped-bundle expectation and one prepared imperative
   title added with its one `title-imperative` warning, nothing else.
5. **Decisions listed.** The PR lists: per scope, each requirement with its old and new title and
   statement (a generated table is fine); every SwRS read under section 3 with "split" or "one
   behaviour" and the reason, and for each split its scenarios, where each went and the
   `relates_to` pair; the two "Rationale" sections and where each went; the "Uncovered scenarios",
   "Meaning corrected", "Known issues" and "Requirements in the wrong scope" lists (each may be
   empty, and says so); which case of section 6 held at the base (test untouched, or the fallback
   change made).
6. **Approved StRS.** The PR section "Approved requirements changed" (section 4), with
   `approved_by` and `approved_at` set at the head (`okfreq validate` passes) and the owner's
   review requested on the PR before the merge.
7. **Gate.** `just requirements-ids-check` (against the refs in flight at push time), `just check`
   and `just preflight` (on Windows the static and security stages) pass; the run of
   `test/build/test_check_requirement_wording.py` on the shipped bundle at the head is part of it,
   and passes with SwRS-REVIEW-252..255 under their third-person titles and no `title-imperative`
   warning for them in the script's output on the shipped bundle.

## Questions for the Chief of Staff

None. The question of the earlier draft (the wording test pinning SwRS-REVIEW-252..255 as
imperative) is decided by `02-answers.md` 4 (section 6).

