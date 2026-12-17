# Rules of a test pruning campaign, in CONTRIBUTING.md

Short name: `pruning-rules`

## Goal

A pruning campaign removes the useless tests of `src/core` with no loss of safety. Studio's rules for
it exist today only in the archived note of CR-450, where no agent looks. After this change, anyone
who starts a campaign, chantier's Pruning Driver included, finds them from `AGENTS.md`: which test
may be removed, which test always stays, how far the figures may fall, and which commands to run.

This change writes the rules. It runs no campaign and touches no test.

## Where it runs

- In the batch, after the requirements rework; the owner decides the exact place. The rework also
  edits `CONTRIBUTING.md` and the requirement guidelines, so the coder re-reads both at the starting
  head.
- The condition of the request is met: chantier v0.18.0, which ships the Pruning Driver, was
  published on 2026-12-12.
- The CR "First pruning campaign on `src/core`" waits for this one to be merged.

## Current state (`main` at cb488e09)

- `CONTRIBUTING.md`, "Mutation testing of src/core" (line 606), describes `just mutation-core
  [SAMPLE]` and its report. It has no rule for removing a test.
- `AGENTS.md` names the command under "Main targets" (line 90). Its "Guidelines" list says which page
  to read for which task, and gives that page its rank in "Instruction precedence".
- `scripts/mutation/report-pure.mjs` already sorts the tests: killing nothing (`classifyTests`),
  redundant (`redundantTests`), not judged. With a sample, `isJudgeable` judges a test only when its
  file is named after a sampled source file of the same sub-folder.
- The report calls every run that does not mutate all of `src/core` a "sample", the run of one whole
  sub-folder included.
- No command measures the code coverage of `src/core`.
- `test/build/test_guideline_isolation.py` fails when `CONTRIBUTING.md` names a process role. The
  word "Driver" is one of them.

## What changes

### 1. `CONTRIBUTING.md`: a new section

`### Rules of a pruning campaign` goes right after "Mutation testing of src/core" and before "Preview
performance probe". The text below is the reference: the coder may adjust the wording, not the
meaning. It says "maintainer" for the owner, as the constitution does, and names no process role.

```markdown
### Rules of a pruning campaign

A pruning campaign removes the useless tests of `src/core` with no loss of safety. Whoever runs it
follows these rules. The maintainer may change any of them; a gap found in them is reported, with a
proposed improvement, before the campaign starts.

**Which test is a candidate.** The report of `just mutation-core` decides:

| The report says | Candidate for removal |
| --- | --- |
| The test kills nothing ("Tests that kill nothing") | yes |
| The test is redundant ("Redundant tests"): other tests kill every mutant it kills | never: a focused test stays even when a broad test kills the same mutants |
| The test is not judged ("Tests not judged"), for example because it only reaches code that runs when its file loads | never |

A test is removed only if it kills no mutant. No redundant test is ever removed.

A sample never decides a removal: run the whole sub-folder, for example
`just mutation-core "src/core/find/**/*.ts"`. The report still calls that run a sample, because it
leaves out the other sub-folders; for this rule it is a whole run.

**Which test stays, even when it is a candidate.**

(Owner's answer Q3 of 2026-12-15 overrides this spec: the prudent rule of 2026-11-22. The "redundant" row above and the merge rule below follow it; the coder writes them so.)


- A regression test (a bug, a change request, a stability fix) and a boundary test (a cap, a limit, an
  exact value, an edge).
- A test that carries `@tests_req`, unless a test that stays carries the same SwRS in the same commit.
  `just requirements-update` must then show no loss: no SwRS goes from tested to not tested.

**Merging near-duplicates.** Merging stays allowed when it keeps every assertion: the merged test keeps the intent of each one, for example as a
table with one row per input. A merge never removes an assertion, so it never counts as removing a redundant test.

**How far the figures may fall.** Measure the mutation score (column "score" of "Score per sub-folder
of src/core") and the coverage of each touched sub-folder before and after, with the same command:

| Mutation score of the sub-folder before the campaign | Limit |
| --- | --- |
| Under 80 % | No fall at all, of the score or of the coverage. The campaign only adds tests there. |
| 80 % or more | The score and the coverage each fall by at most 1 point, and never under 80 % without the maintainer's agreement. |

No command measures the coverage of `src/core` today: the plan of the campaign says how it is
measured, and the maintainer agrees to it before the first removal.

**Commands.**

| Command | Use |
| --- | --- |
| `just mutation-core [SAMPLE]` | The measure before and after. It can take hours: run it in the background. |
| `just check-markers` | The requirement markers still follow their rules. |
| `just requirements-update` | Refreshes the generated coverage of the requirements; read its diff for a loss. |
| `just check` | The project's checks, after each group of removals. |
```

### 2. `AGENTS.md`: one line

One entry in the "Guidelines" list, after the one on fake secrets:

```markdown
- When removing or merging tests in a pruning campaign:
  ["Rules of a pruning campaign"](CONTRIBUTING.md#rules-of-a-pruning-campaign)
```

### 3. Pull request

A `docs:` commit, with no scope. No SwRS, no marker and no entry in `requirements/tiers/log.md`,
because no behaviour changes. No `CHANGELOG.md` line, as for the last `docs:` change of these two
files (20c855f2).

## Decisions

| Answer | Decision | Where |
| --- | --- | --- |
| Q1 | The rules go in `CONTRIBUTING.md`, next to "Mutation testing of src/core"; `AGENTS.md` gets one line that links to them | 1, 2 |
| Q2 | Sub-folder already under 80 %: no fall of the score or the coverage, only added tests | 1, limits |
| Q2 | Elsewhere: at most 1 point, never under 80 % without the owner's agreement | 1, limits |
| Q3 | A test is removed only if it kills no mutant; no redundant test is ever removed; a focused test stays when a broad one kills the same mutants | 1, candidates |
| Intent | How a candidate is judged: kills nothing only; redundant and not judged never; the whole sub-folder decides, never a sample | 1, candidates |
| Intent | `@tests_req` kept by another test with the same SwRS, in the same commit, and no loss in `just requirements-update` | 1, which test stays |
| Intent | Regression and boundary tests are kept even when redundant | 1, which test stays |
| Intent | A merge keeps the intent of every assertion | 1, merging |
| Intent | The four commands, `just mutation-core` in the background | 1, commands |
| Intent | The owner may change any rule; improvements are recommended before the start | 1, opening |

The CR-450 note says "the score must not fall" after each removal. Q2 replaces that rule.

## Out of scope

- Running a campaign, and removing, merging or adding any test.
- Any change to `scripts/mutation/`, the Stryker configurations, the `justfile` or CI, a coverage
  command included.
- The figures of the CR-450 sample. They are old: a campaign measures its own starting figures.
- The rest of the CR-450 note (timings, advice on running the tool).
- `docs/how-we-test.md`, which already links to `CONTRIBUTING.md`.

## Evidence

Every check reads the two shipped files at the head under test.

1. **The rules are there.** A reading of `CONTRIBUTING.md` finds each row of "Decisions" in the new
   section. The section sits between "Mutation testing of src/core" and "Preview performance probe".
2. **The rules match the tool.** The report titles quoted in the section are those that
   `scripts/mutation/report-render.mjs` writes, and the four commands are recipes of the `justfile`
   (`just --list`).
3. **The link works.** `AGENTS.md` has one new entry. On the pushed branch, its link opens the new
   section on GitHub.
4. **No process role is named.** `test/build/test_guideline_isolation.py` passes (run by
   `just release-tests`).
5. **The site still builds.** After `just site-assemble`, `contributing.html` shows the section with
   its three tables.
6. **Nothing else changes.** `git diff --stat` against the base lists `AGENTS.md` and
   `CONTRIBUTING.md` only.
7. **Gates.** `just check` and `just preflight` pass.

## Questions for the Chief of Staff

None blocks the start: the text above holds without an answer.

1. **Coverage has a limit but no measure.** The answers limit the fall of the coverage, and Studio has
   no command that gives it. Should this CR leave the choice to the campaign's plan, or should a
   separate CR add a coverage command first? Recommended: leave it to the plan. The Pruning Driver's
   card already makes it ask the owner.
2. **Same SwRS, or same scenario?** A marker names a scenario (`@tests_req <id>#S2`), but the answers
   ask only for the same SwRS. `just requirements-update` lists test files, not scenarios. So a
   campaign could remove the only test of scenario S2, keep a test of S1, and break no rule.
   Recommended: require the same scenario, and check it with the `scenario_markers` list of
   `okfreq trace requirements --json`.
3. **Kills in another sub-folder.** The run of one sub-folder does not show the mutants its tests kill
   elsewhere in `src/core`, so a removal could lower another sub-folder's score unseen. Recommended:
   keep the rule as decided, and let the first campaign say whether a final run on all of `src/core`
   is worth its hours (about 7.4 h, estimated by the CR-450 note).
