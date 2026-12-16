# Rewrite requirement texts, part 3b: review

Short name: `req-rewrite-3b`. Destination: running batch `batch-15` (`02-answers.md`). One CR of the
rewrite of the requirement texts, which runs as a chain of CRs, each on the branch of the one
before: the restructure CR `restructure-requirements-pure-gfm-scope` (`req-restructure`, which
delivers the scopes, the new ids, the guidelines and the wording check this CR applies); part 1
`rewrite-requirement-texts-under-the-new-` (gfm, markdown-extensions, myst, diagrams); part 2
`rewrite-requirement-texts-part-2-frontma` (frontmatter, preview, tables, trust); part 3
`rewrite-requirement-texts-part-3-editing` (CR-622, scope `editing`); this CR (scope `review`, cut
from part 3); part 4 `rewrite-requirement-texts-part-4-workspa` (CR-624: workspace, embed, delivery,
and the switch of the wording checks to blocking). This CR's base is part 3's branch head, or `main`
once part 3 has merged; part 4 follows this CR.

The relayed specification in `intake/request.md` covered `editing` and `review` together. This
specification applies it to `review` alone, with the decisions the owner took for part 3.

## Goal

Every in-force requirement of the scope `review` (token `REVIEW`: comment threads, TODO notes,
change bars, diffs, picture frames) reads the way the requirements guidelines delivered by the
restructure CR say: a person or an agent who opens one of them finds a short third-person title, one
statement with one SHALL and "Markdown OKF Studio" as its subject, a user need in the third person,
the cases of the behaviour as scenarios with their kind, and the implementation details (message
names, attributes, setting keys, pixels, milliseconds, code) in the verification notes, not in the
title or the statement. A SwRS that holds two behaviours becomes two SwRS. Nothing the extension or
the review skill does changes: only the texts, and the markers that follow a split.

Folders: `requirements/tiers/strs/review/` and `requirements/tiers/swrs/review/`.

## What this specification relies on

Read on `main` at `cb488e09` (2026-12-15), before the restructure CR merges. Ids below are the old
ones, shortened (`<tier>-REVIEW-<n>`). **The token `REVIEW` is reused and its numbers restart at
001**, so an old id and a new one can look alike: the coder translates every id below through
`requirements/id-mapping-2026-12.csv` (and its `.md`), delivered by the restructure CR, before
opening a file, and the PR names requirements by their new id with the old one beside it.

- The restructure CR delivers: the 13 scopes and their ids; the id mapping; the sections "Scopes",
  "Identifiers", "StRS or SwRS", "Structure", "Actors", "Statement", "User need", "Title" and
  "Examples to follow" of `requirements/guidelines/project.guidelines.md`; the glossary entries
  "Markdown OKF Studio", "the page", "the host" and the actors (writer, reader, reviewer, agent,
  host application developer) in `.agents/glossary/common.md`;
  `scripts/check_requirement_wording.py`, run by `just requirements-lint`, which warns
  `<path>: <id>: <rule>: <detail>` for the rules `one-shall`, `description-length`,
  `implementation-detail`, `title-length`, `title-imperative` and exits 0 unless `--strict`; and
  `test/build/test_check_requirement_wording.py`. Its specification (Evidence 4) has that test
  expect, on the shipped bundle, `title-imperative` warnings on StRS-LIFE-025 (`embed`, part 4) and
  on SwRS-REVIEW-252..255, which this CR rewords: see section 6. Where the merged guidelines say
  more or otherwise than this specification, the guidelines win and the PR says so.
- The scope `review` takes the old `review-annotations` scope, without SwRS-REVIEW-256, which leaves
  for `embed` (part 4). The scope at the base decides which requirement is in this CR.
- In force today: 8 StRS (001, 003, 008, 012, 015, 017, 018, 019) and 76 SwRS, all `proposed`. The
  16 retired ones are deleted by the restructure CR.
- What the wording rules see today in them (a read-only count at `cb488e09`; the script at the
  base is the reference):
  - a description with no SHALL or more than one: 33 SwRS (003, 006, 012, 049, 054, 119, 152, 215,
    217, 218, 220, 221, 222, 225, 227, 229, 232, 233, 234, 237, 238, 239, 240, 242, 243, 244, 245,
    246, 248, 249, 250, 252, 257); no StRS;
  - a description of more than 60 words: 34 SwRS (001, 006, 008, 009, 012, 017, 044, 049, 054, 074,
    094, 100, 107, 139, 152, 167, 171, 186, 192, 195, 207, 214, 215, 220, 221, 223, 224, 225, 226,
    232, 233, 234, 246, 257; the longest, 009, has 322 words) and 5 StRS (001, 003, 012, 015, 018);
  - a title of more than 70 characters: 38 SwRS (004, 006, 009, 012, 017, 044, 054, 074, 086, 094,
    100, 152, 186, 192, 195, 207, 214, 218, 220, 221, 222, 224..233, 235, 236, 238, 240, 246, 248,
    257) and 5 StRS (001, 003, 015, 018, 019);
  - backticks, pixels or milliseconds in a title or description: 4 SwRS (167, 207, 232, 234);
  - an imperative title: SwRS-REVIEW-252 "Change the frames of an image comment", 253 "Remove a
    frame of an image comment", 254 "Draw frames on an existing thread", 255 "Write the new image
    target of a thread".
- What the script does not see:
  - a setting key in a description: in full in SwRS 006, 152, 214; shortened
    (`preview.showComments`) in StRS 012 and SwRS 230, 235; a setting's bare name in the titles of
    152 (showComments) and 214 (showIncomingChanges);
  - a message name in a description: 006 `previewSideBySideChanged`, 009 `previewBaselineDiff`,
    152 `previewShowComments`, 186 `previewThreadReply`, 192 `previewThreadDelete`, 243
    `previewCommentRetarget`; a `data-sphinx...` attribute in 207 and 215;
  - a first-person user need: all 8 StRS;
  - the subject: "the Studio" in 7 StRS and "the agent" in StRS-REVIEW-019; "the extension" in 30
    SwRS; "the preview" in 7 (003, 241, 242, 246, 252, 253, 254); "the page" in 20 and "the host"
    in 2 (006, 249), whose actor may or may not be the page or the host; "the renderer" (003, 133,
    139, 167), "the review model" (245, 248), "the session" (257), "it" (224, 225, 226, 237..240,
    243, 244), "the watcher" (232), "the comment CLI" (233), "the review skill" and "its two
    scripts" (234);
  - a "Rationale" section in a SwRS: 1, SwRS-REVIEW-231;
  - Known issues or Related requirements before the Verification notes: 52 SwRS;
  - the template comment left above the real Verification notes: nearly every SwRS (215 is the
    exception);
  - a description that may differ from the Normative behavior text (to check: 003, 021, 038, 049,
    054, 152, 223, 232, 234, 242, 257; some may differ by markup alone).
- Already right today: every scenario heading has a kind, every SwRS has a scenario, no SwRS has a
  use case diagram, every title equals its heading.
- Approved StRS in this scope (4): StRS-REVIEW-001, 003, 012, 015. The coder checks the mapping for
  any other approved StRS placed in `review`.
- Files that cite review ids outside `requirements/`, `src/` and `test/` (besides the history
  files): `.agents/glossary/common.md`, `.agents/guidelines/ci.guidelines.md`,
  `.github/workflows/ci.yml` (the comment above the `perf` job) and `CONTRIBUTING.md`, all four for
  SwRS-REVIEW-231; `docs/VISION.md` (the four approved StRS); `skills/review/SKILL.md` (marker of
  234), `skills/review/scripts/comment.py` (marker of 233), `skills/review/scripts/watch.py`
  (marker of 232). The restructure CR already gives them the new ids. About 213 files of `src/` and
  `test/` cite review ids.
- `test/build/perfKpi.test.ts` reads the file of SwRS-REVIEW-231 itself. It takes the sections
  `### Scenario S1 ` and `### Scenario S2 ` up to the next `### ` heading, reads the first
  "at most <n> ms" of each, and compares it with the maximums of `PERF_KPIS`, whose `requirement`
  fields end in `#S1` and `#S2`.
- `test/site/requirementsViewer/metroShapes.ts` holds a frozen copy of some use case shapes, with
  review ids: it is a fixture, not a citation to keep up to date.
- Two neighbouring CRs change the meaning of review requirements: `comment-actions-do-not-render`
  (CR-617, batch-15: SwRS-REVIEW-257) and `move-a-text-comment-edges` (inbox: 243, 257). The coder
  rewords each requirement as it stands at the base; on a rebase, the other CR's meaning is kept and
  put in this CR's form.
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
| `02-answers.md` 1 | Same intent, constraints, evidence and decisions as part 3, applied to `review` alone; form only, markers kept | Whole document |
| `02-answers.md` 2 | Approved StRS 001, 003, 012, 015 reworded with meaning kept, `approved_by` / `approved_at` set at the change, listed in the PR for the owner's review before the merge | 4; Evidence 6 |
| `02-answers.md` 3 | The four imperative titles of SwRS-REVIEW-252..255 are reworded | 1; Evidence 1 |
| `02-answers.md` 3 | The wording-test fallback | 6; Evidence 4 |
| `02-answers.md` 3 | The "Rationale" of SwRS-REVIEW-231 moves to its Verification notes | 2; Evidence 2 |
| `02-answers.md` 3 | SwRS-REVIEW-232..234 and 231 are candidates for "Requirements in the wrong scope" | 2; Evidence 5 |
| `02-answers.md` 3 | The files citing review ids (`ci.yml` perf comment, `skills/review/`, `perfKpi.test.ts`) are followed | 3; Evidence 4, 7 |
| `02-answers.md` 4 | After part 3 (CR-622), before part 4 (CR-624); running batch `batch-15` | Header |
| Part 3, 3(a) | A refusal, boundary or failure that becomes a scenario and has no test: listed in the PR as uncovered, no new test | 2; Out of scope; Evidence 5 |
| Part 3, 3(b) | No shared wording test across the parts: the scope is proved by the script output filtered to it, searches for the rules the script cannot see, the `okfreq trace` comparison and a diff check | Evidence 1..4 |
| Part 3, 3(c) | A requirement in the wrong scope is left in place and listed in the PR; moving it is a later decision | 2; Out of scope; Evidence 5 |
| Part 3, relayed 4 | The wording test must not pin shipped-bundle warnings the rewrite removes: such a case moves to a prepared text inside the test, the only change to it; no title is kept imperative to please the test | 6 |
| Part 3, intent | Titles in one third-person form; one EARS sentence, one SHALL, at most 60 words, subject "Markdown OKF Studio"; user needs in the third person; implementation details moved to the verification notes | 1 |
| Part 3, intent | Refusals, boundaries and failures as scenarios, not extra SHALLs; every scenario carries a kind; no use case diagram and no "Rationale" section in a SwRS | 2 |
| Part 3, intent | SwRS with several behaviours split: new ids by `okfreq new`, markers moved with the split, verified by `okfreq trace` before and after | 3; Evidence 3 |
| Part 3, intent | No change to the code, tests (but marker, comment and test-title lines) or behaviour; the wording checks stay advisory | 6; Out of scope; Evidence 4 |

## What changes

The coder rewords the scope use case by use case (a StRS with its SwRS), then makes one commit per
split; commit messages follow `.agents/guidelines/git-commit-message.guidelines.md`. Every in-force
StRS and SwRS (`draft`, `proposed`, `approved`) under the two folders is read against the code and
tests it cites before it is reworded: the text says what the extension, or the review skill, does
today.

### 1. Frontmatter and statement of every requirement

- `title` (and the `## <title>` heading of the body, kept identical): third person, present tense,
  subject first, no final period, at most 70 characters, no imperative, no bare noun phrase, no
  implementation detail. A StRS title names its actor from the glossary's closed list (in this scope
  the reviewer, the writer or the agent). The titles of SwRS-REVIEW-252..255 take the same form, for
  example "A writer changes the frames of an image comment" for 252. The titles of 152 and 214 name
  what the setting does, not the setting.
- `description` (and the text of `### Normative behavior`, kept identical): one EARS sentence
  (When / While / Where / If ... then) with one SHALL, at most 60 words. Subject "Markdown OKF
  Studio"; "the page" or "the host" only in a SwRS whose actor is the page or the host, as the
  glossary defines them (each "the page SHALL" and "the host SHALL" of today is checked against that
  definition). Every other subject listed above is gone from the scope: the Studio, the extension,
  the preview, the renderer, the review model, the session, "it". For the agent of StRS-REVIEW-019
  and the review skill's parts in SwRS-REVIEW-232..234, see question 1 at the end.
- No message name, attribute, class name, setting key, pixel or millisecond value, inline code or
  backticks in `title` or `description`. Each detail removed goes to `### Verification notes` of the
  SwRS (for a StRS, to `### Rationale and constraints`), unless a scenario already carries it;
  nothing is lost. A setting is named in the statement by what it does ("the setting that shows the
  comments in the preview"), its key in the Verification notes. The keys a user presses (for example
  "Escape") are what the user sees and may stay. The word "pixels" in the statement of SwRS-REVIEW-247
  names where frames are stored, not a value: it may stay. The template comment is removed from the
  Verification notes where real notes follow it.
- StRS `user_need` (and the first-person sentence of `### Preserved stakeholder intent`, kept
  identical): "A <actor> needs <need> so that <benefit>.", the actor from the glossary's list,
  nothing in the first person (no I, me, my, we, our). A need that names two actors today keeps
  both, in the third person, the StRS's own actor first.

### 2. Body of every requirement

- A clause removed from a description because it is a refusal, a boundary or a failure becomes a
  scenario `### Scenario S<n> (<kind>): <title>`, unless an existing scenario already says it (then
  the clause is only removed). A new scenario takes the next unused id, in body order, with its
  entry in `scenarios:`. Existing scenario ids keep their numbers, and every kind (`nominal`,
  `boundary`, `refusal`, `failure`) matches what its scenario says. A clause that is the rationale
  of a StRS goes to its `### Rationale and constraints`, unless that StRS is approved: then the
  clause goes to the SwRS's Verification notes.
- A test that already checks a new scenario gets `@tests_req <SwRS-ID>#S<n>` (one line per
  scenario, per "Scenario and path markers"), only when reading the test shows it checks that case;
  never a fragment by guess. A new scenario that no test checks is listed in the PR under
  "Uncovered scenarios" (requirement id, scenario id, title); no new test is written.
- Section order per "Structure": a StRS: Normative behavior, Preserved stakeholder intent,
  Rationale and constraints, Use case diagram, Main paths, generated Links; a SwRS: Normative
  behavior, scenarios, Verification notes, then the optional Known issues and Related requirements,
  then the generated Links (52 SwRS reordered today).
- SwRS-REVIEW-231 loses its "Rationale" section, by the "Structure" rule: it says how the maximums
  were set, so it goes whole to the Verification notes of the same SwRS: the rule (twice the pooled
  median of three calibration runs of the `perf` job, rounded up to 10 ms), the three runs and their
  CPU models, the medians, maximums, margins and headrooms, and the line that the same figures are
  in the comment of `PERF_KPIS`. Its parent StRS-REVIEW-003 (approved) is not touched for this move.
- SwRS-REVIEW-231 keeps what `test/build/perfKpi.test.ts` reads: scenario ids `S1` and `S2`, their
  heading form, and in each the maximum as the first "at most <n> ms", with today's numbers.
  Milliseconds are allowed in a scenario. It stays one requirement (the maximum times on a large
  document; `S1` and `S2` are its cases).
- The StRS `### Main paths` keep their states and citations, except where a split (section 3) or a
  new scenario kind changes what they cite.
- A requirement of the scope that reads as belonging to another scope stays where it is, with its
  id; the PR lists it under "Requirements in the wrong scope" with the scope it seems to belong to.
  Candidates to read: SwRS-REVIEW-232, 233 and 234 (the watcher, the comment command and the review
  skill: possibly `delivery`) and 231 (the time the preview takes: possibly `preview`).
- A text found wrong against the code is corrected to what the code does and listed in the PR under
  "Meaning corrected"; a behaviour that is a bug stays as it behaves, under "Known issues" (223, 224
  and 257 have some today, kept), and a new one is reported to the Chief of Staff for the backlog.
  No code changes. On an approved StRS, a meaning correction is not made: it is reported in the PR
  and to the Chief of Staff.

### 3. Splits of SwRS that carry two behaviours

Two distinct observable behaviours make two SwRS; the cases of one behaviour (refusals,
boundaries, failures) stay its scenarios and are never split off ("Granularity"). The coder reads
each of the 33 SwRS listed above for their SHALL count, and any other whose description or title
joins two outcomes (to read at least: 009, 074, 192, 207, 214, 228), decides by that rule from the
SwRS and its code, and lists every SwRS read in the PR with "split" or "one behaviour: clauses made
scenarios" and the reason. For example SwRS-REVIEW-218 ("Escape or a press outside closes a comment
editor and asks before dropping a draft") is to be read as one behaviour, closing the editor, whose
draft case is a scenario, unless the code shows two.

For each split:

1. The original keeps its id, `uuid`, parents, its main behaviour and the ids of the scenarios it
   keeps (gaps allowed, never reused).
2. Each other behaviour is a new SwRS created with
   `uv run --no-sync --group requirements okfreq new swrs TITLE --description ... --project
   markdown-okf-schema-studio --scope review --derives-from <the same StRS> --lifecycle proposed`,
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
   searches the repository for the original id. In `skills/review/`, only the marker lines change,
   and `SKILL.md` stays within its 160-line cap. `metroShapes.ts` and the history files
   (`CHANGELOG.md`, `docs/releases-notes/`, past entries of `requirements/tiers/log.md`, the
   restructure's id mapping) are not edited.
5. A StRS is never split by this CR.
6. New ids are added only in `review`, so `just requirements-ids-check` holds along the chain
   (part 3 adds only in `editing`).

A split that changes what an approved StRS's Main paths cite changes the citation only, and is
listed with that StRS in the PR (section 4).

### 4. Approved StRS

The four approved StRS (StRS-REVIEW-001, 003, 012, 015 by old id, and any other the mapping places
in `review`) are reworded under sections 1 and 2 with their meaning kept: no scenario, criterion or
Main path state added, removed or changed in meaning. All four have a statement of more than 60
words: a clause cut to reach the limit stays in the same StRS, in `### Rationale and constraints`,
unless that section or a Main path already says it. The PR shows where each cut clause is.

This rests on the agreement recorded in `02-answers.md` (as part 3, Q4), per
`project.guidelines.md`, "Approved requirements": `approved_by` the owner's email (`owner_email`,
else `default_owner_email`), `approved_at` the date and time of the change (ISO 8601 with its UTC
offset); the PR body lists them under "Approved requirements changed" with old and new title,
description and user need side by side, and the agent that opens the PR requests the owner's review
before the merge. If one of them cannot reach the rules without a change of meaning, its meaning
stays, its remaining warning is listed in the PR, and the case is reported to the Chief of Staff.

### 5. Log

One dated entry in `requirements/tiers/log.md` (`## YYYY-MM-DD`,
`### Rewrite of the requirement texts, part 3b: review`): the scope reworded under the guidelines;
the "Rationale" section of SwRS-REVIEW-231 moved to its Verification notes; each split (original id,
the scenarios that moved, the new id and its scenarios, the markers rewritten or added); the
approved StRS changed and the agreement they rest on; the "Meaning corrected" and "Known issues"
lists; the change to the wording test, if section 6 made one; the warning counts of Evidence 1.
Then `just requirements-update` (generated fields, Links blocks, indexes, coverage).

### 6. Wording check and its test

No change to `scripts/check_requirement_wording.py` nor to the `requirements-lint` recipe: the
checks stay advisory in this CR (the switch of `one-shall` and `description-length` to blocking is
part 4). The scope `review` reaches zero warnings of every rule, except one listed under section 4;
the other scopes' counts do not grow.

`test/build/test_check_requirement_wording.py` is read at the base:

- **It expects `title-imperative` warnings for SwRS-REVIEW-252..255 on the shipped bundle** (the
  case to expect, from the restructure CR's specification). This CR moves that case to a prepared
  text inside the test: a requirement with an imperative title, for example "Change the frames of an
  image comment", written the way the test's other prepared texts are, that gets exactly one
  `title-imperative` warning. It removes those four ids from the shipped-bundle expectation. The
  prepared text is needed because the shipped bundle no longer holds the case; the test still runs
  the script on the shipped bundle and keeps all its other assertions, StRS-LIFE-025 included
  (part 4). This is the only change to the test.
- **It does not expect them**: the test is not touched.

The four titles are reworded in both cases. No title or statement is kept non-conforming so that
the test passes.

## Out of scope

- The other twelve scopes (parts 1, 2, 3, 4), except a citation in them that a split of this CR
  changes (section 3, step 4); SwRS-REVIEW-256 (`embed`, part 4); the switch of the wording checks
  to blocking and the shipped-bundle expectation on StRS-LIFE-025 (part 4).
- Moving a requirement to another scope, changing a scope, a token or the mapping.
- Any change of behaviour, code (other than marker lines, comments and test titles that cite a
  split id), test assertion, setting or UI; what the review skill tells an agent; the performance
  maximums; any new test, including for an uncovered new scenario. The one exception is the change
  of the wording test in section 6.
- `EXAMPLE_SWRS_ID` and the site fixtures, `metroShapes.ts` included.
- The guidelines, the glossary (but a line that cites a split id) and the wording script; a gap
  found in them is reported.
- Near-duplicates, export consolidation and odd parents found by the restructure's audit.

## Evidence

All at the head under test, on the shipped files; each command and its output is quoted in the PR.

1. **Wording check clean in the scope.** `just requirements-lint` passes; the lines of
   `scripts/check_requirement_wording.py` (its default run) whose path is under
   `requirements/tiers/strs/review/` or `requirements/tiers/swrs/review/`: none, for every rule
   (but a warning listed under section 4). The PR also quotes the warning count per rule for the
   whole bundle at the base and at the head: the other scopes' counts do not grow.
2. **Rules the script cannot see**, each a search of the two folders, quoted with its result:
   - every `description` holds "Markdown OKF Studio SHALL", or, in a SwRS whose actor it is, "the
     page SHALL" or "the host SHALL"; no other subject (the answer to question 1 may add one);
   - no setting key (`markdownOkfSchemaStudio.`, `preview.` followed by a setting name), no bare
     setting name (`showComments`, `showIncomingChanges`), no message name (a `preview[A-Z]`
     camelCase word) and no `data-` attribute in a `title` or `description`;
   - every StRS `user_need` starts with "A " or "An " followed by an actor of the glossary and
     holds "needs" and "so that"; no first-person word (I, me, my, we, our) in a `user_need` or a
     "Preserved stakeholder intent" section;
   - no SwRS scenario heading without a kind (`### Scenario S<n>:`), no `### Use case diagram` and
     no `### Rationale` in a SwRS; every figure and run id of the old Rationale of SwRS-REVIEW-231 is
     found in its Verification notes;
   - section order: in every SwRS, `### Verification notes` comes before `### Known issues` and
     `### Related requirements`, and holds real notes without the template comment; in every StRS,
     the order of section 2;
   - every StRS and SwRS has `title` equal to its `## ` heading and `description` equal to its
     Normative behavior text.
3. **No marker lost, by trace.** `uv run --no-sync --group requirements okfreq trace requirements
   --json` at the base and at the head. For every requirement not split, in every scope, the sets
   of implementing, testing and accepting files and the count of marker lines per verb and fragment
   are equal, but for the `@tests_req` lines added on existing tests for new scenarios (section 2),
   each listed. For each split, a table: base scenarios and marker counts of the original against
   the head counts of the original plus its new parts, each fragment followed to its new id; the
   only other differences are the added `@implements_req` lines of the new parts, each listed.
   `just check-markers` passes with no growth of `scripts/marker-baseline.json`;
   `uv run --no-sync --group requirements okfreq validate --check-links --project-root .` passes.
4. **No behaviour change.** `git diff --name-only <base>...HEAD` lists only: requirement files of
   `review`; generated fields and Links blocks of other requirement files (from
   `just requirements-update`); Main paths, `depends_on`, `relates_to` or Related requirements of
   other requirements that cite a split id (each listed); `requirements/tiers/log.md` and the
   generated indexes; source, test, skill, workflow, doc or glossary files whose `git diff -U0`
   changes only marker lines, comments, test titles or citations of a split id, or adds a
   `@tests_req` line of section 2; and, in the first case of section 6,
   `test/build/test_check_requirement_wording.py`, whose `git diff -U0` the PR quotes: it shows the
   four ids removed from the shipped-bundle expectation, the prepared text added, nothing else.
5. **Decisions listed.** The PR lists: each requirement with its old and new title and statement (a
   generated table is fine); every SwRS read under section 3 with "split" or "one behaviour" and the
   reason, and for each split its scenarios, where each went and the `relates_to` pair; the
   "Uncovered scenarios", "Meaning corrected", "Known issues" and "Requirements in the wrong scope"
   lists (each may be empty, and says so; the last gives a verdict on each of 231, 232, 233 and
   234); which case of section 6 held at the base.
6. **Approved StRS.** The PR section "Approved requirements changed" (section 4), with
   `approved_by` and `approved_at` set at the head (`okfreq validate` passes) and the owner's
   review requested on the PR before the merge.
7. **Gate.** `just requirements-ids-check` (against the refs in flight at push time), `just check`
   and `just preflight` (on Windows the static and security stages) pass. They include, at the head:
   `test/build/test_check_requirement_wording.py`; `test/build/perfKpi.test.ts`, its assertions
   unchanged, which reads the shipped file of SwRS-REVIEW-231; and
   `test/build/test_review_skill.py`, unchanged but for a citation of a split id.

## Questions for the Chief of Staff

1. **Which subject do the requirements of the review skill take?** StRS-REVIEW-019 says "the agent
   SHALL", and SwRS-REVIEW-232, 233 and 234 say "the watcher", "the comment CLI" and "the review
   skill". The skill runs without the extension, and the rule allows only "Markdown OKF Studio", or
   "the page" or "the host" in a SwRS. Proposal: "Markdown OKF Studio" in all four, as part 4 does
   for `delivery`, with the skill, its watcher or its comment command named in the rest of the
   sentence. The alternative is to let these four keep their own subject, as a listed exception. In
   StRS-REVIEW-019 the change moves the obligation from the agent to the product, so it should be
   confirmed as form only.
