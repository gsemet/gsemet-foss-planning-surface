# Rewrite requirement texts, part 1: gfm, markdown-extensions, myst

Relayed on the owner's order from the Chief of Staff of a stray local planning folder (`.agents/changes/` of the repository, `1-inbox/rewrite-requirement-texts-under-the-new-`); nothing here was ever run on this surface. Read the text below whole; the specification was written and critiqued there, judge it again before use.

Order: runs after the CR `restructure-requirements-pure-gfm-scope` (this relay's first item).

## Intent

# Rewrite requirement texts, part 1: gfm, markdown-extensions, myst, diagrams

Rewrite the in-force requirements of the scopes below so they follow the requirements guidelines delivered by the restructure CR (restructure-requirements-pure-gfm-scope-): titles in one third-person form; descriptions as one EARS sentence with a single SHALL (60 words at most) and the system name chosen by the owner as subject; user needs in the third person ("A writer needs ... so that ..."), nothing in the first person; refusals, boundaries and failures as scenarios, not extra SHALLs; SwRS that carry several behaviours split (new IDs by `okfreq new`, markers moved with the code and tests); implementation details (message names, attributes, pixels, milliseconds, code) moved from titles and descriptions to the verification notes; every scenario carries a kind; no use case diagram in a SwRS; no "Rationale" section in a SwRS (moved to the StRS or to the verification notes).

Constraint: markers (@implements_req / @tests_req / @accepts_req) move with any split or renumbering; verification by `okfreq trace` counts before and after; approved StRS follow the owner's agreement recorded in the restructure CR. The wording checks stay advisory warnings in this CR unless stated below.

Why four CRs: the owner asked (2026-12-15) to cut the rewrite of about 100 StRS and 560 SwRS into several reviewable CRs, all in the running batch batch-01, one after the other in a stack. Parts: 1 syntax scopes (gfm, markdown-extensions, myst, diagrams); 2 frontmatter, preview, tables, trust; 3 editing, review; 4 workspace, embed, delivery and the switch of the wording checks to blocking.

This CR: part 1 of 4. Scopes: gfm, markdown-extensions, myst, diagrams.

Depends on: restructure-requirements-pure-gfm-scope-.


## Answers

Short name: `req-rewrite`

1. req-rewrite-Q1: **Destination and split.** Owner: running batch batch-01, cut into several CRs. Griller's decision (routine gap, said to the owner): four sequential CRs by scope group, each after the previous: part 1 gfm, markdown-extensions, myst, diagrams (this CR); part 2 frontmatter, preview, tables, trust; part 3 editing, review; part 4 workspace, embed, delivery and the switch of `one-shall` and `description-length` to blocking. Destination: running batch batch-01.
2. req-rewrite-Q2: **Approved StRS.** Owner: yes, form only. The rewrite may reword approved StRS (same meaning, new form); the CR lists each approved StRS it changed in the PR body for the owner's review before the merge. The agreement is recorded here as the project guideline "Approved requirements" asks.
3. Griller's decisions on the writers' questions (routine gaps, said to the owner): (a) a refusal, boundary or failure that becomes a scenario and has no test: the PR lists it as uncovered, no new test (behaviour unchanged, constitution); (b) no shared wording test across the four parts: each part proves its scopes by the wording script output filtered to them (zero warnings), searches for the rules the script cannot see (subject name, third-person needs, scenario kinds, section order), the `okfreq trace` before/after comparison, and a diff check that only requirement files and marker, comment or test-title lines change; (c) a requirement that sits in the wrong scope after the restructure is left in place and listed in the PR (for example SwRS-CORE-090, TRUST-096 and TRUST-097 for `preview`/`trust`); moving it is a later decision, not this CR's.
4. Griller's decision (routine gap, said to the owner): the restructure CR's test `test/build/test_check_requirement_wording.py` must not hard-code warnings of the shipped bundle that the rewrite removes (the imperative titles of StRS-LIFE-025 and SwRS-REVIEW-252..255 under their new ids). The Chief of Staff is asked to have CR-101 use prepared texts for those cases from the start (option b). Whatever CR-101 does, a rewrite part that finds such a shipped-bundle expectation in the test moves that case to a prepared text inside the test, the only change to the test it may make (option a as the fallback); the four titles are reworded as planned, never kept imperative to please the test.


## Change specification (as written there)

# Rewrite requirement texts, part 1: gfm, mdext, myst, diagrams

Short name: `req-rewrite`. Part 1 of 4 of the rewrite of the requirement texts (Q1). It runs after
the restructure CR `restructure-requirements-pure-gfm-scope-` (CR-101 of batch-01, short name
`req-restructure`) and stacks on its branch; parts 2 (frontmatter, preview, tables, trust), 3
(editing, review) and 4 (workspace, embed, delivery, and the switch of the wording checks to
blocking) stack on this one, in that order.

## Goal

The requirements of the four syntax scopes read the way the new guidelines say, so a person and an
agent can both use them: one short title in one form, one EARS sentence with one SHALL whose
subject is "Markdown OKF Studio", a user need in the third person, the cases of a behaviour written
as scenarios with their kind, and the implementation details in the verification notes. A SwRS
that carries two behaviours becomes two SwRS. Nothing the extension does changes: only the texts,
and the markers that follow a split.

Scopes of this CR, as the restructure CR leaves them (its "Scopes" table): `gfm` (token `GFM`),
`markdown-extensions` (`MDEXT`), `myst` (`MYST`), `diagrams` (`DIAG`). Folders:
`requirements/tiers/strs/<scope>/` and `requirements/tiers/swrs/<scope>/`.

## What this specification relies on

- The restructure CR is merged first, or its branch is the base of this one (stack). It delivers:
  the 13 scopes and their ids; `requirements/id-mapping-2026-12.csv` and `.md` (old to new ids); the
  sections "Scopes", "Identifiers", "StRS or SwRS", "Structure", "Actors", "Statement", "User
  need", "Title" and "Examples to follow" of `requirements/guidelines/project.guidelines.md`; the
  glossary entries "Markdown OKF Studio", "the page", "the host" and the actors in
  `.agents/glossary/common.md`; and `scripts/check_requirement_wording.py`, run by
  `just requirements-lint`, which warns `<path>: <id>: <rule>: <detail>` for the rules
  `one-shall`, `description-length`, `implementation-detail`, `title-length`, `title-imperative`
  and exits 0 unless `--strict`. This specification names those rules; where the merged guidelines
  say more or otherwise, the guidelines win and the PR says so.
- Ids below are the old ids of `main` at `abe058dd` (before the restructure), because the new ids
  exist only after it. The coder reads every new id from `requirements/id-mapping-2026-12.csv`.
- Today, in the old scopes that feed these four (a scan of `main` at `abe058dd`; counts move a
  little with the restructure's assignments): about 22 StRS and 85 SwRS in force (gfm 3 / 9,
  code-blocks 2 / 8, myst 9 / 24, diagrams 8 / 44, plus the `rendering-core` and `table-editing`
  rendering requirements the restructure moves to `gfm` and `myst`, and the split parts it
  writes). In those old scopes: 16 StRS user needs in the first person; about 14 SwRS
  descriptions with no SHALL or more than one; about 28 SwRS descriptions and 4 StRS descriptions
  over 60 words; 18 SwRS with inline code, a pixel or a millisecond value in the title or
  description; 9 titles over 70 characters. Every scenario heading there already has a kind; no
  SwRS there has a "Use case diagram" or a "Rationale" section. Several SwRS put Known issues and
  Related requirements before the Verification notes (for example SwRS-DIAG-001).
- Approved StRS in these scopes (by old id): StRS-DIAG-001, StRS-DIAG-006, and both parts of the
  split StRS-GFM-002, re-approved by the restructure CR. The coder checks the mapping for any other
  approved StRS placed in the four scopes. StRS-DIAG-001's description is one SHALL over 60 words
  today.
- `requirements/guidelines/requirements.guidelines.md` (okfreq's shared text): one SwRS is one
  observable behaviour with all its scenarios (nominal, refusals, boundaries), never split by
  case; "preserve the identity when refining the same contract"; create with `okfreq new`, never a
  hand id. `project.guidelines.md`: scenario and path ids start at `S1` in body order, are never
  reused, and keep their id when another is removed (gaps allowed); a marker on a requirement that
  declares `scenarios:` names a declared fragment; `@implements_req` has no fragment; every
  in-force SwRS has an `@implements_req`; a cited SwRS in a Main path derives from that StRS or is in
  its `depends_on`.

## Decisions carried

| Source | Decision | Where |
| --- | --- | --- |
| Q1 | Destination: running batch batch-01; four sequential CRs by scope group, this one part 1 (gfm, markdown-extensions, myst, diagrams); part 4 switches `one-shall` and `description-length` to blocking | Goal; 6; Out of scope |
| Q2 | Owner: yes, form only. The rewrite may reword approved StRS (same meaning, new form); the PR lists each approved StRS it changed for the owner's review before the merge; this is the agreement the guideline "Approved requirements" asks for, recorded in `02-answers.md` and here | 4; Evidence 6 |
| Q3 (a) | A refusal, boundary or failure that becomes a scenario and has no test: listed as uncovered in the PR, no new test (behaviour unchanged) | 2; Out of scope; Evidence 5 |
| Q3 (b) | No wording test shared by the four parts: this part proves its scopes by the wording script output filtered to them (zero warnings), searches for the rules the script cannot see (subject name, third-person needs, scenario kinds, section order), the `okfreq trace` before/after comparison, and a diff check that only requirement files and marker, comment or test-title lines change | Evidence 1 to 4; Out of scope |
| Q3 (c) | A requirement that sits in the wrong scope after the restructure stays in place and is listed in the PR; moving it is a later decision | 2; Out of scope; Evidence 5 |
| Intent | Titles in one third-person form | 1 |
| Intent | Description: one EARS sentence, one SHALL, at most 60 words, subject "Markdown OKF Studio" | 1 |
| Intent | User needs in the third person ("A writer needs ... so that ..."), nothing in the first person | 1 |
| Intent | Refusals, boundaries and failures as scenarios, not extra SHALLs | 2 |
| Intent | SwRS with several behaviours split: new ids by `okfreq new`, markers moved with the code and tests | 3 |
| Intent | Implementation details (message names, attributes, pixels, milliseconds, code) moved from titles and descriptions to the verification notes | 1 |
| Intent | Every scenario carries a kind; no use case diagram and no "Rationale" section in a SwRS | 2 |
| Intent | Markers move with any split; verification by `okfreq trace` before and after | 3; Evidence 3 |
| Intent | The wording checks stay advisory warnings in this CR | 6 |

## What changes

The coder works scope by scope (`gfm`, `markdown-extensions`, `myst`, `diagrams`), one commit per
scope, then one commit per split if that reads better; commit messages follow
`.agents/guidelines/git-commit-message.guidelines.md` (no scope for `docs`). Every in-force StRS
and SwRS under the eight folders above is read against the code and tests it cites before it is
reworded: the text says what the extension does today (constitution, section 1).

### 1. Frontmatter and statement of every requirement

For each in-force requirement of the four scopes:

- `title` (and the `## <title>` heading of the body, kept identical): third person, present tense,
  subject first, no final period, at most 70 characters, no imperative, no bare noun phrase. A
  StRS title names its actor from the closed list of the glossary (writer, reader, reviewer, agent,
  host application developer): "A reader reads highlighted fenced code". A SwRS title names the
  construct or the system: "Mermaid fences render as inert pictures".
- `description` (and the text of `### Normative behavior`, kept identical, as today): one EARS
  sentence (When / While / Where / If ... then), one SHALL, at most 60 words. Subject "Markdown OKF
  Studio"; "the page" or "the host" only in a SwRS whose actor is the page or the host (protocol),
  per the glossary. "The Studio SHALL", "the extension SHALL" and "the preview SHALL" are gone from
  these scopes.
- No implementation detail in `title` or `description`: no message name, attribute, class name,
  pixel or millisecond value, inline code or backticks. Each detail removed goes to
  `### Verification notes` (method and criteria), unless a scenario already carries it.
- StRS `user_need`: "A <actor> needs <need> so that <benefit>.", nothing in the first person (no
  I, me, my, we, our). The body section `### Preserved stakeholder intent` keeps the user's intent
  in the third person too.

### 2. Body of every requirement

- A clause removed from a description because it is a refusal, a boundary or a failure becomes a
  scenario `### Scenario S<n> (<kind>): <title>`, unless an existing scenario already says it (then
  the clause is only removed). A new scenario takes the next unused id, after the last one, in
  body order, with its entry in `scenarios:`. A clause that is the rationale of a StRS goes to its
  `### Rationale and constraints`.
- Every scenario heading has a kind (`nominal`, `boundary`, `refusal`, `failure`) that matches what
  it says.
- Section order per the "Structure" section of the guidelines. StRS: Normative behavior, Preserved
  stakeholder intent, Rationale and constraints, Use case diagram, Main paths, generated Links.
  SwRS: Normative behavior, scenarios, Verification notes, then the optional Known issues and
  Related requirements, then the generated Links. A SwRS keeps no "Use case diagram" and no
  "Rationale" section (none exists in these scopes today; any found moves to the StRS's
  "Rationale and constraints" or to the Verification notes).
- A test that already checks a new scenario gets `@tests_req <SwRS-ID>#S<n>` (one line per
  scenario, per `project.guidelines.md`, "Scenario and path markers"), only when reading the test
  shows it checks that case; never a fragment by guess. A new scenario that no test checks is
  listed in the PR under "Uncovered scenarios" (requirement id, scenario id, title); no test is
  added for it, since the behaviour does not change (Q3 (a)).
- A requirement of the four scopes that reads as belonging to another scope after the restructure
  stays where it is, with its id; the PR lists it under "Requirements in the wrong scope" with the
  scope it seems to belong to (Q3 (c)).
- The StRS `### Main paths` keep their states and citations; a state that cites a split SwRS cites
  the part that moves the reader to the next state (section 3).
- A text found wrong against the code is corrected to what the code does and listed in the PR
  under "Meaning corrected"; a behaviour that is a bug stays as it behaves, under "Known issues",
  and is reported to the Chief of Staff for the backlog. No code changes.

### 3. Splits of SwRS that carry two behaviours

The rule (Q11 / Q14 of the restructure CR, carried by the intent): two distinct observable
behaviours make two SwRS; the cases of one behaviour (refusals, boundaries, failures) stay its
scenarios and are never split off. The coder reads each SwRS whose description has more than one
SHALL or joins outcomes with "and" (for example SwRS-DIAG-001: drawing, compact size, hiding
during edit), decides by that rule, and lists every SwRS read with the decision and its reason in
the PR ("split" or "one behaviour: clauses made scenarios").

For each split:

- The original keeps its id, `uuid`, its main behaviour and the ids of the scenarios it keeps
  (gaps allowed).
- Each other behaviour is a new SwRS created with
  `uv run --no-sync --group requirements okfreq new swrs` in the same scope, `--lifecycle proposed`,
  never a hand id; its scenarios are numbered from `S1` in body order; it keeps the parents
  (`derives_from`) and the `depends_on` of the original that serve it; the two parts get
  `relates_to` each other, both directions.
- Markers follow the scenarios: every `@tests_req <old>#S<n>` (and `@accepts_req`, if any) on a
  moved scenario is rewritten to the new id and its new fragment; a marker without fragment is set
  to the part (or parts) whose behaviour the test checks. The new SwRS gets its own
  `@implements_req` at the code that produces its behaviour (it may sit next to the original's
  marker on the same function), within the 3-id cap of a marker block; `scripts/marker-baseline.json`
  does not grow.
- Every other citation of the original id that means the moved behaviour follows: Main paths of
  StRS (in these scopes and in others), `depends_on`, Related requirements, comments, test titles,
  docs and the writing skill. The coder searches the repository for the original id to find them.
- New ids are added by this branch only in the four scopes; parts 2 to 4 add ids only in their
  own scopes, so `just requirements-ids-check` holds along the stack.

### 4. Approved StRS

The owner agreed (Q2, recorded in `02-answers.md` and here, as `project.guidelines.md`,
"Approved requirements", asks): the rewrite may reword approved StRS, form only, same meaning.
The approved StRS of the four scopes (old ids StRS-DIAG-001, StRS-DIAG-006, both parts of
StRS-GFM-002, and any other the mapping places here) are reworded under sections 1 and 2 with
their meaning kept: no scenario, criterion or Main path state added, removed or changed in
meaning. For each one changed: `approved_by` set to the owner's email (`owner_email`, else
`default_owner_email`) and `approved_at` to the time of the change (ISO 8601 with its UTC offset);
the PR body lists it under "Approved requirements changed" with the old and new title,
description and user need side by side; the agent that opens the PR requests the owner's review,
and the PR is not merged before that review. A rewording that would change the meaning of an
approved StRS is not made: the StRS keeps that text and the PR lists it with its remaining
warnings.

### 5. Log

One dated entry in `requirements/tiers/log.md` (`## YYYY-MM-DD`, topic in `### ...`): the four
scopes reworded under the new guidelines; each split (original id, the scenarios that moved, the
new id and its scenarios, the markers rewritten or added); the approved StRS changed and the
owner's agreement they rest on (Q2); the "Meaning corrected" list; the warning counts of the
evidence. Then `just requirements-update` (generated fields, Links blocks, indexes, coverage).

### 6. Wording check

No change to `scripts/check_requirement_wording.py` nor to the `requirements-lint` recipe: the
checks stay advisory warnings in this CR (Q1; the switch to `--strict` is part 4). The four scopes
reach zero warnings of every rule; the other scopes keep theirs.

## Out of scope

- The other nine scopes (parts 2 to 4), and the switch of `one-shall` and `description-length` to
  blocking (part 4).
- Any change of behaviour, code, test assertion or UI; any new test, including for an uncovered
  new scenario (Q3 (a)).
- Moving requirements between scopes or renumbering (the restructure CR); a requirement that
  turns out to belong to another scope stays in place and is listed in the PR (Q3 (c)).
- A wording test shared by the four parts (Q3 (b)).
- Naming the table form in `tables` SwRS (part 2); the "Rationale" of SwRS-REVIEW-231 and
  SwRS-BLOCK-047 (part 3).
- Near-duplicates and odd parents of the audit (D4 to D6).
- Changes to the wording script, the guidelines or the glossary; a gap found in them is reported.

## Evidence

All at the head under test, on the shipped files (Q3 (b)).

1. **Wording check clean in the four scopes.** `just requirements-lint` passes; the PR quotes the
   lines of `scripts/check_requirement_wording.py` (its default run) whose path is under
   `requirements/tiers/{strs,swrs}/{gfm,markdown-extensions,myst,diagrams}/`: none, for every
   rule. It also quotes the warning count per rule for the whole bundle at the base and at the
   head: the four scopes go to 0, the other scopes' counts do not change.
2. **Rules the script cannot see**, each a search of the eight folders quoted in the PR with its
   result:
   - no `description` without "Markdown OKF Studio SHALL", "the page SHALL" or "the host SHALL",
     and no "the Studio SHALL", "the extension SHALL", "the preview SHALL";
   - every StRS `user_need` starts with "A " followed by an actor of the glossary and holds
     "needs" and "so that"; no first-person word (I, me, my, we, our) in a `user_need` or a
     "Preserved stakeholder intent" section;
   - no SwRS scenario heading without a kind (`### Scenario S<n>:`), no `### Use case diagram` and
     no `### Rationale` in a SwRS;
   - section order: in every SwRS, `### Verification notes` comes before `### Known issues` and
     `### Related requirements`; in every StRS, the order of section 2;
   - every StRS and SwRS has `title` equal to its `## ` heading and `description` equal to its
     Normative behavior text.
3. **No marker lost, by trace.** `uv run --no-sync --group requirements okfreq trace requirements
   --json` at the base (the restructure branch head, or `main` once it has merged) and at the head.
   For every requirement not split, in every scope, the sets of implementing, testing and accepting
   files and the count of marker lines per verb and fragment are equal. For each split, the PR
   shows a table: base scenarios and marker counts of the original against the head counts of the
   original plus its new parts, each fragment followed to its new id; the only differences are the
   added `@implements_req` lines of the new parts and the `@tests_req` lines added on existing
   tests for new scenarios (section 2), each listed. `just check-markers` passes with no growth of
   `scripts/marker-baseline.json`; `okfreq validate --check-links --project-root .` passes.
4. **No behaviour change.** `git diff --name-only <base>...HEAD` lists only: requirement files of the
   four scopes; generated fields and Links blocks of other requirement files (from
   `just requirements-update`); Main paths, `depends_on` or Related requirements of other StRS
   or SwRS that cite a split id (each listed); `requirements/tiers/log.md` and the generated
   indexes; and source, test, doc or skill files whose `git diff -U0` changes only marker lines,
   comments or test titles. The PR quotes that check.
5. **Splits and decisions.** The PR lists every SwRS read under section 3 with "split" or "one
   behaviour" and the reason; for each split, its scenarios and where each went, and the
   `relates_to` pair in the Links blocks at the head. The "Meaning corrected", "Uncovered
   scenarios" and "Requirements in the wrong scope" lists are in the PR (each may be empty, and
   says so).
6. **Approved StRS.** The PR section "Approved requirements changed" (section 4), with
   `approved_by` and `approved_at` set at the head (`okfreq validate` passes) and the owner's
   review requested on the PR before the merge.
7. **Gate.** `just requirements-ids-check` (against the refs in flight at push time), `just check`
   and `just preflight` (on Windows the static and security stages) pass.

## Questions for the Chief of Staff

None: the grill's answers (Q1 to Q3) settle the points the previous run left open.

