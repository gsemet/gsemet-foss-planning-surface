# First pruning campaign on `src/core`

kind: pruning

Short name: `first-pruning`

## Goal

One sub-folder of `src/core` loses the unit tests that kill no mutant, and its code stays as well
protected as before. The owner approves a plan before any test goes. At the end, the owner reads what
was removed, what was kept, the time and the cost.

This is also the first real campaign of chantier's Pruning Driver. Its report says how the role did,
so that chantier can keep what holds for any project.

## When it runs

- Last in the batch, after CR-627 (`studio-rules-for-a-pruning-campaign-writ`, "Rules of a test
  pruning campaign, in CONTRIBUTING.md") is merged. The campaign follows those rules, so it cannot
  start without them.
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

**Past results.** CR-450 ran on a sample: 51 files, 70.0 % at first. It found many more holes than
useless tests, so a short list of removals is a normal result. Its figures are old and partial. They
can help to choose where to look, never to judge a test or to serve as a starting figure.

**Coverage.** No command measures the code coverage of `src/core`.

**Four traps in the tool:**

1. *A second run can reuse old results.* Stryker keeps
   `out/reports/mutation/core/stryker-incremental.json` between runs, and our test runner gives it no
   test file or line. A test edited under the same name therefore counts as unchanged.
2. *`just preflight` deletes the reports.* It starts with `just clean`, which removes `out/`.
3. *The report judges only some tests.* When a run does not cover all of `src/core`, the report lists
   a test only if its file is named after a source file of the run. The others are counted, not
   listed. The report calls such a run a "sample", even when it covers a whole sub-folder.
4. *Timeouts name no test.* A mutant that times out counts as killed in the score, but the report does
   not credit a test for it. A test listed as killing nothing can therefore still matter to the
   score. The "mutants reached" column shows when a test reaches such a mutant.

## What happens

### 1. Measure first, then propose a plan

The Driver reads the project's rules, then does a short timing run on a sample with
`just mutation-core`. This run helps to choose the sub-folder and to estimate the time. It decides no
removal.

The Driver then writes `pruning-plan.md` in its work folder, with:

- the one sub-folder it proposes, and why. Nobody names it in advance. A sub-folder under 80 % can
  only gain tests, so the plan says on which side of 80 % it expects the proposed one to be;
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
change the owner made.

This is the only yes before the pull request. The owner is not asked again when the list of tests is
known: the pull request shows every removal, and the owner reads it before the merge.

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

The campaign follows "Rules of a pruning campaign" in `CONTRIBUTING.md`, and the owner's prudent rule:
**only a test that kills no mutant is removed; no redundant test is removed.**

| Subject | Rule |
| --- | --- |
| May be removed | Only a test under "Tests that kill nothing" in the report of the whole sub-folder |
| Redundant tests | All stay. A focused test stays even when a broad one kills the same mutants, because it shows where the code broke |
| Never removed | A test under "Tests not judged", or one the report only counts; a regression test; a boundary test |
| `@tests_req` | The test is removed only if a test that stays carries the same SwRS, in the same commit, and `just requirements-update` shows no loss |
| Near-duplicates | May be merged, for example into a table with one row per input. The merged test keeps the intent of every assertion. A focused test is not merged into a broad one |
| Sub-folder at 80 % or more | Score and coverage each fall by at most 1 point, never under 80 % without the owner's agreement |
| Sub-folder under 80 % | No fall at all; the campaign only adds tests there |

If the merged text of CR-627 still lets a redundant test go, the prudent rule wins and the Driver
reports the difference. For anything else, the text in `CONTRIBUTING.md` wins over this table.

**Holes.** The campaign adds the obvious tests for the mutants that survive. Each new test fails with
its mutant and passes on the code. They follow the habit of CR-450: a `<module>.holes.test.ts` file
beside the module's tests. A serious hole (a design question, a wrong behaviour, a fix needed in
`src/`) becomes a finding in the report. It is not fixed here.

**Proof of each lot.** A lot is pushed, its CI passes, and the Verifier proves it before the next lot
starts. The Verifier reads the score and the coverage in the raw reports of the run made at that
lot's head.

### 5. Report, then stop

`04-pruning-report.md`, in this change request's folder, has:

- the figures of the sub-folder before and after: mutation score, coverage, number of tests, run time;
- each test removed or merged, with its reason;
- each test added, with the mutant it kills;
- the findings: where, what survives, why it matters, what to change;
- the rule improvements proposed, and those the owner accepted;
- **how the role did**: what it removed, the tests that kill nothing but were kept and why, the number
  of redundant tests left in place, the cost and time against the plan, and what helped or got in the
  way. Each remark says whether it holds for any project or for Studio only.

The change request stops after this one sub-folder. The owner reads how the role did, and only then
are the next sub-folders filed, as new change requests. The Chief of Staff also offers each finding to
the owner as an inbox item.

## What the pull request changes

| Path | Change |
| --- | --- |
| `test/core/<sub-folder>/` | Tests removed, merged and added; markers moved with them |
| `requirements/` | What `just requirements-update` regenerates, and a dated entry in `requirements/tiers/log.md` when the evidence of a requirement changes |
| What the approved plan names, and nothing more | For example a coverage command, or an accepted rule improvement in `CONTRIBUTING.md` |

Its commits are of type `test:`, with no scope. There is no `CHANGELOG.md` line, because nothing
changes for a user. The description gives the before and after figures, and lists every test removed or
merged with its reason.

## Decisions

| Source | Decision | Where |
| --- | --- | --- |
| Q1 | The Driver measures first and proposes the first sub-folder, the duration and the cost | 1 |
| Q1 | The owner says yes to the plan before any removal | 2 |
| Q1 | No sub-folder is named in advance | 1 |
| Q2 | The change request stops after the first sub-folder; the next ones are filed once the owner has read how the role did | 5 |
| Q3 | No second yes on the list of tests; the pull request shows every removal before the merge | 2 |
| Owner, rules Q3 | The prudent rule: only tests that kill no mutant are removed, no redundant test is | 4 |
| Settled | "Measures first" is a short timing run on a sample; the whole sub-folder runs after the yes | 1, 3 |
| Settled | `kind: pruning`; runs last in the batch, after CR-627 is merged | Title, "When it runs" |
| Settled | The plan, which the owner approves, says how coverage is measured | 1 |
| Settled | The owner decides when the long runs use the machine | "When it runs" |
| Intent | The yes comes before the long run; a run over 90 minutes is cut | 1, 2 |
| Intent | The whole sub-folder is run before a removal, never a sample | 3 |
| Intent | Each lot is proved by the Verifier | 4 |
| Intent | At most 1 point of fall, the 80 % floor, no fall under 80 % | 4 |
| Intent | Obvious tests are added; serious holes become findings | 4 |
| Intent | The owner reads how the role did | 5 |

## Out of scope

- Any other sub-folder of `src/core`.
- Removing a redundant test.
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
4. **Only tests that kill nothing were removed.** Every test the diff removes is in the `zeroKill` list
   of the "before" `summary.json`, and is no killer in its `core/mutation.json`. The report gives its
   reason.
5. **Each merge keeps its assertions.** For each merge, the report names the old tests and the new one,
   and a reading of the diff finds the intent of every old assertion in the new test.
6. **No requirement lost its test.** After `just requirements-update`, no SwRS goes from tested to not
   tested. `just check-markers` passes.
7. **Each added test earns its place.** The mutant the report names for it survived, or was not
   covered, in the "before" report. It is killed in the "after" report, and the new test is among its
   killers.
8. **Only one sub-folder changed, and no product code.** `git diff --stat` against the base lists no
   file of `src/`, one sub-folder of `test/core/`, and otherwise only the paths of "What the pull
   request changes".
9. **The pull request shows every removal.** The tests listed in its description are those the diff
   removes or merges.
10. **The gates pass.** `just check` after each lot, `just preflight` at the final head, and the CI of
    the pull request. On Windows, `just preflight` runs the static and security stages only.
11. **The report is complete.** `04-pruning-report.md` has every part listed in section 5, "how the
    role did" included.

If the campaign ends with no pull request, only points 1 (the owner's answer) and 11 apply.

## Questions for the Chief of Staff

1. **Does "kills no mutant" mean in the sub-folder, or in all of `src/core`?** The run of one
   sub-folder does not show the mutants a test kills in the others. A test listed there as killing
   nothing could still protect another sub-folder, and its removal would lower that score unseen. The
   prudent rule of 2026-11-22 spoke of "the full run", planned on all of `src/core`; the intent of this
   change request asks for the whole sub-folder. This specification follows the intent. Recommended:
   keep the run on the sub-folder, and before a removal, also run the files of the other sub-folders
   that the candidate tests reach. This costs far less than the 7.4 hours of a full run. CR-627's
   specification raises the same point (its question 3), so one answer should serve both.
