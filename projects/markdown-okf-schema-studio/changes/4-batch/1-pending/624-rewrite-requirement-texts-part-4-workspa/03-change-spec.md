# Rewrite requirement texts, part 4: workspace, embed, delivery, checks

Short name: `req-rewrite-4`. Last CR of the rewrite of the requirement texts, which runs as a chain,
each CR on the branch of the one before:

1. the restructure CR `restructure-requirements-pure-gfm-scope` (`req-restructure`, CR-620), which
   delivers the scopes, the new ids, the guidelines and the wording check this CR applies;
2. part 1 `rewrite-requirement-texts-under-the-new` (gfm, markdown-extensions, myst, diagrams);
3. part 2 `rewrite-requirement-texts-part-2-frontma` (frontmatter, preview, tables, trust);
4. part 3 `rewrite-requirement-texts-part-3-editing` (editing);
5. part 3b `rewrite-requirement-texts-part-3b-review` (review, cut from part 3 after this CR was
   filed);
6. this CR: `workspace`, `embed`, `delivery`, and the switch of two wording checks to blocking.

Destination: the running batch. `02-answers.md` Q1 names it `batch-01`; see question 2. The base is
the branch head of the part before this one, or `main` once that part has merged. The switch to
blocking needs every other part in the base (question 1).

This specification replaces the relayed one in `intake/request.md`. It differs from it where the
answers given since then decide otherwise (`02-answers.md` 5 to 9).

## Goal

Two things, in this order:

1. Every in-force requirement of the scopes `workspace`, `embed` and `delivery` reads the way the
   requirements guidelines say: a short third-person title, one statement with one SHALL and
   "Markdown OKF Studio" as its subject, a user need in the third person, the cases of the behaviour
   as scenarios with their kind, and the implementation details (message names, API names,
   attributes, pixels, milliseconds, code) in the verification notes. A SwRS that holds two
   behaviours becomes two SwRS. Nothing the extension does changes: only the texts, and the markers
   that follow a split.
2. A maintainer who writes a requirement with no SHALL, with several, or with a description of more
   than 60 words is stopped by `just requirements-lint`, in every scope. Today the rules `one-shall`
   and `description-length` only warn. The other three rules (`implementation-detail`,
   `title-length`, `title-imperative`) stay warnings. This check gets its own SwRS.

## What this specification relies on

Read on `main` at `cb488e09` (2026-12-15), before the restructure CR merges. Ids below are the old
ones, shortened (`<tier>-<token>-<n>`); the coder reads every new id from
`requirements/id-mapping-2026-12.csv` (and its `.md`) at the base. The scope at the base decides
which requirement is in this CR. Where the merged files say more or otherwise than this
specification, they win and the PR says so.

**Delivered by the restructure CR** (its specification; its branch is not committed yet):

- the 13 scopes, their ids and the id mapping;
- the sections "Scopes", "Identifiers", "StRS or SwRS", "Structure", "Actors", "Statement", "User
  need", "Title" and "Examples to follow" of `requirements/guidelines/project.guidelines.md`;
- the glossary entries "Markdown OKF Studio", "the page", "the host" and the actors in
  `.agents/glossary/common.md`: writer, reader, reviewer, agent, host application developer, and
  maintainer (only in `delivery`);
- `scripts/check_requirement_wording.py`, run by `just requirements-lint`. It prints
  `<path>: <id>: <rule>: <detail>` for the five rules, ends with
  `requirement wording: <n> requirements checked, <w> warnings (advisory)` and exits 0; with
  `--strict` it exits 1 on a `one-shall` or `description-length` line only;
- its test `test/build/test_check_requirement_wording.py`, in the `release-tests` recipe;
- a line in `docs/how-we-test.md`, "What is not enforced yet", saying the wording warnings do not
  block yet.

**Where the three scopes come from:**

- `workspace` (token `WORK`): the old `lifecycle-sync`, minus the moves to `embed` and `delivery`.
  In force: 10 StRS (LIFE-001, 003, 005, 007, 010, 014, 021, 022, 023, 024) and 55 SwRS.
- `embed` (`EMBED`): StRS-LIFE-025; SwRS-CORE-102..104, TRUST-098..101, TOOLBAR-139, BLOCK-287..289,
  REVIEW-256, LIFE-204..215. In force: 1 StRS, 24 SwRS.
- `delivery` (`DELIV`): StRS-CORE-006 (writing skill), 007 (release), 008 (site); SwRS-CORE-069,
  073..076, 078, 080..087, 091..101, TRUST-074, 075, 092..095, LIFE-216, 217. In force: 3 StRS,
  33 SwRS.

**What the rules see in them today** (a read-only count at `cb488e09`; the script at the base is
the reference):

| Rule | workspace | embed | delivery |
| --- | --- | --- | --- |
| Description with no SHALL or more than one | 21 (StRS-LIFE-023; SwRS-LIFE-003, 039, 172, 176, 178, 180, 181, 186, 188, 189, 191, 192, 193, 194, 196, 198, 200, 202, 203, 218) | 19 (SwRS-BLOCK-287, 289; CORE-102, 103, 104; LIFE-204..210, 212, 214; REVIEW-256; TOOLBAR-139; TRUST-098, 099, 100) | 17 (SwRS-CORE-069, 074, 075, 076, 078, 080, 081, 082, 086, 087, 091, 092, 094, 095, 101; TRUST-093, 094) |
| Description over 60 words | 22 | 0 | 13 |
| Title over 70 characters | 21 | 14 | 7 |
| Backticks, pixels or milliseconds in title or description | 3 (SwRS-LIFE-039, 094, 125) | 0 | 3 (SwRS-CORE-076, 096, 099) |
| StRS user need in the first person | 10 of 10 | 1 of 1 | 0 of 3 (none has the form "A ... needs ... so that ...") |
| Another subject ("the Studio", "the extension", "the preview", "the session", "the package", "the site") | 52 | 12 | 6 |

**What the script does not see:**

- API names in embed titles (`createStudio`, `setText`, `refresh`, `dispose` in SwRS-LIFE-204..207);
  a message name in a description (`previewRevealLine`, SwRS-LIFE-181); "256 pixel PNG" in the title
  of SwRS-TRUST-074;
- a Known issues or Related requirements section before the Verification notes: 21 workspace SwRS
  (LIFE-003, 018, 026, 032, 039, 044, 049, 059, 062, 069, 071, 094, 100, 108, 119, 125, 127, 169,
  170, 173, 218) and 4 delivery SwRS (CORE-069, 073, 098, TRUST-075);
- no scenario heading without a kind, and no "Use case diagram" or "Rationale" section in a SwRS, was
  found in the three scopes.

**In the whole bundle** at `cb488e09`: 665 in-force requirements, 16 of them approved, all StRS. None
of the 16 is in the three scopes. One approved StRS fails `one-shall` (StRS-BLOCK-011) and nine
exceed 60 words (BLOCK-003, BLOCK-011, DIAG-001, PALETTE-015, REVIEW-001, 003, 012, 015,
TABLE-001); all belong to the earlier parts.

**Acceptance exceptions:** StRS-LIFE-025, CORE-007 and CORE-008 carry `@accepts_req` markers outside
the VS Code acceptance files ("Benches" in `project.guidelines.md`, `ACCEPTANCE_OUTSIDE_VSCODE` in
`scripts/check-marker-companions.mjs`). `docs/security-evidence.md` cites the packaging and embed
trust ids (TRUST-074, 075, 092..095, 098..101), some with a scenario.

**Rules that hold, unchanged by this CR:** constitution section 1 (requirements say what the
extension does today; a known bug is specified as it behaves; markers move with the code in the same
commit; ids by `okfreq new` only) and section 3 (a behaviour change comes with a test that fails on
the previous code; an assertion whose intent changes says why); "Granularity" in
`requirements.guidelines.md`; "Scenarios of a SwRS", "Scenario and path markers", "Marker placement"
(at most 3 ids per marker block), "Approved requirements" and "During a change" in
`project.guidelines.md`.

## Decisions carried

| Source | Decision | Where |
| --- | --- | --- |
| `02-answers.md` 1 (Q1) | Running batch; cut into several CRs, this one the last | Header; question 2 |
| 2 (Q2) | Owner: yes, form only. The rewrite may reword approved StRS, same meaning, new form; the PR lists each one changed for the owner's review before the merge. The agreement "Approved requirements" asks for is recorded there | 4; Evidence 7 |
| 3(a) | A refusal, boundary or failure that becomes a scenario and has no test: the PR lists it as uncovered, no new test | 2; Evidence 6 |
| 3(b) | No wording test shared by the parts: this part proves its scopes by the script output filtered to them (zero warnings), searches for the rules the script cannot see, `okfreq trace` before and after, and a diff check | Evidence 1 to 4 |
| 3(c) | A requirement in the wrong scope stays in place and is listed in the PR; moving it is a later decision | 2; Out of scope; Evidence 6 |
| 4 | The wording test must not pin shipped-bundle warnings the rewrite removes; a part that finds such an expectation moves that case to a prepared text inside the test. The titles are reworded as planned, never kept imperative to please the test | 1; 6.5 |
| 5(a), 6 (part 4 Q2) | This CR creates one SwRS for the wording check in `delivery` with `okfreq new`, with markers on the script and its test. It derives from the StRS of the site and traceability if that reads right, else from the closest `delivery` StRS | 6.4 |
| 5(b), 6 (part 4 Q2) | An approved StRS that still fails a blocking rule after a form-only rewording gets no change of meaning: the script reads a short committed exception list, one line per requirement id with its reason, each entry named in the PR for the owner's review. The list starts empty and is expected to stay empty | 6.2; 6.3; Evidence 5, 7 |
| 7 (part 4 Q3) | `depends.json` on part 3 only | Header; question 1 |
| 8 (part 4 Q4) | An exception entry removes the requirement from both the blocking and the advisory output of the rule concerned: it no longer appears at all | 6.2; Evidence 5 |
| 9 (part 4 Q5) | Requirements in the wrong scope: no cap; the PR lists them all, the Chief of Staff decides on a follow-up CR | 2; Evidence 6 |
| Intent | Third-person titles; one EARS sentence, one SHALL, at most 60 words, subject "Markdown OKF Studio"; third-person user needs; implementation details to the verification notes | 1 |
| Intent | Refusals, boundaries and failures as scenarios, each with a kind; no use case diagram and no "Rationale" in a SwRS | 2 |
| Intent | SwRS with several behaviours split, ids by `okfreq new`, markers moved, proved by `okfreq trace` | 3; Evidence 3 |
| Intent | `one-shall` and `description-length` become blocking, the others stay advisory; every in-force requirement of every scope passes the two, but for an entry of the exception list (5(b)) | 6; Evidence 5 |

## What changes

The coder works scope by scope (`workspace`, `embed`, `delivery`), one commit per scope, one commit
per split where that reads better, then one commit for section 6. Every in-force StRS and SwRS
(`draft`, `proposed`, `approved`) under `requirements/tiers/strs/<scope>/` and
`requirements/tiers/swrs/<scope>/` is read against the code and tests it cites before it is reworded.

### 1. Frontmatter and statement of every requirement

- **`title`**, and the `## <title>` heading, kept identical: third person, present tense, subject
  first, no final period, at most 70 characters, no imperative, no bare noun phrase. A StRS title
  names its actor: in `workspace` a writer or a reader; in `embed` the host application developer
  (the imperative "Embed the Studio in a web application" of StRS-LIFE-025 goes); in `delivery` an
  agent (StRS-CORE-006), a maintainer (CORE-007) or a reviewer (CORE-008).
- **`description`**, and the text of `### Normative behavior`, kept identical: one EARS sentence
  (When, While, Where, or If ... then) with one SHALL, at most 60 words. The subject is "Markdown OKF
  Studio"; "the page" or "the host" only in a SwRS whose actor is the page or the host, for example
  SwRS-TRUST-098, 099 and 100. The subject rule holds in `delivery` too.
- **Implementation details**: no message name, API name, attribute, class name, setting key, command
  id, recipe name, pixel or millisecond value, inline code or backticks in a title or description.
  Each detail removed goes to the `### Verification notes` of the SwRS (for a StRS, to
  `### Rationale and constraints`) unless a scenario already carries it; nothing is lost. The public
  embed API stays named in the verification notes of the SwRS that specify it, so a host application
  developer finds it.
- **StRS `user_need`**, and `### Preserved stakeholder intent`, kept identical: "A <actor> needs
  <need> so that <benefit>.", nothing in the first person. A need that names two actors today (for
  example StRS-LIFE-001, writer and reader) keeps both, the StRS's own actor first.

### 2. Body of every requirement

- A clause removed from a description because it is a refusal, a boundary or a failure becomes a
  scenario `### Scenario S<n> (<kind>): <title>`, unless a scenario already says it. A new scenario
  takes the next unused id, with its entry in `scenarios:`. A clause that is the rationale of a StRS
  goes to its `### Rationale and constraints`.
- Every scenario has a kind (nominal, boundary, refusal, failure) that matches what it says. Existing
  scenario and path ids keep their numbers.
- An existing test that checks a new scenario gets `@tests_req <SwRS-ID>#S<n>`, only when reading the
  test shows it checks that case. A new scenario that no test checks is listed in the PR under
  "Uncovered scenarios" (requirement id, scenario id, title); no test is written for it.
- Section order, per "Structure". StRS: Normative behavior, Preserved stakeholder intent, Rationale
  and constraints, Use case diagram, Main paths, Links. SwRS: Normative behavior, scenarios,
  Verification notes, Known issues, Related requirements, Links. The 25 SwRS listed above are
  reordered. If a "Use case diagram" or "Rationale" section is found in a SwRS, it goes to its StRS's
  "Rationale and constraints", or to the verification notes when it is about how the behaviour is
  checked.
- The `### Main paths` keep their states, citations and path ids, except where a split changes what
  they cite. The `@accepts_req` markers of the three acceptance exceptions keep their fragments.
- A requirement that reads as belonging to another scope stays where it is, with its id, reworded
  there. The PR lists every one, without a cap, under "Requirements in the wrong scope", with the
  scope it seems to belong to. Candidates to read, not a verdict: SwRS-LIFE-172 (`editing`?),
  SwRS-LIFE-094, 059 and 176 (`preview`?).
- A text found wrong against the code is corrected to what the code does and listed in the PR under
  "Meaning corrected". A behaviour that is a bug is specified as it behaves, under "Known issues",
  and reported to the Chief of Staff for the backlog. On an approved StRS a meaning correction is not
  made, only reported.

### 3. Splits of SwRS that carry two behaviours

Two distinct observable behaviours make two SwRS; the cases of one behaviour stay its scenarios. The
coder reads each of the 56 SwRS of the table's first row, and any other whose description joins two
outcomes (for example SwRS-LIFE-004: a long render never blocks the editor, and a superseded render
stops), decides from the SwRS and its code, and lists each in the PR with "split" or "one behaviour:
clauses made scenarios" and the reason. For each split:

1. The original keeps its id, `uuid`, parents, main behaviour and the ids of the scenarios it keeps
   (gaps allowed, ids never reused).
2. Each other behaviour is a new SwRS created with `uv run --no-sync --group requirements okfreq new
   swrs TITLE --description ... --project markdown-okf-schema-studio --scope <scope> --derives-from
   <the same StRS> --lifecycle proposed`, in the same scope, never a hand id. Its scenarios are
   numbered from `S1`; it keeps the `depends_on` that serve it; the parts `relates_to` each other, in
   both directions.
3. Markers follow in the same commit. Each `@tests_req` (and `@accepts_req`, if any) on a moved
   scenario is rewritten to the new id and fragment; a marker without a fragment goes to the part or
   parts the test checks. The new SwRS gets its own `@implements_req` at the code that produces its
   behaviour, and the original keeps its marker only on code that still produces its own.
   `scripts/marker-baseline.json` does not grow.
4. Every other citation that means the moved behaviour follows: Main paths in any scope,
   `depends_on`, `relates_to`, Related requirements, comments, test titles, and the lines of
   `docs/`, `CONTRIBUTING.md`, `.agents/`, `skills/`, `scripts/` and `examples/embed-vite/` that name
   the id. History is not edited: `CHANGELOG.md`, `docs/releases-notes/`, past log entries, the id
   mapping.
5. A StRS is never split here. StRS-LIFE-023, which fails `one-shall`, is reworded into one
   statement; its other outcomes are carried by its Main paths.

### 4. Approved StRS

None is expected in the three scopes. If the mapping places one there, or section 6.3 rewords one, it
is reworded with its meaning kept, on the owner's agreement in `02-answers.md` Q2, as
`project.guidelines.md`, "Approved requirements", asks: `approved_by` (the address the bundle already
uses for the owner) and `approved_at` (ISO 8601 with its UTC offset) are set at the change. The PR
lists it under "Approved requirements changed", with old and new title, description and user need side
by side, and requests the owner's review before the merge. With none, the PR says "Approved
requirements changed: none". Question 4 is about the two stamps.

### 5. Log

One dated entry in `requirements/tiers/log.md`: the three scopes reworded; each split (original id,
scenarios moved, new id, markers rewritten or added); the approved StRS changed, if any, and the
agreement they rest on; the meaning corrections and known issues; the new SwRS of the wording check;
the switch of the two rules to blocking, the three that stay advisory, and the entries of the
exception list (none expected). Then `just requirements-update`.

### 6. `one-shall` and `description-length` become blocking

After sections 1 to 5, in its own commit.

#### 6.1 The recipe

In the `justfile`, the `requirements-lint` line that runs `scripts/check_requirement_wording.py`
passes `--strict`, and the comment above the recipe no longer calls all wording warnings advisory.
`just check`, `just ci-static` and the CI job `static` run the recipe as before. No CI file, job or
other recipe changes.

#### 6.2 The script and its exception list

- New committed file `scripts/requirement-wording-exceptions.txt`, beside the other lists the scripts
  read (`scripts/visual-scope-paths.txt`). It ships with a comment header and no entry. One line per
  requirement id, `#` starts a comment:

  ```text
  <requirement id>: <rule>[, <rule>]: <reason>
  ```

  Only `one-shall` and `description-length` can be named. The header says what an entry is for: an
  approved StRS whose form-only rewording still fails the rule.
- `scripts/check_requirement_wording.py` reads that file by default; an option
  `--exceptions <file>` names another one, for the tests. For a listed requirement, the lines of the
  rules its entry names are neither printed nor counted, with and without `--strict`. Its other rules
  still show.
- Under `--strict`, the last line no longer says "advisory" for everything; it reads
  `requirement wording: <n> requirements checked, <b> blocking, <a> advisory`. The default run keeps
  its last line and its exit code 0. The script's usage text describes the list.
- The five rules themselves do not change.
- What the script does with a faulty or outdated entry is question 3.

#### 6.3 The whole bundle passes

Every in-force requirement of every scope passes the two rules at the head. The earlier parts leave
their scopes clean; one that still fails at this CR's base (added to `main` since, or left by a part
with a listed warning) is reworded here under sections 1 and 2, in its own scope, and listed in the
PR under "Reworded outside the three scopes". An approved StRS among them follows section 4. Only if
it still fails with its meaning kept (shortened, its details moved to scenarios or constraints) does
it get an entry in the exception list; the PR then names the entry and its reason for the owner's
review. A requirement that is not approved is reworded, never excepted.

#### 6.4 The SwRS of the wording check

One new SwRS in `delivery`, created with `okfreq new swrs ... --scope delivery --lifecycle proposed`.
If the base already has one for this check, it is updated instead.

- **Parent: StRS-CORE-007** ("A maintainer ships a version only after green checks and reviewed
  release notes", under its new id). StRS-CORE-008 does not read right: its actor is a reviewer who
  reads the published site, and its SwRS are behaviours of that site. CORE-007 has the maintainer as
  its actor and already parents the SwRS of the other repository checks (SwRS-CORE-097, the marker
  check; SwRS-CORE-099, `just check`).
- **Text**, to be adjusted by the coder within the rules. Title: "The requirements check refuses a
  statement over its limits". Description: "When a maintainer checks the requirements, Markdown OKF
  Studio SHALL refuse each requirement whose statement does not hold exactly one obligation or is
  longer than sixty words." The word SHALL appears once: naming the keyword a second time would break
  the rule itself. The verification notes name the keyword, the script, the recipe, the rule names
  and the list.
- **Scenarios**:

  | Kind | Scenario |
  | --- | --- |
  | nominal | Every requirement holds one SHALL in at most 60 words: the check passes |
  | refusal | A description with no SHALL, or with two: the check fails and names the file, the id and the rule |
  | boundary | A description of 60 words passes, one of 61 fails |
  | boundary | A title or wording that breaks one of the other three rules: a warning is shown and the check passes |
  | boundary | A requirement on the exception list: the excepted rule shows nothing, with or without blocking; its other rules still apply |

- **Markers**: `@implements_req` in `scripts/check_requirement_wording.py`; one
  `@tests_req <ID>#S<n>` per scenario in `test/build/test_check_requirement_wording.py`.

#### 6.5 The test

In `test/build/test_check_requirement_wording.py`:

- a new case reads the `justfile` at the head and checks that `requirements-lint` runs the script with
  `--strict`;
- a new case runs the script with `--strict` on the shipped `requirements/` with the shipped exception
  list, and expects exit 0;
- new cases use a prepared bundle and a prepared list for what the shipped files cannot hold, since
  the shipped list is empty and the shipped bundle is clean: the excepted rule vanishes from both
  runs; the same requirement still shows its other rules; an unlisted requirement with the same fault
  still exits 1; the new last line under `--strict`. The two cases above are their pair on the
  shipped files;
- if the base still expects `title-imperative` warnings of the shipped bundle on the new ids of
  StRS-LIFE-025 or SwRS-REVIEW-252..255, those cases move to a prepared text. The PR says why: the
  texts were reworded, the rule is unchanged. No other existing assertion changes.

#### 6.6 The documents

Texts that call the wording checks advisory now say that two rules block and three warn, and name the
exception list: in `docs/how-we-test.md`, the `requirements-lint` commands and the line under "What
is not enforced yet" (which keeps only the three advisory rules); in `project.guidelines.md`, the end
of "Statement", and any sentence there that says the existing texts are still to be reworded by the
rewrite; any such sentence in `CONTRIBUTING.md`, `AGENTS.md` or `.agents/guidelines/`. The coder
searches for "advisory", "wording" and "rewrite change request". No `CHANGELOG.md` line: nothing
changes for a user of the extension.

## Out of scope

- The other ten scopes, except a citation that a split changes (section 3) and a requirement that
  still fails a blocking rule at the base (section 6.3).
- Making `implementation-detail`, `title-length` or `title-imperative` blocking, or changing any of
  the five rules.
- An exception for a requirement that is not an approved StRS, or for an advisory rule.
- Moving a requirement to another scope, or changing a scope, a token or the id mapping.
- Any change of behaviour or code of the extension; any change of a test assertion other than those
  of section 6.5; a test for an uncovered scenario; a wording test shared by the parts.
- An SwRS for the other steps of `requirements-lint`.
- Changes to the glossary or to `requirements.guidelines.md`; a gap found in them is reported.

## Evidence

All at the head under test, on the shipped files unless said otherwise; each command and its output
is quoted in the PR.

1. **Wording clean in the three scopes.** `uv run --no-sync --group requirements python
   scripts/check_requirement_wording.py requirements` prints no line, for any rule, whose path is
   under `tiers/strs/` or `tiers/swrs/` of `workspace`, `embed` or `delivery`. The PR also gives the
   count per rule for the whole bundle at the base and at the head.
2. **Rules the script cannot see**, each a search of the six folders:
   - every `description` has "Markdown OKF Studio SHALL", "the page SHALL" or "the host SHALL";
   - every StRS `user_need` starts with "A" or "An" and an actor of the glossary, and holds "needs"
     and "so that"; no I, me, my, we or our in a `user_need` or a "Preserved stakeholder intent";
   - no name of the embed API or of a page message in a `title` or `description`;
   - no scenario heading without a kind; no "Use case diagram" or "Rationale" heading in a SwRS;
   - the section order of section 2, in every StRS and SwRS;
   - `title` equals the `## ` heading, and `description` equals the Normative behavior text.
3. **No marker lost.** `uv run --no-sync --group requirements okfreq trace requirements --json` at the
   base and at the head. For every requirement not split, in every scope, the implementing, testing
   and accepting files and the marker counts per verb and fragment are equal, except `@tests_req`
   lines added for new scenarios, each listed. For each split, a table follows each scenario and
   marker of the original to its part. The new SwRS of section 6.4 is the only other addition. The
   `@accepts_req` lines of StRS-LIFE-025, CORE-007 and CORE-008 are unchanged. `just check-markers`
   passes without growth of `scripts/marker-baseline.json`.
4. **No behaviour change of the extension.** `git diff --name-only <base>...HEAD` lists only:
   requirement files of the three scopes; in other scopes, files reworded by 6.3, citations of a split
   id and generated fields (each kind listed); the log and the indexes; the files of section 6; and
   files whose `git diff -U0` changes only marker lines, comments or test titles. Under `src/`, only
   marker and comment lines change.
5. **The two rules block, in every scope.**
   - `just requirements-lint` passes and its output shows the script run with `--strict`, with
     0 blocking over the whole bundle;
   - the shipped exception list has no entry, or each entry is quoted;
   - the new cases of section 6.5 pass at the head; the `justfile` case, the exception cases and the
     last-line case fail on the base's recipe and script (both runs quoted);
   - a temporary second SHALL in one shipped requirement makes `just requirements-lint` fail with that
     requirement's id; the edit is undone and not committed.
6. **Lists in the PR.** Old and new title and statement of each requirement, per scope (a generated
   table is fine); every SwRS read under section 3, with its verdict and reason; "Uncovered
   scenarios"; "Meaning corrected"; "Known issues"; "Requirements in the wrong scope", complete;
   "Reworded outside the three scopes"; the test assertions changed, with why. An empty list says so.
7. **For the owner's review before the merge.** The PR sections "Approved requirements changed" and
   "Wording exceptions": none, or each one listed as sections 4 and 6.3 say.
8. **Gate.** `okfreq validate`, `just requirements-ids-check`, `just check` and `just preflight` (on
   Windows, its static and security stages) pass.

## Questions for the Chief of Staff

1. **Order of the chain.** Part 3b (`review`) was cut from part 3 after Q3 was answered, and
   `depends.json` here names part 3 only. Part 3 has no `depends.json`, so the chain does not reach
   the restructure CR either, as Q3 assumed. Without part 3b in the base, section 6.3 would make this
   CR reword `review`. Should this CR depend on `rewrite-requirement-texts-part-3b-review`, with
   part 3b after part 3 and part 3 after part 2? Recommended: yes. This writer changed no
   `depends.json`.
2. **Batch.** Q1 says `batch-01`; on this planning surface the running batch is `batch-15`, where the
   restructure CR and part 1 are, and part 3 was confirmed for it. Is this CR for `batch-15` too?
   Recommended: yes.
3. **Faulty or outdated exception entry.** The answers do not say what the script does with a line it
   cannot read, an id that is unknown or not approved, or an entry whose requirement now passes the
   rule. Recommended: with `--strict`, fail and name the line in each case, so that the list cannot
   hide a requirement or go stale; one prepared test case for each.
4. **Stamps of an approved StRS.** Section 4 sets `approved_by` and `approved_at` at the change. The
   restructure CR's Q24 says the rewrite keeps the existing stamps unless the meaning changes. Part 3
   asks the same question; which one applies to all the parts? It matters here only if section 6.3
   rewords an approved StRS. Recommended: one answer for all the parts.
