# Pruning plan: CR-628, first campaign on `src/core`

Status: draft for the owner's yes. No removal, no long run before it.
Base: `origin/main` at 1e4a54f4 (CR-627's "Rules of a pruning campaign" is in it). Worktree set up (`just dev` done).

## 1. What the timing run showed

I ran the sample `just mutation-core "src/core/navigation/**/*.ts"` (4 files, 518 mutants) once, on 2026-12-18.
**It failed**: Stryker stopped with "Initial test run timed out" (its 5-minute dry-run limit) after the
compile (about 1 min) and the checker start-up. The dry run executes all 243 `test/core` files in 7 test-runner
processes. The machine was busy at that time (CPU load 76–94 % from other processes, none of them Stryker
after it stopped). So I have **no measured time per mutant yet**; the plan uses CR-450's 0.91 s per mutant.
Nothing was decided from this run.

Proposed: redo the timing run in a slot you choose, with the machine otherwise idle (about 10 minutes for
`navigation`). If the dry run still times out on an idle machine, the first change of the PR is
`dryRunTimeoutMinutes` in `scripts/stryker.config.mjs` (a rule improvement, see 7).

## 2. Scope proposed

Proposed sub-folder: **`src/core/edits`** (6 files, about 1,040 lines, tests in `test/core/edits`: 9 files, about 74 tests).
Why: all its files are small and pure (text and line-ending edits, find/replace, front-matter edits), so
mutants are cheap and each test file maps to one source file, which keeps the report's "Tests that kill
nothing" list complete (trap 3 only judges a test whose file is named after a source file of the run).
It has the most tests per source line of the small folders (0.07, against 0.09 for `navigation` but with
only 454 lines), so there is something to look at. Its score is **unknown**: I expect it above 80 %,
but the whole run decides. If it starts under 80 %, the campaign only adds tests there, and I will say so
in the report.
Fallback if its first measure is under 80 % or too noisy: `navigation` (4 files, 43 tests, 518 mutants, smallest run).
Larger folders (`mapping`, `frontmatter`, `preview`, `render`) are out: they do not fit one 90-minute hold with their
other-layer phase and their overhead, and a small result is the normal one for a first campaign.

## 3. Commands

| Step | Command |
| --- | --- |
| Setup | `just dev` (done in the worktree) |
| Measure (mutation) | empty `out/reports/mutation/`, then `just mutation-core "src/core/edits/**/*.ts"` (trap 1 and 3 of the specification) |
| Raw reports kept | copy `out/reports/mutation/` to `work/measures/<name>/` after each run (trap 2) |
| Other-sub-folder check (Q4) | before any removal: list the test files of other sub-folders that import the candidate tests' modules, and the source files those tests reach; run those files with `just mutation-core "<files>"` and keep the candidate only if it kills nothing there too |
| Markers | `just check-markers`, `just requirements-update` (read the diff for a loss) |
| Per lot | `just check` |
| Final | `just preflight` (static and security stages on Windows) and the CI of the PR |

## 4. Coverage

No command measures it today. Proposed, **no new dependency**: Node's built-in coverage on the compiled unit tests,
`node --test --experimental-test-coverage --test-coverage-include="out/src/core/edits/**" <compiled test/core files>`,
line and branch coverage read for the touched sub-folder, run with the same command before and after, saved
in `work/measures/<name>/coverage.txt`. I have not yet run it (the machine was busy); the exact form is
checked in the first measure run and written in the report. I do **not** propose a build-failing coverage
threshold in this PR: the spec's PR changes only tests, and the threshold would need a decision about which
sub-folders it covers. I propose it as a follow-up (see 7). Say if you want it in this PR.
Fallback if the built-in measure fails on the compiled layout: Stryker's covered/not-covered mutants count
("mutation coverage", already in `summary.json`) is reported as the coverage figure and named so.

## 5. Threshold

The project's rules: score and coverage of the touched sub-folder fall by at most 1 point when it is at 80 % or more,
never under 80 % without your agreement; under 80 %, no fall at all. Both are measured before and after with the same commands.
I propose the default, unchanged.

## 6. Runs, time and cost

Estimates from CR-450's 0.91 s per mutant and about 6 minutes of fixed overhead per run (compile, checker start,
sandbox build, full dry run of 243 test files). The mutant count of `edits` is about 1,100–1,600 (about 1.3 per line,
as `navigation`'s 518 mutants on 454 lines). To be confirmed by the first run.

| Run | Content | Estimate |
| --- | --- | --- |
| R0 | timing sample (`navigation`), redo | about 10 min |
| R1 | "before": whole `edits` (core phase, then the others phase on its holes) | about 25–40 min |
| R2 | Q4 check: files of other sub-folders reached by the candidates | 5–20 min, depends on the list |
| R3.. | after each lot: whole `edits` again | about 25–40 min each |
| Final | the Verifier's own run at the final head, from an emptied `out/reports/mutation/` | about 25–40 min |

Each run fits one lease hold (90 min). With 2 lots, the total is about 2.5–4 hours of machine time. The cost
in model use is small: the long waits are host background tasks; I count about 6–10 agent sessions (Coders, Inspectors, Verifiers).
Everything runs in the worktree, one run at a time, with no edit to `src/core/edits` or `test/core/edits` while a run works.
**The long runs wait for your slot.**

## 7. Lots

1. **Lot 1: removals and merges** from R1's "Tests that kill nothing" list, after R2, plus the marker moves.
   Tests kept whatever the report says: regression tests, boundary tests, tests under "Tests not judged", tests the
   report only counts, redundant tests, tests whose timeouts hold the score (trap 4), `@tests_req` carriers without a stayer.
2. **Lot 2: holes** `edits/<module>.holes.test.ts`: the obvious tests for surviving mutants (each fails with its mutant,
   passes on the code). Serious holes become findings.
If lot 1 is empty (nothing kills nothing), the campaign has only lot 2 and says "nothing to prune" in the report.
Lots 1 and 2 are two rounds, so the round limit (3) holds; no change of the limit is needed.
Within a lot, parallel Coders work per test file (no shared file) only if the list is long.

## 8. Rules read and gaps, with proposed improvements

I read `AGENTS.md`, the constitution, `CONTRIBUTING.md` ("Mutation testing of src/core", "Rules of a pruning campaign"),
the requirements guidelines (markers) and the commit and PR guidelines. Gaps:

1. **Dry-run timeout.** `just mutation-core "<sample>"` always runs all 243 `test/core` files in its initial run; Stryker gives it 5
   minutes, and it timed out on a busy machine (section 1). Improvement: `dryRunTimeoutMinutes: 15` in `scripts/stryker.config.mjs`, and a line
   in CONTRIBUTING saying to run it on an otherwise idle machine. A first change of the PR if confirmed.
2. **Q4 is not in the rules.** They say "run the whole sub-folder" but not what to do about tests that kill mutants only in
   another sub-folder. Improvement: add the owner's answer of 2026-12-15 (judge in the sub-folder, then run the files of the other sub-folders the candidates reach before any removal).
3. **No coverage command, no failing threshold.** Improvement: a `just coverage-core [SUBFOLDER]` target on the built-in Node coverage, and a threshold later (follow-up CR, not this PR).
4. **Reset between measures.** The two traps (the incremental file, `just preflight` clearing `out/`) are in the CR, not in CONTRIBUTING.
   Improvement: a one-line step "empty `out/reports/mutation/` before each measure" and a `just mutation-core-fresh` that does it.
5. **Timeouts (trap 4).** The rules do not say that a test that reaches a timed-out mutant is kept. Improvement: add that line.
6. **No time per sub-folder.** Improvement: the report of this campaign gives the mutant count and time of `edits`, to plan the next ones.

Which of 1–6 go into this PR is your choice (default proposal: 1, 2 and 5 as text and the config line; 3, 4 and 6 as follow-ups).

## 9. Starting figures

None measured yet (R0 failed, R1 not run). CR-450's old sample figures are not used.

## 10. Questions for you

1. Yes to this plan (sub-folder `edits`, fallback `navigation`, built-in Node coverage with no new dependency, no failing threshold in this PR)?
2. Which of the rule improvements 1–6 go into the PR?
3. When may the long runs use the machine (R0 and R1 first, about 40–50 minutes in total, machine idle)?
