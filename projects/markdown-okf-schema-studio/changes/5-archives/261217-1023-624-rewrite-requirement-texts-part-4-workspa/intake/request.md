# Rewrite requirement texts, part 4: workspace, embed, delivery, checks

Relayed on the owner's order from the Chief of Staff of a stray local planning folder (`.agents/changes/` of the repository, `1-inbox/rewrite-requirement-texts-part-4-workspa`); nothing here was ever run on this surface. Read the text below whole; the specification was written and critiqued there, judge it again before use.

Order: runs after the CR `restructure-requirements-pure-gfm-scope` (this relay's first item).

## Intent

# Rewrite requirement texts, part 4: workspace, embed, delivery, checks

Rewrite the in-force requirements of the scopes below so they follow the requirements guidelines delivered by the restructure CR (restructure-requirements-pure-gfm-scope-): titles in one third-person form; descriptions as one EARS sentence with a single SHALL (60 words at most) and the system name chosen by the owner as subject; user needs in the third person ("A writer needs ... so that ..."), nothing in the first person; refusals, boundaries and failures as scenarios, not extra SHALLs; SwRS that carry several behaviours split (new IDs by `okfreq new`, markers moved with the code and tests); implementation details (message names, attributes, pixels, milliseconds, code) moved from titles and descriptions to the verification notes; every scenario carries a kind; no use case diagram in a SwRS; no "Rationale" section in a SwRS (moved to the StRS or to the verification notes).

Constraint: markers (@implements_req / @tests_req / @accepts_req) move with any split or renumbering; verification by `okfreq trace` counts before and after; approved StRS follow the owner's agreement recorded in the restructure CR. The wording checks stay advisory warnings in this CR unless stated below.

Why four CRs: the owner asked (2026-12-15) to cut the rewrite of about 100 StRS and 560 SwRS into several reviewable CRs, all in the running batch batch-01, one after the other in a stack. Parts: 1 syntax scopes (gfm, markdown-extensions, myst, diagrams); 2 frontmatter, preview, tables, trust; 3 editing, review; 4 workspace, embed, delivery and the switch of the wording checks to blocking.

This CR: part 4 of 4. Scopes: workspace, embed, delivery. Also: the wording checks one-shall and description-length of just requirements-lint become blocking (the other checks stay advisory), and every in-force requirement of every scope passes them.

Depends on: part 3 of the rewrite.


## Answers

Short name: `req-rewrite-4`

1. req-rewrite-4-Q1: **Destination and split.** Owner: running batch batch-01, cut into several CRs (part 4 of four, see 01-intent.md). Destination: running batch batch-01.
2. req-rewrite-Q2: **Approved StRS.** Owner: yes, form only. The rewrite may reword approved StRS (same meaning, new form); the CR lists each approved StRS it changed in the PR body for the owner's review before the merge. The agreement is recorded here as the project guideline "Approved requirements" asks.
3. Griller's decisions on the writers' questions (routine gaps, said to the owner): (a) a refusal, boundary or failure that becomes a scenario and has no test: the PR lists it as uncovered, no new test (behaviour unchanged, constitution); (b) no shared wording test across the four parts: each part proves its scopes by the wording script output filtered to them (zero warnings), searches for the rules the script cannot see (subject name, third-person needs, scenario kinds, section order), the `okfreq trace` before/after comparison, and a diff check that only requirement files and marker, comment or test-title lines change; (c) a requirement that sits in the wrong scope after the restructure is left in place and listed in the PR (for example SwRS-CORE-090, TRUST-096 and TRUST-097 for `preview`/`trust`); moving it is a later decision, not this CR's.
4. Griller's decision (routine gap, said to the owner): the restructure CR's test `test/build/test_check_requirement_wording.py` must not hard-code warnings of the shipped bundle that the rewrite removes (the imperative titles of StRS-LIFE-025 and SwRS-REVIEW-252..255 under their new ids). The Chief of Staff is asked to have CR-101 use prepared texts for those cases from the start (option b). Whatever CR-101 does, a rewrite part that finds such a shipped-bundle expectation in the test moves that case to a prepared text inside the test, the only change to the test it may make (option a as the fallback); the four titles are reworded as planned, never kept imperative to please the test.
5. Griller's decisions on the part 4 writer's questions (routine gaps, said to the owner): (a) the wording check gets its SwRS: this CR creates one SwRS in `delivery` with `okfreq new` (the lint of the wording of requirements: one SHALL and the description length fail `just requirements-lint`), deriving from the `delivery` StRS about the requirements site and traceability (the new id of StRS-CORE-008; the writer confirms it reads right, else the closest `delivery` StRS), with the markers on the script and its test; (b) an approved StRS that still fails `one-shall` or `description-length` after a form-only rewording (shortening, moving the detail to scenarios) does not get a change of meaning here: the script reads a short committed exception list (one line per requirement id with its reason), each entry named in the PR for the owner's review; the list starts empty and is expected to stay empty.


## Change specification (as written there)

# Rewrite requirement texts, part 4: workspace, embed, delivery, checks

Short name: `req-rewrite-4`. Part 4 of 4 of the rewrite of the requirement texts, in the running
batch `batch-01` (Q1), one after the other in a stack: part 1
`rewrite-requirement-texts-under-the-new-` (gfm, markdown-extensions, myst, diagrams), part 2
`rewrite-requirement-texts-part-2-frontma` (frontmatter, preview, tables, trust), part 3
`rewrite-requirement-texts-part-3-editing` (editing, review), then this CR. All four come after the
restructure CR `restructure-requirements-pure-gfm-scope-` (CR-101, short name `req-restructure`),
which delivers the scopes, the new ids, the guidelines and the wording check. This CR's base is
part 3's branch head (or `main` once part 3 has merged).

## Goal

Two things, in this order:

1. Every in-force requirement of the scopes `workspace`, `embed` and `delivery` reads the way the
   requirements guidelines delivered by the restructure CR say: a short third-person title, one
   statement with one SHALL and "Markdown OKF Studio" as its subject, a user need in the third
   person, the cases of the behaviour as scenarios with their kind, and the implementation details
   (message names, API names, attributes, pixels, milliseconds, code) in the verification notes. A
   SwRS that holds two behaviours becomes two SwRS. Nothing the extension does changes: only the
   texts, and the markers that follow a split.
2. Once the whole bundle is reworded (parts 1 to 4), the two wording checks `one-shall` and
   `description-length` of `just requirements-lint` stop being advisory: a requirement with no
   SHALL, more than one SHALL or a description of more than 60 words fails the lint, in every
   scope, from now on. The other three checks (`implementation-detail`, `title-length`,
   `title-imperative`) stay advisory warnings, for good (restructure decision 19a).

## What this specification relies on

Read on `main` at `abe058dd` (2026-12-15), before the restructure CR merges. Ids below are the old
ones, shortened (`<tier>-<token>-<n>`); the coder reads every new id from
`requirements/id-mapping-2026-12.csv` (and its `.md`), delivered by the restructure CR, at the base.

- The restructure CR delivers: the 13 scopes and their ids; the id mapping; the sections "Scopes",
  "Identifiers", "StRS or SwRS", "Structure", "Actors", "Statement", "User need", "Title" and
  "Examples to follow" of `requirements/guidelines/project.guidelines.md`; the glossary entries
  "Markdown OKF Studio", "the page", "the host" and the actors in `.agents/glossary/common.md`
  (writer, reader, reviewer, agent, host application developer; maintainer only in `delivery`);
  `scripts/check_requirement_wording.py`, run by `just requirements-lint` after
  `scripts/check_main_paths.py`, which warns `<path>: <id>: <rule>: <detail>` for the rules
  `one-shall`, `description-length`, `implementation-detail`, `title-length`, `title-imperative`,
  ends with `requirement wording: <n> requirements checked, <w> warnings (advisory)`, exits 0 by
  default and, under `--strict`, exits 1 on a `one-shall` or `description-length` warning only; its
  test `test/build/test_check_requirement_wording.py` (in the `release-tests` list of the
  `justfile`); and a line of `docs/how-we-test.md` ("What is not enforced yet") saying the wording
  warnings are not blocking yet. Where the merged files say more or otherwise than this
  specification, they win and the PR says so.
- The restructure test runs the script on the shipped bundle and expects, today, a
  `title-imperative` warning on the new ids of StRS-LIFE-025 ("Embed the Studio in a web
  application", which this CR rewords) and of SwRS-REVIEW-252..255 (which part 3 rewords). Once the
  bundle is reworded the shipped bundle can no longer hold those cases.
- The three scopes take from these old scopes (restructure spec, sections 1 and 2):
  - `workspace` (token `WORK`): `lifecycle-sync`, minus the embed and delivery moves. In force: 10
    StRS (LIFE-001, 003, 005, 007, 010, 014, 021, 022, 023, 024) and 55 SwRS (LIFE-001..004,
    018..218 in force, minus 204..217).
  - `embed` (`EMBED`): StRS-LIFE-025; SwRS-CORE-102..104, TRUST-098..101, TOOLBAR-139,
    BLOCK-287..289, REVIEW-256, LIFE-204..215. In force: 1 StRS, 24 SwRS.
  - `delivery` (`DELIV`): StRS-CORE-006 (writing skill), 007 (release), 008 (site); SwRS-CORE-069,
    073..076, 078, 080..087, 091..101 (site, release, CI, skill, marker check), TRUST-074, 075,
    092..095 (packaging), LIFE-216, 217 (the embed package's name, version and notes). In force: 3
    StRS, 33 SwRS.
  The scope at the base decides which requirement is in this CR.
- What the wording rules see today in them (a rough read-only count; the script is the
  reference):

  | Rule | workspace | embed | delivery |
  | --- | --- | --- | --- |
  | Description with no SHALL or more than one | 21 (StRS-LIFE-023; SwRS-LIFE-003, 039, 172, 176, 178, 180, 181, 186, 188, 189, 191, 192, 193, 194, 196, 198, 200, 202, 203, 218) | 19 (SwRS-BLOCK-287, 289; CORE-102, 103, 104; LIFE-204..210, 212, 214; REVIEW-256; TOOLBAR-139; TRUST-098, 099, 100) | 17 (SwRS-CORE-069, 074, 075, 076, 078, 080, 081, 082, 086, 087, 091, 092, 094, 095, 101; TRUST-093, 094) |
  | Description over 60 words | 22 | 0 | 13 |
  | Title over 70 characters | 21 | 14 | 7 |
  | Backticks, pixels or milliseconds in title or description | 3 (SwRS-LIFE-039, 094, 125) | 0 | 3 (SwRS-CORE-076, 096, 099) |
  | StRS user need in the first person | 10 of 10 | 1 of 1 | 0 of 3 (but none in the form "A ... needs ... so that ...") |
  | "the Studio / the extension / the preview SHALL" | 51 | 7 | 2 |

  Beyond the script's reach: API names in embed titles (`createStudio`, `setText`, `refresh`,
  `dispose` in SwRS-LIFE-204..207), message names in descriptions (`previewRevealLine` in
  SwRS-LIFE-181), "256 pixel PNG" in the title of SwRS-TRUST-074, the imperative title of
  StRS-LIFE-025; 21 workspace SwRS and 4 delivery SwRS (CORE-069, 073, 098, TRUST-075) put Known
  issues or Related requirements before the Verification notes; no scenario heading without a
  kind, no SwRS "Use case diagram" or "Rationale" section was found.
- Approved StRS in the three scopes: none (none of the 16 approved StRS of the restructure's list
  maps here). The coder checks the mapping at the base; if one is there, section 4 applies.
- StRS-LIFE-025, StRS-CORE-007 and StRS-CORE-008 are acceptance exceptions of the "Benches" section
  of `project.guidelines.md` and of `ACCEPTANCE_OUTSIDE_VSCODE` in
  `scripts/check-marker-companions.mjs`: their paths carry `@accepts_req` markers outside the
  VS Code acceptance files. `docs/security-evidence.md` cites the packaging and embed `trust` ids
  (TRUST-074, 075, 092..095, 098..101), some with a scenario.
- Rules that hold, unchanged by this CR: constitution section 1 (requirements say what the
  extension does today; a known bug is specified as it behaves, "Known issue: ..."; markers move
  with the code in the same commit; ids by `okfreq new` only) and section 3 (a behaviour change
  comes with a test that fails on the previous code; an assertion whose intent changes says why);
  `requirements.guidelines.md` ("Granularity": one SwRS is one observable behaviour with all its
  scenarios); `project.guidelines.md` ("Scenarios of a SwRS": ids from `S1` in body order, never
  reused, gaps allowed; "Scenario and path markers"; "Marker placement": at most 3 ids per marker
  block; "Approved requirements"; "During a change").

## Decisions carried

| Source | Decision | Where |
| --- | --- | --- |
| `02-answers.md` Q1 | Running batch `batch-01`; this CR is part 4 of four (workspace, embed, delivery, and the switch of the wording checks to blocking), after part 3 | Goal; whole specification |
| `02-answers.md` Q2 | Owner: yes, form only. The rewrite may reword approved StRS (same meaning, new form); the PR lists each approved StRS changed for the owner's review before the merge. This is the recorded agreement "Approved requirements" asks for | 4; Evidence 7 |
| `02-answers.md` 3(a) | A refusal, boundary or failure that becomes a scenario and has no test: listed in the PR as uncovered, no new test (behaviour unchanged) | 2; Evidence 6 |
| `02-answers.md` 3(b) | No shared wording test across the four parts: this part proves its scopes by the wording script output filtered to them (zero warnings), searches for the rules the script cannot see (subject name, third-person needs, scenario kinds, section order), the `okfreq trace` before/after comparison, and a diff check that only requirement files and marker, comment or test-title lines change | Evidence 1..4 |
| `02-answers.md` 3(c) | A requirement in the wrong scope after the restructure is left in place and listed in the PR; moving it is a later decision | 2; Out of scope; Evidence 6 |
| Intent | Titles in one third-person form | 1 |
| Intent | Description: one EARS sentence, one SHALL, at most 60 words, subject "Markdown OKF Studio" (the system name chosen by the owner) | 1 |
| Intent | User needs in the third person ("A writer needs ... so that ..."), nothing in the first person | 1 |
| Intent | Refusals, boundaries and failures as scenarios, not extra SHALLs | 2 |
| Intent | SwRS with several behaviours split: new ids by `okfreq new`, markers moved with the code and tests | 3 |
| Intent | Implementation details (message names, attributes, pixels, milliseconds, code) moved from titles and descriptions to the verification notes | 1 |
| Intent | Every scenario carries a kind; no use case diagram and no "Rationale" section in a SwRS | 2 |
| Intent | Markers move with any split; verification by `okfreq trace` before and after | 3; Evidence 3 |
| Intent | `one-shall` and `description-length` of `just requirements-lint` become blocking; the other checks stay advisory; every in-force requirement of every scope passes the two | 6; Evidence 5 |

## What changes

The coder works scope by scope (`workspace`, `embed`, `delivery`), one commit per scope, then one
commit per split if that reads better, then one commit for the switch to blocking (section 6);
commit messages follow `.agents/guidelines/git-commit-message.guidelines.md`. Every in-force StRS and
SwRS (`draft`, `proposed`, `approved`) under `requirements/tiers/strs/<scope>/` and
`requirements/tiers/swrs/<scope>/` of the three scopes is read against the code and tests it cites
before it is reworded: the text says what the extension does today.

### 1. Frontmatter and statement of every requirement

- `title` (and the `## <title>` heading of the body, kept identical): third person, present tense,
  subject first, no final period, at most 70 characters, no imperative, no bare noun phrase, no
  implementation detail. A StRS title names its actor from the glossary's closed list: in
  `workspace` a writer or a reader; in `embed` the host application developer (StRS-LIFE-025, whose
  imperative title "Embed the Studio in a web application" goes); in `delivery` an agent
  (StRS-CORE-006), a maintainer (StRS-CORE-007) or a reviewer (StRS-CORE-008).
- `description` (and the text of `### Normative behavior`, kept identical): one EARS sentence
  (When / While / Where / If ... then) with one SHALL, at most 60 words. Subject "Markdown OKF
  Studio"; "the page" or "the host" only in a SwRS whose actor is the page or the host, as the
  glossary defines them (in `embed`, for example, the protocol SwRS between the page and its web
  host, such as SwRS-TRUST-098, 099, 100). The subject rule holds in `delivery` too (restructure
  Q9: every statement; "StRS or SwRS": a project requirement follows the same forms). "The Studio
  SHALL", "the extension SHALL", "the preview SHALL", "the session SHALL", "the package SHALL" and
  "the site SHALL" as statement subjects are gone from these scopes.
- No message name, API name, attribute, class name, setting key, command id, recipe name, pixel or
  millisecond value, inline code or backticks in `title` or `description`. Examples: the API names
  `createStudio`, `setText`, `refresh`, `dispose` (SwRS-LIFE-204..207), `previewRevealLine`
  (SwRS-LIFE-181), the 256 pixel icon (SwRS-TRUST-074), `just check` (SwRS-CORE-099). Each detail
  removed goes to `### Verification notes` of the SwRS (for a StRS, to `### Rationale and
  constraints`), unless a scenario already carries it; nothing is lost. The public embed API of
  `embed` stays named in the Verification notes of the SwRS that specify it, so a host application
  developer finds it.
- StRS `user_need` (and `### Preserved stakeholder intent`, kept identical): "A <actor> needs
  <need> so that <benefit>.", the actor from the glossary's list, nothing in the first person (no
  I, me, my, we, our). A need that names two actors today (for example StRS-LIFE-001, "as a writer
  ...; as a reader ...") keeps both, in the third person, the StRS's own actor first. The three
  `delivery` StRS, already in the third person, are put in that form.

### 2. Body of every requirement

- A clause removed from a description because it is a refusal, a boundary or a failure becomes a
  scenario `### Scenario S<n> (<kind>): <title>`, unless an existing scenario already says it (then
  the clause is only removed). A new scenario takes the next unused id, in body order, with its
  entry in `scenarios:`. A clause that is the rationale of a StRS goes to its
  `### Rationale and constraints`.
- Every scenario heading has a kind (`nominal`, `boundary`, `refusal`, `failure`) that matches what
  it says; the `scenarios:` entries follow the headings; existing scenario and path ids keep their
  numbers.
- A test that already checks a new scenario gets `@tests_req <SwRS-ID>#S<n>` (one line per
  scenario, per "Scenario and path markers"), only when reading the test shows it checks that case;
  never a fragment by guess. A new scenario that no test checks is listed in the PR under
  "Uncovered scenarios" (requirement id, scenario id, title); no new test is written (3(a)).
- Section order per "Structure": a StRS: Normative behavior, Preserved stakeholder intent,
  Rationale and constraints, Use case diagram, Main paths, generated Links; a SwRS: Normative
  behavior, scenarios, Verification notes, then the optional Known issues and Related
  requirements, then the generated Links. The 25 SwRS listed in "What this specification relies on"
  have their sections reordered. A SwRS "Use case diagram" or "Rationale" section, if one is found,
  goes to its StRS's "Rationale and constraints" or to its Verification notes.
- The StRS `### Main paths` keep their states, citations and path ids, except where a split
  (section 3) changes what they cite; the `@accepts_req` markers of the acceptance exceptions
  (StRS-LIFE-025, CORE-007, CORE-008) keep their path fragments.
- A requirement of the three scopes that reads as belonging to another scope stays where it is,
  with its id, reworded there; the PR lists it under "Requirements in the wrong scope" with the
  scope it seems to belong to (3(c)). Candidates to read, not a verdict: SwRS-LIFE-172 (a document
  opens in preview mode and E switches to edit mode; `editing`?), SwRS-LIFE-094 (blocks changed by
  another tool glow; `preview`?), SwRS-LIFE-059 and LIFE-176 (status live region, feature
  introductions; `preview`?).
- A text found wrong against the code is corrected to what the code does and listed in the PR under
  "Meaning corrected"; a behaviour that is a bug stays as it behaves, under "Known issues", and is
  reported to the Chief of Staff for the backlog. No code changes. On an approved StRS, a meaning
  correction is not made (Q2 is form only): it is reported in the PR and to the Chief of Staff.

### 3. Splits of SwRS that carry two behaviours

Two distinct observable behaviours make two SwRS; the cases of one behaviour (refusals,
boundaries, failures) stay its scenarios and are never split off ("Granularity"). The coder reads
each SwRS of the 57 listed above with no SHALL or more than one, and any other whose description
joins two outcomes (for example SwRS-LIFE-004: a long render never blocks the editor, and a
superseded render stops; SwRS-LIFE-181: six SHALLs; SwRS-BLOCK-287, 289, LIFE-204, CORE-069,
CORE-086: four each), decides by that rule from the SwRS and its code, and lists every SwRS read in
the PR with "split" or "one behaviour: clauses made scenarios" and the reason.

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
   `skills/`, `scripts/` and `examples/embed-vite/` that name it; the coder searches the repository
   for the original id. History files (`CHANGELOG.md`, `docs/releases-notes/`, past entries of
   `requirements/tiers/log.md`, the restructure's id mapping) are not edited.
5. A StRS is never split by this CR: StRS-LIFE-023, whose statement has three SHALLs, is reworded
   into one, its other outcomes carried by its Main paths.
6. New ids are added only in the three scopes, so `just requirements-ids-check` holds along the
   stack.

### 4. Approved StRS

None is expected in the three scopes. If the mapping places one here, it is reworded under
sections 1 and 2 with its meaning kept, on the owner's agreement recorded in `02-answers.md` Q2
("yes, form only"), per `project.guidelines.md`, "Approved requirements": `approved_by` the owner's
email (`owner_email`, else `default_owner_email`), `approved_at` the date and time of the change
(ISO 8601 with its UTC offset); the PR body lists it under "Approved requirements changed" with old
and new title, description and user need side by side, and the agent that opens the PR requests the
owner's review before the merge. With none, the PR says "Approved requirements changed: none".

### 5. Log

One dated entry in `requirements/tiers/log.md` (`## YYYY-MM-DD`,
`### Rewrite of the requirement texts, part 4: workspace, embed, delivery; wording checks
blocking`): the three scopes reworded under the guidelines; each split (original id, the scenarios
that moved, the new id and its scenarios, the markers rewritten or added); the approved StRS changed,
if any, and the agreement they rest on (Q2); the "Meaning corrected" and "Known issues" lists; the
switch of `one-shall` and `description-length` to blocking and the three checks that stay advisory;
the warning counts of Evidence 1 and 5. Then `just requirements-update` (generated fields, Links
blocks, indexes, coverage).

### 6. Wording checks `one-shall` and `description-length` become blocking

After sections 1 to 5, in its own commit:

- `justfile`, recipe `requirements-lint`: the line that runs `scripts/check_requirement_wording.py`
  passes `--strict`. The recipe then fails on a `one-shall` or `description-length` warning;
  `implementation-detail`, `title-length` and `title-imperative` still print as warnings and do not
  fail it. `check`, `ci-static` and the CI job `static` (Linux; `ci-static windows` leaves
  `requirements-lint` to it) run the recipe as before: no CI file, job or recipe other than
  `requirements-lint` changes.
- `scripts/check_requirement_wording.py` is not changed, unless its last line under `--strict` still
  calls the two blocking rules advisory: then that line names which rules block, and its test
  follows.
- Every in-force requirement of every scope passes the two rules at the head. Parts 1 to 3 leave
  their scopes at zero warnings; a requirement that still fails at this CR's base (one added to
  `main` by another change since, or one that a part left with a listed remaining warning) is
  reworded here under sections 1 and 2, in its own scope, and listed in the PR under "Reworded
  outside the three scopes"; an approved StRS among them follows section 4 (form only). If one
  cannot pass without a change of meaning of an approved StRS, the switch is not made and the case
  goes to the Chief of Staff (see the questions).
- Texts that say the wording checks are advisory, updated to say the two block and the three warn:
  `docs/how-we-test.md` (the `requirements-lint` command and the line of "What is not enforced
  yet"; `test/site/howWeTest.test.ts` follows if it reads that line), the "Statement" section of
  `requirements/guidelines/project.guidelines.md` (any sentence saying the checks only warn until
  the rewrite CR), and any such sentence in `CONTRIBUTING.md`, `AGENTS.md` or
  `.agents/guidelines/`. The coder searches for "advisory" and "wording" to find them.
- `test/build/test_check_requirement_wording.py` (section 7 of the evidence):
  - a new case reads the `justfile` at the head and checks that the `requirements-lint` recipe runs
    the wording script with `--strict` (it fails on the base, constitution section 3);
  - the case that runs the script on the shipped bundle also runs it with `--strict` at the head and
    expects exit 0;
  - the shipped-bundle assertions that expect `title-imperative` warnings on the new ids of
    StRS-LIFE-025 and SwRS-REVIEW-252..255 (if part 3 left any of them) change: the shipped bundle
    now expects no warning of any rule in `workspace`, `embed` and `delivery`, and the
    `title-imperative` case moves to a prepared text, a case the shipped bundle can no longer hold
    (the prepared texts of the restructure stay, for two SHALLs, 61 words, backticks, `12px`,
    `300 ms`, 71 characters). The PR says why each assertion changed: the texts it read were
    reworded by the rewrite, the rule it checks is unchanged.
- The SwRS of the wording check: the constitution asks every feature to update its SwRS or create
  one with `okfreq new`. If the base has an SwRS for the wording check (the restructure may have
  created one in `delivery`), its statement and scenarios are updated: the two rules block, the
  three warn (a refusal scenario for each blocking rule, a nominal scenario for the warnings), with
  `@tests_req` on the cases above and `@implements_req` where the recipe or script carries the
  rule. If there is none, see the questions.

## Out of scope

- The other ten scopes (parts 1 to 3), except a citation that a split of this CR changes (section 3,
  step 4) and a requirement that fails `one-shall` or `description-length` at this CR's base
  (section 6).
- Making `implementation-detail`, `title-length` or `title-imperative` blocking (19a: advisory for
  good).
- Moving a requirement to another scope, changing a scope, a token or the mapping (3(c)); the
  requirements part 2 found in the wrong scope (SwRS-CORE-090, TRUST-096, TRUST-097) stay as part 2
  left them.
- Any change of behaviour, code (other than marker lines, comments and test titles that cite a
  split id), test assertion (other than those of section 6), setting or UI; any new test for an
  uncovered scenario (3(a)); a wording test shared by the four parts (3(b)).
- Changes to the wording script's rules, the glossary, or `requirements.guidelines.md`; a gap found
  in them is reported.
- Near-duplicates, export consolidation and odd parents (restructure audit D4..D6).

## Evidence

All at the head under test, on the shipped files; each command and its output is quoted in the PR.

1. **Wording check clean in the three scopes.** The lines of
   `uv run --no-sync --group requirements python scripts/check_requirement_wording.py requirements`
   (default run) whose path is under
   `requirements/tiers/{strs,swrs}/{workspace,embed,delivery}/`: none, for every rule. The PR also
   quotes the warning count per rule for the whole bundle at the base and at the head.
2. **Rules the script cannot see**, each a search of the six folders, quoted with its result:
   - no `description` without "Markdown OKF Studio SHALL", "the page SHALL" or "the host SHALL",
     and none with "the Studio SHALL", "the extension SHALL", "the preview SHALL", "the session
     SHALL", "the package SHALL" or "the site SHALL";
   - every StRS `user_need` starts with "A " followed by an actor of the glossary and holds "needs"
     and "so that"; no first-person word (I, me, my, we, our) in a `user_need` or a "Preserved
     stakeholder intent" section;
   - no API or message name of the embed API and the page protocol (`createStudio`, `setText`,
     `refresh`, `dispose`, `preview[A-Z]\w+` message names) in a `title` or `description`;
   - no SwRS scenario heading without a kind (`### Scenario S<n>:`), no `### Use case diagram` and
     no `### Rationale` heading in a SwRS;
   - section order: in every SwRS, `### Verification notes` comes before `### Known issues` and
     `### Related requirements`; in every StRS, the order of section 2;
   - every StRS and SwRS has `title` equal to its `## ` heading and `description` equal to its
     Normative behavior text.
3. **No marker lost, by trace.** `uv run --no-sync --group requirements okfreq trace requirements
   --json` at the base and at the head. For every requirement not split, in every scope, the sets
   of implementing, testing and accepting files and the count of marker lines per verb and fragment
   are equal, except the markers added for the wording check's SwRS (section 6), each listed. For
   each split, a table: base scenarios and marker counts of the original against the head counts of
   the original plus its new parts, each fragment followed to its new id; the only differences are
   the added `@implements_req` lines of the new parts and the `@tests_req` lines added on existing
   tests for new scenarios (section 2), each listed. The `@accepts_req` lines of StRS-LIFE-025,
   CORE-007 and CORE-008 (new ids) are unchanged in count and fragment. `just check-markers` passes
   with no growth of `scripts/marker-baseline.json`; `okfreq validate --check-links --project-root
   .` passes.
4. **No behaviour change of the product.** `git diff --name-only <base>...HEAD` lists only:
   requirement files of the three scopes, and of other scopes where section 6 rewords one (each
   listed); generated fields and Links blocks of other requirement files (from
   `just requirements-update`); Main paths, `depends_on`, `relates_to` or Related requirements of
   other requirements that cite a split id (each listed); `requirements/tiers/log.md` and the
   generated indexes; the files of section 6 (`justfile`, `docs/how-we-test.md`,
   `project.guidelines.md`, `test/build/test_check_requirement_wording.py`, and the others it names,
   each listed); and source, test, doc, skill, example or script files whose `git diff -U0` changes
   only marker lines, comments or test titles that cite a split id. No file under `src/` changes
   other than marker or comment lines.
5. **The two checks block, in every scope.** At the head: `just requirements-lint` passes, and its
   output shows the wording script run with `--strict`; `uv run --no-sync --group requirements python
   scripts/check_requirement_wording.py --strict requirements` exits 0 on the shipped bundle, with
   zero `one-shall` and zero `description-length` lines in any scope (quoted, with the remaining
   advisory warning count per rule). The new case of `test/build/test_check_requirement_wording.py`
   that reads the `justfile` fails at the base and passes at the head (both runs quoted); the
   prepared texts with two SHALLs and 61 words make `--strict` exit 1, the others exit 0.
6. **Decisions listed.** The PR lists: per scope, each requirement with its old and new title and
   statement (a generated table is fine); every SwRS read under section 3 with "split" or "one
   behaviour" and the reason, and for each split its scenarios, where each went and the
   `relates_to` pair in the Links blocks at the head; the new scenarios with no test, as
   "Uncovered scenarios"; the "Meaning corrected", "Known issues", "Requirements in the wrong
   scope" and "Reworded outside the three scopes" lists (each may be empty, and says so); each
   assertion of section 6 that changed, with why.
7. **Approved StRS.** The PR section "Approved requirements changed" (section 4): none, or each one
   with `approved_by` and `approved_at` set at the head (`okfreq validate` passes) and the owner's
   review requested before the merge.
8. **Gate.** `just requirements-ids-check` (against the refs in flight at push time), `just check`
   and `just preflight` (on Windows the static and security stages) pass.

## Questions for the Chief of Staff

1. **The SwRS of the wording check.** The switch to blocking is a behaviour change of the project's
   requirements lint, and the constitution asks every feature to update its SwRS or create one. The
   restructure specification does not say it creates an SwRS for `check_requirement_wording.py`.
   If the base has none, should this CR create one in `delivery` with `okfreq new swrs` (and under
   which StRS: StRS-CORE-008 "A reviewer reads the published site and its requirements", StRS-CORE-007
   "A maintainer ships a version only after green checks...", or another), or is the lint left
   without an SwRS, like `check_main_paths.py` and the rest of `requirements-lint` today?
2. **A requirement that cannot pass without a change of meaning.** If, at this CR's base, an
   approved StRS (in any scope, for example one that part 1, 2 or 3 left with a listed remaining
   warning) still fails `one-shall` or `description-length` and cannot pass with its meaning kept,
   Q2 ("form only") forbids the rewording that would fix it. Should this CR then stop before the
   switch and ask the owner for that StRS's meaning change, or make the switch with that one
   requirement excepted (and how: a listed exception in the script, or not at all)?

