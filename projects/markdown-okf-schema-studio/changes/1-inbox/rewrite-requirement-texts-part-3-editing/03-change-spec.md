# Rewrite requirement texts, part 3: editing

Short name: `req-rewrite-3`. Destination: running batch `batch-15` (`02-answers.md` Q3). One CR of
the rewrite of the requirement texts, which runs as a chain of CRs, each on the branch of the one
before: the restructure CR `restructure-requirements-pure-gfm-scope` (`req-restructure`, which
delivers the scopes, the new ids, the guidelines and the wording check this CR applies); part 1
`rewrite-requirement-texts-under-the-new-` (gfm, markdown-extensions, myst, diagrams); part 2
`rewrite-requirement-texts-part-2-frontma` (frontmatter, preview, tables, trust); this CR (scope
`editing`); part 3b `rewrite-requirement-texts-part-3b-review` (scope `review`, cut from this CR by
`02-answers.md` Q1); part 4 `rewrite-requirement-texts-part-4-workspa` (workspace, embed, delivery,
and the switch of the wording checks to blocking). This CR's base is part 2's branch head, or `main`
once part 2 has merged.

The relayed specification in `intake/request.md` covered `editing` and `review` together. This
specification applies it to `editing` alone (`01-intent.md`): what is about `review` alone (the
titles of SwRS-REVIEW-252..255, the Rationale of SwRS-REVIEW-231, the review candidates for the
wrong scope, the eight-StRS approved list) is part 3b's.

## Goal

Every in-force requirement of the scope `editing` (token `EDIT`) reads the way the requirements
guidelines delivered by the restructure CR say: a person or an agent who opens one of them finds a
short third-person title, one statement with one SHALL and "Markdown OKF Studio" as its subject, a
user need in the third person, the cases of the behaviour as scenarios with their kind, and the
implementation details (message names, attributes, setting keys, pixels, milliseconds, code) in the
verification notes, not in the title or the statement. A SwRS that holds two behaviours becomes two
SwRS. Nothing the extension does changes: only the texts, and the markers that follow a split.

Folders: `requirements/tiers/strs/editing/` and `requirements/tiers/swrs/editing/`.

## What this specification relies on

Read on `main` at `cb488e09` (2026-12-15), before the restructure CR merges (its branch
`chantier/batch-01/cr-101-restructure-requirements-pure-gfm-scope-` has no commit yet). Ids below are
the old ones, shortened (`<tier>-<token>-<n>`); the coder reads every new id from
`requirements/id-mapping-2026-12.csv` (and its `.md`), delivered by the restructure CR, at the base.

- The restructure CR delivers: the 13 scopes and their ids; the id mapping; the sections "Scopes",
  "Identifiers", "StRS or SwRS", "Structure", "Actors", "Statement", "User need", "Title" and
  "Examples to follow" of `requirements/guidelines/project.guidelines.md`; the glossary entries
  "Markdown OKF Studio", "the page", "the host" and the actors (writer, reader, reviewer, agent,
  host application developer) in `.agents/glossary/common.md`;
  `scripts/check_requirement_wording.py`, run by `just requirements-lint`, which warns
  `<path>: <id>: <rule>: <detail>` for the rules `one-shall`, `description-length`,
  `implementation-detail`, `title-length`, `title-imperative` and exits 0 unless `--strict`; and
  `test/build/test_check_requirement_wording.py`. Its specification (Evidence 4) has that test pin
  shipped-bundle `title-imperative` warnings only on StRS-LIFE-025 (`embed`, part 4) and
  SwRS-REVIEW-252..255 (`review`, part 3b): none on an `editing` requirement. Where the merged
  guidelines say more or otherwise than this specification, the guidelines win and the PR says so.
- The scope `editing` takes (restructure spec, sections 1 and 2): the old `block-editing` and
  `palette-slash` scopes, StRS-GFM-003 (moved from `gfm`, restructure 25a) and the `editing` part of
  the split SwRS-GFM-021 (written by the restructure CR under the new rules). SwRS-BLOCK-287, 288
  and 289 leave for `embed` (part 4). The scope at the base decides which requirement is in this CR.
- In force today in those sources, without the named moves: 19 StRS (block-editing 9,
  palette-slash 9, StRS-GFM-003) and about 133 SwRS (block-editing 70, palette-slash 62, the
  `editing` part of SwRS-GFM-021).
- What the wording rules see today in them (a read-only count at `cb488e09`; the script at the
  base is the reference):
  - a description with no SHALL or more than one: 20 SwRS (BLOCK-004, 109, 259, 261, 263, 271,
    278..286, 290, 291; PALETTE-114, 272; GFM-021, whose `editing` part the restructure CR
    rewrites) and 1 StRS (StRS-BLOCK-011, approved);
  - a description of more than 60 words: 59 SwRS and 12 StRS;
  - a title of more than 70 characters: 39 SwRS and 4 StRS;
  - backticks, pixels or milliseconds in a title or description: 8 SwRS (BLOCK-014; PALETTE-115,
    125, 127, 132, 133, 136, 256);
  - implementation details the script does not see: a setting key written in full in a description
    (SwRS-BLOCK-278, `markdownOkfSchemaStudio.preview.rawCopy.balanceEdges`); a message name as the
    title's subject, without backticks (SwRS-BLOCK-236..245, for example BLOCK-241
    "previewBlocksCopy needs a line range");
  - a first-person user need: all 19 StRS ("As a writer, I ...");
  - "the Studio", "the extension" or "the preview" as subject: all 19 StRS and 78 SwRS; "the page
    SHALL" in 30 SwRS (for example BLOCK-001, 278) and "the host SHALL" in 10 (for example
    BLOCK-124, 259), whose actor may or may not be the page or the host;
  - titles that may read as imperative: SwRS-BLOCK-174 ("Paste inserts ..."), 205 ("Open editors
    are saved ..."), 265 ("Delete block deletes ..."): the script's verb list decides; a title the
    script flags is reworded;
  - a scenario heading without a kind: 22 SwRS (BLOCK-264..286, except 270, 287..289), with
    lowercase scenario titles (for example SwRS-BLOCK-278, "### Scenario S1: setting off");
  - a SwRS with a "Use case diagram": none;
  - a SwRS with a "Rationale" section: 1, SwRS-BLOCK-047 (an owner decision of 2026-10-29: a window
    blur commits and closes the open editor by design). It derives from StRS-BLOCK-006 and
    StRS-PALETTE-013, neither approved;
  - Known issues or Related requirements before the Verification notes: 74 SwRS;
  - Verification notes that start with the template comment (for example SwRS-BLOCK-278).
- Approved StRS in this scope (4): StRS-BLOCK-003, BLOCK-011, BLOCK-025, PALETTE-015, re-approved by
  the restructure CR (its Q8 and Q24). The coder checks the mapping for any other approved StRS
  placed in `editing`. StRS-GFM-003 is not approved. Every other requirement of the scope is
  `proposed` or `draft`.
- Ids of these sources cited outside `requirements/`, `src/` and `test/` (besides the history
  files): `.agents/glossary/common.md`, `docs/VISION.md`,
  `docs/demo-video/clips/block-editor-modes/clip.md`, `docs/demo-video/clips/figure-editor/clip.md`,
  `docs/demo-video/clips/keyboard-navigation/clip.md`. No test reads the path of an `editing`
  requirement file.
- `test/site/requirementsViewer/model.ts` `EXAMPLE_SWRS_ID` names the `editing` part of
  SwRS-GFM-021 (restructure 25d); the site fixtures are synthetic texts. A split here keeps the
  original's id, so that constant does not change.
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
| `02-answers.md` Q1 | The relayed CR is cut in two: `editing` here, `review` in part 3b | Header; Goal; Out of scope |
| `02-answers.md` Q2 (relayed Q2 confirmed) | Approved StRS reworded form only, meaning kept, `approved_by` / `approved_at` set at the change, listed in the PR for the owner's review before the merge | 4; Evidence 6 |
| `02-answers.md` Q3 | Destination: running batch `batch-15` | Header |
| Relayed 3(a) | A refusal, boundary or failure that becomes a scenario and has no test: listed in the PR as uncovered, no new test | 2; Out of scope; Evidence 5 |
| Relayed 3(b) | No shared wording test across the parts: this part proves its scope by the wording script output filtered to it (zero warnings), searches for the rules the script cannot see, the `okfreq trace` before/after comparison, and a diff check that only requirement files and marker, comment or test-title lines change | Evidence 1..4 |
| Relayed 3(c) | A requirement in the wrong scope after the restructure is left in place and listed in the PR; moving it is a later decision | 2; Out of scope; Evidence 5 |
| Relayed 4 | The wording test must not pin shipped-bundle warnings the rewrite removes; a part that finds such an expectation on one of its requirements moves that case to a prepared text inside the test, the only change to the test it may make; no title is kept imperative to please the test. None is expected for `editing` | 6; Evidence 4 |
| Intent | Titles in one third-person form | 1 |
| Intent | Description: one EARS sentence, one SHALL, at most 60 words, subject "Markdown OKF Studio" | 1 |
| Intent | User needs in the third person ("A writer needs ... so that ..."), nothing in the first person | 1 |
| Intent | Refusals, boundaries and failures as scenarios, not extra SHALLs | 2 |
| Intent | SwRS with several behaviours split: new ids by `okfreq new`, markers moved with the code and tests | 3 |
| Intent | Implementation details moved from titles and descriptions to the verification notes | 1 |
| Intent | Every scenario carries a kind; no use case diagram and no "Rationale" section in a SwRS | 2 |
| Intent | The rationale of SwRS-BLOCK-047 moves to the StRS its use case bounds, in `editing` | 2 |
| Intent | Markers move with any split; verification by `okfreq trace` before and after | 3; Evidence 3 |
| Intent | No change to the code, tests (but marker, comment and test-title lines) or behaviour; the wording checks stay advisory warnings | 6; Out of scope; Evidence 4 |

## What changes

The coder works by old source scope, one commit each if that reads better (`block-editing`, then
`palette-slash`, then StRS-GFM-003 and the `editing` part of SwRS-GFM-021), then one commit per
split; commit messages follow `.agents/guidelines/git-commit-message.guidelines.md`. Every in-force
StRS and SwRS (`draft`, `proposed`, `approved`) under the two folders is read against the code and
tests it cites before it is reworded: the text says what the extension does today.

### 1. Frontmatter and statement of every requirement

- `title` (and the `## <title>` heading of the body, kept identical): third person, present tense,
  subject first, no final period, at most 70 characters, no imperative, no bare noun phrase, no
  implementation detail. A StRS title names its actor from the glossary's closed list (in this
  scope mostly the writer, the reader for copy, StRS-BLOCK-027). A SwRS title whose subject is a
  message name (SwRS-BLOCK-236..245) names what the message carries or does in the user's or the
  protocol's terms; the message name goes to the Verification notes.
- `description` (and the text of `### Normative behavior`, kept identical): one EARS sentence
  (When / While / Where / If ... then) with one SHALL, at most 60 words. Subject "Markdown OKF
  Studio"; "the page" or "the host" only in a SwRS whose actor is the page or the host, as the
  glossary defines them (each of the 30 "the page SHALL" and 10 "the host SHALL" of today is checked
  against that definition). "The Studio SHALL", "the extension SHALL" and "the preview SHALL" are
  gone from the scope.
- No message name, attribute, class name, setting key, pixel or millisecond value, inline code or
  backticks in `title` or `description`. Each detail removed goes to `### Verification notes` of the
  SwRS (for a StRS, to `### Rationale and constraints`), unless a scenario already carries it;
  nothing is lost. A setting is named in the statement by what it does ("the opt-in setting that
  balances the edges of a raw copy"), its key in the Verification notes. The keys a writer presses
  (for example "Cmd/Ctrl+C") are what the user sees, not one of the listed details, and may stay.
  Verification notes that hold only the template comment get the method and criteria read from
  the tests the SwRS cites; the template comment itself is removed where real notes follow it.
- StRS `user_need` (and the first-person sentence of `### Preserved stakeholder intent`, kept
  identical): "A <actor> needs <need> so that <benefit>.", the actor from the glossary's list,
  nothing in the first person (no I, me, my, we, our). A need that names two actors today keeps
  both, in the third person, the StRS's own actor first.

### 2. Body of every requirement

- A clause removed from a description because it is a refusal, a boundary or a failure becomes a
  scenario `### Scenario S<n> (<kind>): <title>`, unless an existing scenario already says it (then
  the clause is only removed). A new scenario takes the next unused id, in body order, with its
  entry in `scenarios:`. A clause that is the rationale of a StRS goes to its
  `### Rationale and constraints`.
- Every scenario heading has a kind (`nominal`, `boundary`, `refusal`, `failure`) that matches what
  it says; the 22 SwRS without kinds today get them, their scenario titles starting with a capital
  letter like the others; the `scenarios:` entries follow the headings; existing scenario ids keep
  their numbers.
- A test that already checks a new scenario gets `@tests_req <SwRS-ID>#S<n>` (one line per
  scenario, per "Scenario and path markers"), only when reading the test shows it checks that case;
  never a fragment by guess. A new scenario that no test checks is listed in the PR under
  "Uncovered scenarios" (requirement id, scenario id, title); no new test is written (3(a)).
- Section order per "Structure": a StRS: Normative behavior, Preserved stakeholder intent,
  Rationale and constraints, Use case diagram, Main paths, generated Links; a SwRS: Normative
  behavior, scenarios, Verification notes, then the optional Known issues and Related
  requirements, then the generated Links (74 SwRS reordered today).
- SwRS-BLOCK-047 loses its "Rationale" section, by the "Structure" rule (a SwRS rationale goes to
  its StRS's "Rationale and constraints", or to its Verification notes when it is about how the
  behaviour is checked): the owner decision of 2026-10-29 (a window blur commits and closes the open
  editor, by design) says why a behaviour is intended, so it goes to `### Rationale and constraints`
  of the parent whose use case it bounds: StRS-BLOCK-006, or StRS-PALETTE-013 if reading shows it
  belongs there (both its parents today, neither approved). The Verification notes of SwRS-BLOCK-047
  keep one line saying the window-blur row is intended behaviour, citing that StRS.
- The StRS `### Main paths` keep their states and citations, except where a split (section 3) or a
  new scenario kind changes what they cite.
- A requirement of the scope that reads as belonging to another scope stays where it is, with its
  id; the PR lists it under "Requirements in the wrong scope" with the scope it seems to belong to
  (3(c)). Candidates to read: the raw-copy SwRS (SwRS-BLOCK-272, 275, 277, 278 and the others of
  StRS-BLOCK-027: copy from the rendered page, possibly `preview`).
- A text found wrong against the code is corrected to what the code does and listed in the PR under
  "Meaning corrected"; a behaviour that is a bug stays as it behaves, under "Known issues", and is
  reported to the Chief of Staff for the backlog. No code changes. On an approved StRS, a meaning
  correction is not made (Q2 is form only): it is reported in the PR and to the Chief of Staff.

### 3. Splits of SwRS that carry two behaviours

Two distinct observable behaviours make two SwRS; the cases of one behaviour (refusals,
boundaries, failures) stay its scenarios and are never split off ("Granularity"). The coder reads
each SwRS of the 20 listed above (the `editing` part of SwRS-GFM-021 as the restructure CR wrote
it), and any other whose description or title joins two outcomes (for example SwRS-BLOCK-258, "A
click on a card title or option opens the editor on its own line, the title is inline text and
Enter saves a one-line editor"), decides by that rule from the SwRS and its code, and lists every
SwRS read in the PR with "split" or "one behaviour: clauses made scenarios" and the reason. For
example SwRS-BLOCK-278 (setting on: the copy balances the edges; setting off, unset or not a
boolean: the copy is verbatim) is one behaviour whose off case is a scenario.

For each split:

1. The original keeps its id, `uuid`, parents, its main behaviour and the ids of the scenarios it
   keeps (gaps allowed, never reused).
2. Each other behaviour is a new SwRS created with
   `uv run --no-sync --group requirements okfreq new swrs TITLE --description ... --project
   markdown-okf-schema-studio --scope editing --derives-from <the same StRS> --lifecycle proposed`,
   never a hand id; its scenarios are numbered from `S1` in body order; it keeps the `depends_on`
   and `relates_to` of the original that serve it; the two parts `relates_to` each other, both
   directions.
3. Markers follow the scenarios, in the same commit: every `@tests_req <old>#S<n>` (and
   `@accepts_req`, if any targets it) on a moved scenario is rewritten to the new id and fragment;
   a marker without fragment is set to the part or parts whose behaviour the test checks. The new
   SwRS gets its own `@implements_req` at the code that produces its behaviour (the original keeps
   its marker only on code that still produces its behaviour), within the 3-id cap of a marker
   block; `scripts/marker-baseline.json` does not grow.
4. Every other citation of the original id that means the moved behaviour follows: Main paths of
   StRS (in any scope), `depends_on`, `relates_to`, Related requirements, comments, test titles, and
   the lines of the files listed in "What this specification relies on" that name it; the coder
   searches the repository for the original id. History files (`CHANGELOG.md`,
   `docs/releases-notes/`, past entries of `requirements/tiers/log.md`, the restructure's id
   mapping) are not edited.
5. A StRS is never split by this CR: StRS-BLOCK-011, whose statement does not hold exactly one
   SHALL, is reworded into one, its meaning kept (section 4).
6. New ids are added only in `editing`, so `just requirements-ids-check` holds along the chain
   (part 3b adds only in `review`).

### 4. Approved StRS

The four approved StRS (StRS-BLOCK-003, BLOCK-011, BLOCK-025, PALETTE-015 by old id, and any other
the mapping places in `editing`) are reworded under sections 1 and 2 with their meaning kept: no
scenario, criterion or Main path state added, removed or changed in meaning. This rests on the
owner's agreement recorded in `02-answers.md` Q2 ("form only"), per `project.guidelines.md`,
"Approved requirements": `approved_by` the owner's email (`owner_email`, else
`default_owner_email`), `approved_at` the date and time of the change (ISO 8601 with its UTC
offset); the PR body lists them under "Approved requirements changed" with old and new title,
description and user need side by side, and the agent that opens the PR requests the owner's review
before the merge. If one of them cannot reach the rules without a change of meaning, its meaning
stays, its remaining warning is listed in the PR, and the case is reported to the Chief of Staff.

### 5. Log

One dated entry in `requirements/tiers/log.md` (`## YYYY-MM-DD`,
`### Rewrite of the requirement texts, part 3: editing`): the scope reworded under the guidelines;
the "Rationale" section of SwRS-BLOCK-047 moved and where; each split (original id, the scenarios
that moved, the new id and its scenarios, the markers rewritten or added); the approved StRS
changed and the agreement they rest on (this CR's Q2); the "Meaning corrected" and "Known issues"
lists; the change to the wording test, if section 6 made one; the warning counts of Evidence 1.
Then `just requirements-update` (generated fields, Links blocks, indexes, coverage).

### 6. Wording check and its test

No change to `scripts/check_requirement_wording.py` nor to the `requirements-lint` recipe: the
checks stay advisory in this CR (the switch of `one-shall` and `description-length` to blocking is
part 4). The scope `editing` reaches zero warnings of every rule; the other scopes' counts do not
change except where a split citation edit touches them.

`test/build/test_check_requirement_wording.py`, read at the base: no change is expected, since its
shipped-bundle expectations name no `editing` requirement. If it does expect, on the shipped bundle,
a warning for an `editing` requirement that this CR removes, this CR moves that case to a prepared
text inside the test, written the way its other prepared texts are, that gets exactly that one
warning, and removes that id from the shipped-bundle expectation; that is the only change to the
test (relayed decision 4). No title or statement is kept non-conforming so that the test passes.

## Out of scope

- The other twelve scopes (parts 1, 2, 3b, 4), except a citation in them that a split of this CR
  changes (section 3, step 4); in particular all of `review` (SwRS-REVIEW-252..255 titles, the
  Rationale of SwRS-REVIEW-231, the review approved StRS); the embed requirements SwRS-BLOCK-287..289
  (part 4, `embed`); the switch of the wording checks to blocking (part 4); the shipped-bundle
  expectations of the wording test on StRS-LIFE-025 (part 4) and SwRS-REVIEW-252..255 (part 3b).
- Moving a requirement to another scope, changing a scope, a token or the mapping (3(c)).
- Any change of behaviour, code (other than marker lines, comments and test titles that cite a
  split id), test assertion, setting or UI; any new test, including for an uncovered new scenario
  (3(a), 3(b)); the one exception is the fallback change of the wording test in section 6.
- `EXAMPLE_SWRS_ID` and the site fixtures (the home page CR's).
- The guidelines, the glossary and the wording script; a gap found in them is reported.
- Near-duplicates, export consolidation and odd parents (restructure audit D4..D6).

## Evidence

All at the head under test, on the shipped files; each command and its output is quoted in the PR.

1. **Wording check clean in the scope.** `just requirements-lint` passes; the lines of
   `scripts/check_requirement_wording.py` (its default run) whose path is under
   `requirements/tiers/strs/editing/` or `requirements/tiers/swrs/editing/`: none, for every rule.
   The PR also quotes the warning count per rule for the whole bundle at the base and at the head:
   `editing` goes to 0, the other scopes' counts do not grow.
2. **Rules the script cannot see**, each a search of the two folders, quoted with its result:
   - every `description` holds "Markdown OKF Studio SHALL", "the page SHALL" or "the host SHALL",
     and none holds "the Studio SHALL", "the extension SHALL" or "the preview SHALL";
   - no setting key (`markdownOkfSchemaStudio.`) and no message name of the protocol (a
     `preview[A-Z]` camelCase word) in a `title` or `description`;
   - every StRS `user_need` starts with "A " followed by an actor of the glossary and holds "needs"
     and "so that"; no first-person word (I, me, my, we, our) in a `user_need` or a "Preserved
     stakeholder intent" section;
   - no SwRS scenario heading without a kind (`### Scenario S<n>:`), no `### Use case diagram` and
     no `### Rationale` in a SwRS (SwRS-BLOCK-047 included, with the moved text found in the StRS
     that received it);
   - section order: in every SwRS, `### Verification notes` comes before `### Known issues` and
     `### Related requirements`, and holds more than the template comment; in every StRS, the order
     of section 2;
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
   `editing`; generated fields and Links blocks of other requirement files (from
   `just requirements-update`); Main paths, `depends_on`, `relates_to` or Related requirements of
   other requirements that cite a split id (each listed); `requirements/tiers/log.md` and the
   generated indexes; source, test, doc or glossary files whose `git diff -U0` changes only marker
   lines, comments or test titles that cite a split id; and, only in the fallback case of section 6,
   `test/build/test_check_requirement_wording.py`, whose `git diff -U0` the PR quotes.
5. **Decisions listed.** The PR lists: each requirement with its old and new title and statement (a
   generated table is fine); every SwRS read under section 3 with "split" or "one behaviour" and the
   reason, and for each split its scenarios, where each went and the `relates_to` pair; the
   "Rationale" of SwRS-BLOCK-047 and where it went; the "Uncovered scenarios", "Meaning corrected",
   "Known issues" and "Requirements in the wrong scope" lists (each may be empty, and says so);
   which case of section 6 held at the base (test untouched, or the fallback change made).
6. **Approved StRS.** The PR section "Approved requirements changed" (section 4), with
   `approved_by` and `approved_at` set at the head (`okfreq validate` passes) and the owner's
   review requested on the PR before the merge.
7. **Gate.** `just requirements-ids-check` (against the refs in flight at push time), `just check`
   and `just preflight` (on Windows the static and security stages) pass; the run of
   `test/build/test_check_requirement_wording.py` at the head is part of it.

## Questions for the Chief of Staff

1. Approved StRS stamps. This CR's `02-answers.md` Q2 says `approved_by` / `approved_at` are set at
   the change and the owner reviews before the merge; the restructure CR's Q24 says the rewrite
   keeps them "without a new request, unless the meaning of a StRS changes" (the PR still lists
   them). This specification follows this CR's Q2 (section 4). Confirm, or say that Q24's reading
   (stamps kept, review only on a meaning change) applies.
