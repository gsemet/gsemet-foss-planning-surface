# Rewrite requirement texts, part 2: frontmatter, preview, tables, trust

Relayed on the owner's order from the Chief of Staff of a stray local planning folder (`.agents/changes/` of the repository, `1-inbox/rewrite-requirement-texts-part-2-frontma`); nothing here was ever run on this surface. Read the text below whole; the specification was written and critiqued there, judge it again before use.

Order: runs after the CR `restructure-requirements-pure-gfm-scope` (this relay's first item).

## Intent

# Rewrite requirement texts, part 2: frontmatter, preview, tables, trust

Rewrite the in-force requirements of the scopes below so they follow the requirements guidelines delivered by the restructure CR (restructure-requirements-pure-gfm-scope-): titles in one third-person form; descriptions as one EARS sentence with a single SHALL (60 words at most) and the system name chosen by the owner as subject; user needs in the third person ("A writer needs ... so that ..."), nothing in the first person; refusals, boundaries and failures as scenarios, not extra SHALLs; SwRS that carry several behaviours split (new IDs by `okfreq new`, markers moved with the code and tests); implementation details (message names, attributes, pixels, milliseconds, code) moved from titles and descriptions to the verification notes; every scenario carries a kind; no use case diagram in a SwRS; no "Rationale" section in a SwRS (moved to the StRS or to the verification notes).

Constraint: markers (@implements_req / @tests_req / @accepts_req) move with any split or renumbering; verification by `okfreq trace` counts before and after; approved StRS follow the owner's agreement recorded in the restructure CR. The wording checks stay advisory warnings in this CR unless stated below.

Why four CRs: the owner asked (2026-12-15) to cut the rewrite of about 100 StRS and 560 SwRS into several reviewable CRs, all in the running batch batch-01, one after the other in a stack. Parts: 1 syntax scopes (gfm, markdown-extensions, myst, diagrams); 2 frontmatter, preview, tables, trust; 3 editing, review; 4 workspace, embed, delivery and the switch of the wording checks to blocking.

This CR: part 2 of 4. Scopes: frontmatter, preview, tables, trust.

Depends on: rewrite-requirement-texts-under-the-new- (part 1).


## Answers

Short name: `req-rewrite-2`

1. req-rewrite-2-Q1: **Destination and split.** Owner: running batch batch-01, cut into several CRs (part 2 of four, see 01-intent.md). Destination: running batch batch-01.
2. req-rewrite-Q2: **Approved StRS.** Owner: yes, form only. The rewrite may reword approved StRS (same meaning, new form); the CR lists each approved StRS it changed in the PR body for the owner's review before the merge. The agreement is recorded here as the project guideline "Approved requirements" asks.
3. Griller's decisions on the writers' questions (routine gaps, said to the owner): (a) a refusal, boundary or failure that becomes a scenario and has no test: the PR lists it as uncovered, no new test (behaviour unchanged, constitution); (b) no shared wording test across the four parts: each part proves its scopes by the wording script output filtered to them (zero warnings), searches for the rules the script cannot see (subject name, third-person needs, scenario kinds, section order), the `okfreq trace` before/after comparison, and a diff check that only requirement files and marker, comment or test-title lines change; (c) a requirement that sits in the wrong scope after the restructure is left in place and listed in the PR (for example SwRS-CORE-090, TRUST-096 and TRUST-097 for `preview`/`trust`); moving it is a later decision, not this CR's.
4. Griller's decision (routine gap, said to the owner): the restructure CR's test `test/build/test_check_requirement_wording.py` must not hard-code warnings of the shipped bundle that the rewrite removes (the imperative titles of StRS-LIFE-025 and SwRS-REVIEW-252..255 under their new ids). The Chief of Staff is asked to have CR-101 use prepared texts for those cases from the start (option b). Whatever CR-101 does, a rewrite part that finds such a shipped-bundle expectation in the test moves that case to a prepared text inside the test, the only change to the test it may make (option a as the fallback); the four titles are reworded as planned, never kept imperative to please the test.


## Change specification (as written there)

# Rewrite requirement texts, part 2: frontmatter, preview, tables, trust

Short name: `req-rewrite-2`. Part 2 of 4 of the rewrite of the requirement texts, in the running
batch `batch-01` (Q1), one after the other in a stack: part 1
`rewrite-requirement-texts-under-the-new-` (gfm, markdown-extensions, myst, diagrams), this CR,
part 3 `rewrite-requirement-texts-part-3-editing` (editing, review), part 4
`rewrite-requirement-texts-part-4-workspa` (workspace, embed, delivery, and the switch of the
wording checks to blocking). All four come after the restructure CR
`restructure-requirements-pure-gfm-scope-` (CR-101, short name `req-restructure`), which delivers
the scopes, the new ids, the guidelines and the wording check this CR applies. This CR's base is
part 1's branch head (or `main` once part 1 has merged).

## Goal

Every in-force requirement of the scopes `frontmatter`, `preview`, `tables` and `trust` reads the
way the requirements guidelines delivered by the restructure CR say: a person or an agent who opens
one of them finds a short third-person title, one statement with one SHALL and "Markdown OKF
Studio" as its subject, a user need in the third person, the cases of the behaviour as scenarios
with their kind, and the implementation details (message names, attributes, pixels, milliseconds,
code) in the verification notes, not in the title or the statement. A SwRS that holds two
behaviours becomes two SwRS. Nothing the extension does changes: only the texts, and the markers
that follow a split.

## What this specification relies on

Read on `main` at `abe058dd` (2026-12-15), before the restructure CR merges. Ids below are the old
ones, shortened (`<tier>-<token>-<n>`); the coder reads every new id from
`requirements/id-mapping-2026-12.csv` (and its `.md`), delivered by the restructure CR, at the base.

- The restructure CR delivers: the 13 scopes and their ids; the id mapping; the sections "Scopes",
  "Identifiers", "StRS or SwRS", "Structure", "Actors", "Statement", "User need", "Title" and
  "Examples to follow" of `requirements/guidelines/project.guidelines.md`; the glossary entries
  "Markdown OKF Studio", "the page", "the host" and the actors in `.agents/glossary/common.md`; and
  `scripts/check_requirement_wording.py`, run by `just requirements-lint`, which warns
  `<path>: <id>: <rule>: <detail>` for the rules `one-shall`, `description-length`,
  `implementation-detail`, `title-length`, `title-imperative` and exits 0 unless `--strict`. Where
  the merged guidelines say more or otherwise than this specification, the guidelines win and the
  PR says so.
- The four scopes take from these old scopes (restructure spec, section 1): `frontmatter` from
  `frontmatter-schema` and `frontmatter-editing`; `preview` from the rest of `rendering-core`,
  `layout-width`, `theme-zoom`, `toolbar-navigation` and the setting part of SwRS-CODE-039;
  `tables` from the editing part of `table-editing`; `trust` from `trust-security` minus packaging
  (SwRS-TRUST-074, 075, 092..095, to `delivery`) and the embed requirements (SwRS-TRUST-098..101,
  to `embed`). The scope at the base decides which requirement is in this CR.
- In force in those old scopes, without the named moves: about 40 StRS (frontmatter 7, preview 18,
  tables 8, trust 7) and 151 SwRS (frontmatter 34, preview 69, tables 27, trust 21).
- What the wording rules see today in them (a rough read-only count; the script is the reference):
  - a description with no SHALL or more than one: 26 SwRS (SwRS-CORE-070, 071, 072, 079, 090;
    LAYOUT-032, 043, 044; THEME-034; TOOLBAR-010, 012, 129, 130, 136, 137; TABLE-064, 094, 122,
    123, 124; FMSCHEMA-005, 093; TRUST-002, 005, 059, 097) and 1 StRS (StRS-TABLE-002);
  - a description of more than 60 words: about 80 SwRS and 7 StRS;
  - a title of more than 70 characters: about 38 SwRS and 9 StRS;
  - backticks, pixels or milliseconds in a title or description: about 25 SwRS, 13 of them in
    `frontmatter-schema`;
  - a first-person user need ("As a writer, I ..."): 35 of the 40 StRS; the body section
    "Preserved stakeholder intent" repeats the user need word for word (for example
    StRS-LAYOUT-003);
  - "the Studio" or "the extension" as subject: every StRS and a few SwRS;
  - a scenario heading without a kind: none found; a SwRS with a "Use case diagram": SwRS-CORE-090
    (if it is still in `preview` at the base); a SwRS with a "Rationale" section: none.
- Approved StRS in these scopes (5): StRS-CORE-001 ("A reader reads a faithful rendering of any
  document"), StRS-LAYOUT-001, StRS-LAYOUT-003, StRS-TABLE-001, StRS-TRUST-015, re-approved by the
  restructure CR (its Q8). The coder checks the mapping for any other approved StRS placed in the
  four scopes. Every other requirement of the four scopes is `proposed`.
- StRS Main paths cite SwRS of other scopes and the reverse (for example StRS-LAYOUT-003 cites
  SwRS-LIFE-169 and is derived by SwRS-DIAG-021), with "Option" lines naming a scenario kind.
  `docs/security-evidence.md` cites many `trust` ids, some with a scenario.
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
| `02-answers.md` Q1 | Running batch `batch-01`; this CR is part 2 of four (frontmatter, preview, tables, trust), after part 1 | Goal; whole specification |
| `02-answers.md` Q2 | Owner: yes, form only. The rewrite may reword approved StRS (same meaning, new form); the PR lists each approved StRS changed for the owner's review before the merge. This is the recorded agreement "Approved requirements" asks for | 4; Evidence 6 |
| `02-answers.md` 3(a) | A refusal, boundary or failure that becomes a scenario and has no test: listed in the PR as uncovered, no new test | 2; Evidence 5 |
| `02-answers.md` 3(b) | No shared wording test across the four parts: this part proves its scopes by the wording script output filtered to them (zero warnings), searches for the rules the script cannot see, the `okfreq trace` before/after comparison, and a diff check that only requirement files and marker, comment or test-title lines change | Evidence 1..4 |
| `02-answers.md` 3(c) | A requirement in the wrong scope after the restructure (for example SwRS-CORE-090, TRUST-096, TRUST-097 in `preview` / `trust`) is left in place and listed in the PR; moving it is a later decision | Out of scope; Evidence 5 |
| Intent | Titles in one third-person form | 1 |
| Intent | Description: one EARS sentence, one SHALL, at most 60 words, subject "Markdown OKF Studio" | 1 |
| Intent | User needs in the third person ("A writer needs ... so that ..."), nothing in the first person | 1 |
| Intent | Refusals, boundaries and failures as scenarios, not extra SHALLs | 2 |
| Intent | SwRS with several behaviours split: new ids by `okfreq new`, markers moved with the code and tests | 3 |
| Intent | Implementation details moved from titles and descriptions to the verification notes | 1 |
| Intent | Every scenario carries a kind; no use case diagram and no "Rationale" section in a SwRS | 2 |
| Intent | Markers move with any split; verification by `okfreq trace` before and after | 3; Evidence 3 |
| Intent | The wording checks stay advisory warnings in this CR | 6 |
| Restructure Q3 (left to this part) | Each `tables` SwRS names the table form it covers: "for a pipe table", "for a list-table", "for any table form" | 1; Evidence 2 |

## What changes

The coder works scope by scope (`frontmatter`, `preview`, `tables`, `trust`), one commit per scope,
then one commit per split if that reads better; commit messages follow
`.agents/guidelines/git-commit-message.guidelines.md`. Every in-force StRS and SwRS (`draft`,
`proposed`, `approved`) under `requirements/tiers/strs/<scope>/` and
`requirements/tiers/swrs/<scope>/` of the four scopes is read against the code and tests it cites
before it is reworded: the text says what the extension does today.

### 1. Frontmatter and statement of every requirement

- `title` (and the `## <title>` heading of the body, kept identical): third person, present tense,
  subject first, no final period, at most 70 characters, no imperative, no bare noun phrase, no
  implementation detail. A StRS title names its actor from the glossary's closed list (writer,
  reader, reviewer, agent, host application developer).
- `description` (and the text of `### Normative behavior`, kept identical): one EARS sentence
  (When / While / Where / If ... then) with one SHALL, at most 60 words. Subject "Markdown OKF
  Studio"; "the page" or "the host" only in a SwRS whose actor is the page or the host, as the
  glossary defines them. "The Studio SHALL", "the extension SHALL" and "the preview SHALL" are gone
  from these scopes.
- No message name, attribute, class name, pixel or millisecond value, inline code or backticks in
  `title` or `description`. Each detail removed goes to `### Verification notes` of the SwRS (for a
  StRS, to `### Rationale and constraints`), unless a scenario already carries it; nothing is lost.
- StRS `user_need` (and `### Preserved stakeholder intent`, kept identical): "A <actor> needs
  <need> so that <benefit>.", the actor from the glossary's list, nothing in the first person (no
  I, me, my, we, our). A need that names two actors today ("As a writer or team, ...; as a reader,
  ...") keeps both, in the third person, the StRS's own actor first.
- In `tables`, every SwRS says in its title or statement which table form it covers: "for a pipe
  table", "for a list-table" or "for any table form". The coder reads the code and tests of each to
  name the form it really covers (for example the in-place cell editor of a pipe table cell, or the
  conversion between pipe, list-table and HTML forms).

### 2. Body of every requirement

- A clause removed from a description because it is a refusal, a boundary or a failure becomes a
  scenario `### Scenario S<n> (<kind>): <title>`, unless an existing scenario already says it (then
  the clause is only removed). A new scenario takes the next unused id, in body order, with its
  entry in `scenarios:`. A clause that is the rationale of a StRS goes to its
  `### Rationale and constraints`.
- Every scenario heading has a kind (`nominal`, `boundary`, `refusal`, `failure`) that matches what
  it says; the `scenarios:` entries follow the headings; existing scenario ids keep their numbers.
- A test that already checks a new scenario gets `@tests_req <SwRS-ID>#S<n>` (one line per
  scenario, per "Scenario and path markers"), only when reading the test shows it checks that case;
  never a fragment by guess. A new scenario that no test checks is listed in the PR as uncovered;
  no new test is written (3(a)).
- Section order per "Structure": a StRS: Normative behavior, Preserved stakeholder intent,
  Rationale and constraints, Use case diagram, Main paths, generated Links; a SwRS: Normative
  behavior, scenarios, Verification notes, then the optional Known issues and Related
  requirements, then the generated Links. A SwRS loses any "Use case diagram" section
  (SwRS-CORE-090 today, if it is in `preview` at the base): what it explains of the behaviour goes
  to the Verification notes. A SwRS "Rationale" section, if one is found, goes to its StRS's
  "Rationale and constraints" or to its Verification notes.
- The StRS `### Main paths` keep their states and citations, except where a split (section 3) or a
  new scenario kind changes what they cite.
- A text found wrong against the code is corrected to what the code does and listed in the PR under
  "Meaning corrected"; a behaviour that is a bug stays as it behaves, under "Known issues", and is
  reported to the Chief of Staff for the backlog. No code changes. On an approved StRS, a meaning
  correction is not made (Q2 is form only): it is reported in the PR and to the Chief of Staff.

### 3. Splits of SwRS that carry two behaviours

Two distinct observable behaviours make two SwRS; the cases of one behaviour (refusals,
boundaries, failures) stay its scenarios and are never split off ("Granularity"). The coder reads
each SwRS of the 26 listed above, and any other whose description joins two outcomes, decides by
that rule from the SwRS and its code, and lists every SwRS read in the PR with "split" or "one
behaviour: clauses made scenarios" and the reason.

For each split:

1. The original keeps its id, `uuid`, parents, its main behaviour and the ids of the scenarios it
   keeps (gaps allowed, never reused).
2. Each other behaviour is a new SwRS created with
   `uv run --no-sync --group requirements okfreq new swrs TITLE --description ... --project
   markdown-okf-schema-studio --scope <scope> --derives-from <the same StRS> --lifecycle proposed`,
   in the same scope, never a hand id; its scenarios are numbered from `S1` in body order; it keeps
   the `depends_on` of the original that serve it; the two parts `relates_to` each other, both
   directions.
3. Markers follow the scenarios, in the same commit: every `@tests_req <old>#S<n>` (and
   `@accepts_req`, if any targets it) on a moved scenario is rewritten to the new id and fragment;
   a marker without fragment is set to the part or parts whose behaviour the test checks. The new
   SwRS gets its own `@implements_req` at the code that produces its behaviour (the original keeps
   its marker only on code that still produces its behaviour), within the 3-id cap of a marker
   block; `scripts/marker-baseline.json` does not grow.
4. Every other citation of the original id that means the moved behaviour follows: Main paths of
   StRS (in any scope), `depends_on`, `relates_to`, Related requirements, comments, test titles, and
   the lines of `docs/security-evidence.md`, `docs/how-we-test.md`, `CONTRIBUTING.md`, `.agents/`,
   `skills/` and `scripts/` that name it; the coder searches the repository for the original id.
   History files (`CHANGELOG.md`, `docs/releases-notes/`, past entries of
   `requirements/tiers/log.md`, the restructure's id mapping) are not edited.
5. A StRS is never split by this CR: StRS-TABLE-002, whose statement has two SHALLs, is reworded
   into one.
6. New ids are added only in the four scopes, so `just requirements-ids-check` holds along the
   stack.

### 4. Approved StRS

The five approved StRS (StRS-CORE-001, StRS-LAYOUT-001, StRS-LAYOUT-003, StRS-TABLE-001,
StRS-TRUST-015 by old id, and any other the mapping places in the four scopes) are reworded under
sections 1 and 2 with their meaning kept, on the owner's agreement recorded in `02-answers.md` Q2
("yes, form only"), per `project.guidelines.md`, "Approved requirements": `approved_by` the
owner's email, `approved_at` the date and time of the change (ISO 8601 with its UTC offset); the PR
body lists them under "Approved requirements changed" with old and new title, description and user
need side by side, and the agent that opens the PR requests the owner's review before the merge. If
one of them cannot reach the rules without a change of meaning, its meaning stays, its remaining
warning is listed in the PR, and the case is reported to the Chief of Staff.

### 5. Log

One dated entry in `requirements/tiers/log.md` (`## YYYY-MM-DD`,
`### Rewrite of the requirement texts, part 2: frontmatter, preview, tables, trust`): the four
scopes reworded under the guidelines; each split (original id, the scenarios that moved, the new id
and its scenarios, the markers rewritten or added); the approved StRS changed and the agreement
they rest on (this CR's Q2); the "Meaning corrected" and "Known issues" lists; the warning counts of
Evidence 1. Then `just requirements-update` (generated fields, Links blocks, indexes, coverage).

### 6. Wording check

No change to `scripts/check_requirement_wording.py` nor to the `requirements-lint` recipe: the
checks stay advisory in this CR (the switch of `one-shall` and `description-length` to blocking is
part 4). The four scopes reach zero warnings of every rule; the other scopes' counts do not change
except where a split citation edit touches them.

## Out of scope

- The other nine scopes (parts 1, 3, 4), except a citation in them that a split of this CR changes
  (section 3, step 4); the switch of the wording checks to blocking (part 4).
- Moving a requirement to another scope, changing a scope, a token or the mapping (3(c)). A
  requirement that sits in the wrong scope at the base (likely SwRS-CORE-090, the requirements lint
  of use case diagrams, toward `delivery`; SwRS-TRUST-096 and TRUST-097, the standalone and framed
  pages, toward `embed`; and any table-rendering SwRS left in `tables`) is reworded where it is and
  listed in the PR.
- Any change of behaviour, code (other than marker lines, comments and test titles that cite a
  split id), test assertion, setting or UI; any new test (3(a), 3(b)).
- The guidelines, the glossary and the wording script; a gap found in them is reported.
- Near-duplicates, export consolidation and odd parents (restructure audit D4..D6).

## Evidence

All at the head under test, on the shipped files; each command and its output is quoted in the PR.

1. **Wording check clean in the four scopes.** `just requirements-lint` passes; the lines of
   `scripts/check_requirement_wording.py` (its default run) whose path is under
   `requirements/tiers/{strs,swrs}/{frontmatter,preview,tables,trust}/`: none, for every rule. The
   PR also quotes the warning count per rule for the whole bundle at the base and at the head: the
   four scopes go to 0, the other scopes' counts do not grow.
2. **Rules the script cannot see**, each a search of the eight folders, quoted with its result:
   - no `description` without "Markdown OKF Studio SHALL", "the page SHALL" or "the host SHALL",
     and no "the Studio SHALL", "the extension SHALL", "the preview SHALL";
   - every StRS `user_need` starts with "A " followed by an actor of the glossary and holds "needs"
     and "so that"; no first-person word (I, me, my, we, our) in a `user_need` or a "Preserved
     stakeholder intent" section;
   - no SwRS scenario heading without a kind (`### Scenario S<n>:`), no `### Use case diagram` and
     no `### Rationale` in a SwRS;
   - section order: in every SwRS, `### Verification notes` comes before `### Known issues` and
     `### Related requirements`; in every StRS, the order of section 2;
   - every StRS and SwRS has `title` equal to its `## ` heading and `description` equal to its
     Normative behavior text;
   - in `tables`, every SwRS title or description holds "pipe table", "list-table" or "any table
     form".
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
   the four scopes; generated fields and Links blocks of other requirement files (from
   `just requirements-update`); Main paths, `depends_on`, `relates_to` or Related requirements of
   other requirements that cite a split id (each listed); `requirements/tiers/log.md` and the
   generated indexes; and source, test, doc, skill or script files whose `git diff -U0` changes only
   marker lines, comments or test titles that cite a split id.
5. **Decisions listed.** The PR lists: per scope, each requirement with its old and new title and
   statement (a generated table is fine); every SwRS read under section 3 with "split" or "one
   behaviour" and the reason, and for each split its scenarios, where each went and the
   `relates_to` pair; the table form of each `tables` SwRS; the new scenarios with no test, as
   uncovered; the "Meaning corrected" and "Known issues" lists; the requirements found in the wrong
   scope (3(c)).
6. **Approved StRS.** The PR section "Approved requirements changed" (section 4), with
   `approved_by` and `approved_at` set and the owner's review requested.
7. **Gate.** `just requirements-ids-check` (against the refs in flight at push time), `just check`
   and `just preflight` (on Windows the static and security stages) pass.

## Questions for the Chief of Staff

None: `02-answers.md` Q2 and 3(a)..(c) answer the three questions of the previous draft (approved
StRS, a requirement in the wrong scope, a shared test with part 1).

