# First pruning campaign on `src/core`

kind: pruning

Short name: `first-pruning`

## Goal

The unit tests of `src/core` lose the tests that prove nothing, and the code stays as well protected
as before. The owner approves a plan before any test goes. At the end, the owner reads what was
removed, what was kept, the time and the cost.

This is also the first real campaign of chantier's Pruning Driver. Its report says how the role did,
so that chantier can keep what holds for any project.

## When it runs

- Last in the batch, after CR-627 ("Rules of a test pruning campaign, in CONTRIBUTING.md") is merged.
  The campaign follows those rules, so it cannot start without them.
- The other condition is met: chantier v0.18.0, which ships the Pruning Driver, was published on
  2026-12-12.
- The long runs use the owner's machine. The owner decides when they run.
- The pull request is based on `main`. A pruning change request stands in no stack.

## Current state (`main` at cb488e09)

The Driver reads all of this again at its starting head: the requirements rework that merges before
it changes requirement IDs and markers in the tests.

**The tool.** `just mutation-core [SAMPLE]` runs StrykerJS 10.1.1 on `src/core` in two phases: the
`test/core` tests, then the tests of the other layers on the holes that remain. It writes
`summary.md` and `summary.json` in `out/reports/mutation/`, and the raw reports in
`core/mutation.json` and `others/mutation.json` there.

**The size.** `src/core` has 21 sub-folders, from one source file (`find`, `paste`, `scroll`) to 55
(`render`, with about 650 tests). CR-450 measured about 0.91 s per mutant on this machine, which gives:

- about 5,900 mutants in 90 minutes, the longest run allowed in one hold;
- about 7.4 hours for all of `src/core`.

**Past scores.** CR-450 ran on a sample: 51 files, 70.0 % at first. Its figures are old and partial.
They can help to choose where to look, never to judge a test or to serve as a starting figure.

**Coverage.** No command measures the code coverage of `src/core`.

**Three traps in the tool:**

1. *A second run can reuse old results.* Stryker keeps
   `out/reports/mutation/core/stryker-incremental.json` between runs, and our test runner gives it no
   test file or line. A test edited under the same name therefore counts as unchanged.
2. *`just preflight` deletes the reports.* It starts with `just clean`, which removes `out/`.
3. *The report judges only some tests.* When a run does not cover all of `src/core`, the report lists
   a test as useless only if its file is named after a source file of the run. The others are counted,
   not listed.

## What happens

### 1. Measure first, then propose a plan

The Driver reads the project's rules, then does a short timing run on a sample with
`just mutation-core`. This run helps to choose the sub-folder and to estimate the time. It decides no
removal.

The Driver then writes `pruning-plan.md` in its work folder, with:

- the first sub-folder it proposes, and why. No sub-folder is named in advance. Under CR-627's rules,
  a sub-folder below 80 % can only gain tests, so the plan says on which side of 80 % it expects the
  proposed one to be;
- the exact commands, and the runs. A run longer than 90 minutes is cut into runs that fit;
- the expected time, per run and in total, and the cost estimate. The total counts the run before, the
  runs after each lot and the Verifier's final run;
- the limits that apply, and the starting figures known so far;
- how coverage is measured, with the same command before and after. A new dependency is named there,
  because the constitution (section 5) allows one only when the task does;
- the lots, and how the work is split;
- the gaps found in the project's rules, each with a proposed improvement.

The Driver hands the plan back as a question and waits.

### 2. The owner says yes

No long run and no removal starts before the owner's yes. It is recorded in `02-answers.md`, with any
change the owner made. The yes covers that plan only: another sub-folder needs another yes.

If the owner declines the plan, the campaign ends with its report and no pull request.

### 3. Run the whole sub-folder

The Driver runs every source file of the sub-folder, never a sample, and measures its coverage. These
are the "before" figures.

- A sub-folder too large for one run is cut by files. The parts add up in one report, because Stryker
  keeps the earlier parts. The report is read only when every source file of the sub-folder is in it.
- Each new measure starts without the results of the previous one: `out/reports/mutation/` is emptied
  first (trap 1).
- The raw reports are copied to the work folder after each run (trap 2).
- Nobody edits the code or the tests of the sub-folder while a run works.

### 4. Remove, merge and add tests, lot by lot

The rules are those of "Rules of a pruning campaign" in `CONTRIBUTING.md`. They win over the summary
below if CR-627's merged text differs:

| Subject | Rule |
| --- | --- |
| May be removed | A test the report lists as killing nothing, or as redundant |
| Never removed | A test the report does not judge; a regression test; a boundary test |
| `@tests_req` | Removed only if a test that stays carries the same SwRS, in the same commit, and `just requirements-update` shows no loss |
| Near-duplicates | The merged test keeps the intent of every assertion |
| Sub-folder at 80 % or more | Score and coverage each fall by at most 1 point, never under 80 % without the owner's agreement |
| Sub-folder under 80 % | No fall at all; the campaign only adds tests there |

**Holes.** The campaign adds the obvious tests for the mutants that survive. Each new test fails with
its mutant and passes on the code. They follow the habit of CR-450: a `<module>.holes.test.ts` file
beside the module's tests. A serious hole (a design question, a wrong behaviour, a fix needed in
`src/`) becomes a finding in the report. It is not fixed here.

**Proof of each lot.** A lot is pushed, its CI passes, and the Verifier proves it before the next lot
starts. The Verifier reads the score and the coverage in the raw reports of the run made at that
lot's head.

### 5. Report

`04-pruning-report.md`, in this change request's folder, has:

- the figures of each touched sub-folder before and after: mutation score, coverage, number of tests,
  run time;
- each test removed or merged, with its reason;
- each test added, with the mutant it kills;
- the findings: where, what survives, why it matters, what to change;
- the rule improvements proposed, and those the owner accepted;
- **how the role did**: what it removed, the candidates it kept and why, the cost and time against the
  plan, and what helped or got in the way. Each remark says whether it holds for any project or for
  Studio only.

After the hand-back, the Chief of Staff offers each finding to the owner as an inbox item.

## What the pull request changes

| Path | Change |
| --- | --- |
| `test/core/<sub-folder>/` | Tests removed, merged and added; markers moved with them |
| `requirements/` | What `just requirements-update` regenerates, and a dated entry in `requirements/tiers/log.md` when the evidence of a requirement changes |
| What the approved plan names, and nothing more | For example a coverage command, or an accepted rule improvement in `CONTRIBUTING.md` |

Its commits are of type `test:`, with no scope. There is no `CHANGELOG.md` line, because nothing
changes for a user. The description gives the before and after figures.

## Decisions

| Source | Decision | Where |
| --- | --- | --- |
| Q1 | The Driver measures first and proposes the first sub-folder, the duration and the cost | 1 |
| Q1 | The owner says yes to the plan before any removal | 2 |
| Q1 | No sub-folder is named in advance | 1 |
| Settled | `kind: pruning`; runs last in the batch, after CR-627 is merged | Title, "When it runs" |
| Settled | The plan, which the owner approves, says how coverage is measured | 1 |
| Settled | The owner decides when the long runs use the machine | "When it runs" |
| Intent | The yes comes before the long run; a run over 90 minutes is cut | 1, 2 |
| Intent | The whole sub-folder is run before a removal, never a sample | 3 |
| Intent | Each lot is proved by the Verifier | 4 |
| Intent | At most 1 point of fall, the 80 % floor, no fall under 80 % | 4 |
| Intent | Obvious tests are added; serious holes become findings | 4 |
| Intent | The owner reads how the role did | 5 |

Q1 says "measures first" and the intent says "yes before the long run". Both hold: the first measure
is the short timing run, and the whole sub-folder runs after the yes.

## Out of scope

- Any change to `src/`, a fix for a wrong behaviour found on the way included.
- The tests of the other layers (`test/page`, `test/session` and so on), and the integration,
  acceptance and visual tests.
- Removing a requirement.
- Mutation testing in CI, in `just check` or in `just preflight`.
- The backlog item `mutation-testing-rest` (one overnight run of every layer).

## Evidence

The checks read the files at the head under test, and the raw reports of the runs.

1. **The plan came first.** `02-answers.md` holds the owner's yes, dated before the first long run and
   the first commit that removes a test.
2. **The whole sub-folder was run.** Every `.ts` file of the sub-folder, `.d.ts` files aside, is in
   the "before" and the "after" `core/mutation.json`.
3. **The limits hold.** Score and coverage, before and after, come from the same commands and respect
   the table of part 4. At the final head, the Verifier runs the measure itself, from an emptied
   `out/reports/mutation/`.
4. **Each removal is justified.** Every test that the diff removes or merges is in the report with its
   reason. A removed test is in the "before" list of tests that kill nothing or of redundant tests.
5. **No requirement lost its test.** After `just requirements-update`, no SwRS goes from tested to not
   tested. `just check-markers` passes.
6. **Each added test earns its place.** The mutant the report names for it survived, or was not
   covered, in the "before" report. It is killed in the "after" report, and the new test is among its
   killers.
7. **No product code changed.** `git diff --stat` against the base lists no file of `src/`, and only
   the paths of "What the pull request changes".
8. **The gates pass.** `just check` after each lot, `just preflight` at the final head, and the CI of
   the pull request. On Windows, `just preflight` runs the static and security stages only.
9. **The report is complete.** `04-pruning-report.md` has every part listed in section 5, "how the
   role did" included.

If the campaign ends with no pull request, only points 1 (the owner's answer) and 9 apply.

## Questions for the Chief of Staff

1. **Can a redundant test be removed?** Two owner answers differ. On 2026-11-22 the owner chose the
   "prudent" rule, kept in the backlog item `mutation-testing-rest`: remove only tests that kill
   nothing, and keep a focused test even when a broad one kills the same mutants, because it shows
   where the code broke. CR-627's rules let a redundant test go. This specification follows CR-627,
   the later text, but its answers do not mention the earlier rule. Recommended: ask the owner before
   CR-627 starts, and propose the prudent rule.
2. **One sub-folder, or several?** Q1 speaks of the "first sub-folder" and does not say whether this
   change request stops there. Recommended: stop after the first, read how the role did, then file the
   next ones.
3. **Does the owner see the list of tests before they go?** The exact list exists only after the long
   run, so after the yes to the plan. The specification asks for no second yes. Recommended: keep it
   so, since the pull request shows every removal before the merge.
