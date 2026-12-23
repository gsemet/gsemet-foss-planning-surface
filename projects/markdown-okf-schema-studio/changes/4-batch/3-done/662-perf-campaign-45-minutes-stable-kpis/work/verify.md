# CR-662 verification

Result: VERIFIED
Head: 9a8ca5e952419f80d200d30d9e48f6fea5d0e60b
Open:
- **UNVERIFIED:** "Runs made again after a runner change" (claim 6): not done; equivalence of the default run proven instead; disclosed in the PR, for the owner to accept.
Not judged here (Driver's): `just preflight`, CI `static` (red on an advisory of main) (claim 9).
PR body: 3 wording items, one of them a fact the specification asks for (run start and end times).

## Scope of this pass

Normal pass. The brief bars the test suite; the single way out used: the CR changes what `perfCampaign.test.ts` covers, so that file and `perfComplexDocument.test.ts` alone were compiled and run. No VS Code window, no `perf-campaign`, `perf-kpi` or full gate was started. Base: `b25bc32e` (merge base with origin/main). Temporary builds of `b25bc32e` and `1a162bd` were made under `out/` from `git archive` (no extra worktree) and removed; `git status --porcelain` is empty.

## Claim 1: unit evidence (judged 9a8ca5e)

- `npx tsc -p .` exit 0, then `node scripts/node-test.mjs verifier-perf out/test/build/perfCampaign.test.js out/test/build/perfComplexDocument.test.js`: 32 tests, 32 pass, 0 fail (`verifier/evidence/tests-head-9a8ca5e.log`).
- Sources of `b25bc32e` with the head's `perfCampaign.test.ts`: all 58 `tsc` errors are in that test file; the same two files run: 16 pass, 16 fail (`verifier/evidence/tests-base-b25bc32e.log`).
- The 16 failures are all new or rewritten tests. Of the 18 test names absent from the base, 2 pass there, both holding kept behaviour: "a launch that fails for another reason than the budget still gives exit 1" and "references is measured when it is named".
- Each bullet of the specification's unit evidence has a test in the head run; `perfComplexDocument.test.ts` has no diff and passes (documents keep their bytes).

## Claim 2: the default plan (judged 9a8ca5e)

`node verifier/plan.js <out>` calls the compiled `runPerfCampaign(parseCampaignArgs([]))` with a stub machine and prints each launch.

- Head: budget 38, 3 launches, max wait 2; `2m-1`, `2m-2`, `2m-3`, document `2m` mix, `session=false profile=false`, journeys `open,comment,type,live,thread` (`open` first). No other launch.
- Base, same command: no budget, max wait 30; `500k-1..3`, `2m-1..3` with seven journeys, then `session`.
- Files: `verifier/evidence/plan-before-b25bc32e.txt`, `plan-after-9a8ca5e.txt`.
- A figure over its limit starts no variant: test "with no argument the campaign launches only what the KPIs need, even with a figure over its limit" (claim 1).
- Dropped cases still launch by name (same script with arguments): `--document 500k`, `diagrams,nesting,comments`, `references`; `--journey scroll`, `select`, `type`, `thread`, `session`; `--document 2m --journey open`. Each gave the named launches, without a budget.

## Claim 3: a bad `--budget-minutes` is refused (judged 9a8ca5e)

`node -r verifier/nospawn.js out/test/integration/perfCampaign.js --budget-minutes <v>` (any `child_process` call would exit 99):

- `0`, `0.5`, `-5`, `abc`, empty, `Infinity`, `NaN`: each prints `perf-campaign: --budget-minutes needs a number of at least 1, got "<v>".` and exits 2.
- No value: `perf-campaign: --budget-minutes needs a value.`, exit 2.
- No process was started; `out/reports/perf-campaign/` held 4 entries before and after.

## Claim 4: the real runs match the raw reports (runs at 1a162bd, judged 9a8ca5e)

- `work/scratch/section5/{campaign1,campaign2,budget8}` `report.json` and `summary.md` are byte identical to the files under `out/reports/perf-campaign/` of the worktree.
- `report.json`: commit `1a162bdc`, `dirty=false`, schema 2, budget 38 (8 for the budget run), 3 launches all exit 0 and none noisy, no session, no failure; 2 MB document SHA-256 `36efa232286750ea`.
- KPI medians recomputed from the six raw `launches/2m-*.json`, run 1 / run 2 / difference `|a-b|/min(a,b)`: open.firstContent 954.2 / 1388.2 / 45.5 %; open.complete 40492.5 / 51148.2 / 26.3 %; buttonToBox 200.3 / 201.2 / 0.4 %; saveToHighlight 1586.8 / 1631.9 / 2.8 %; blockOpen 769 / 731.4 / 5.1 %; commitToRender 926.4 / 860.8 / 7.6 %; keyToPreview 762.3 / 761.65 / 0.1 %; firstAction 2688.6 / 2675.1 / 0.5 %. They equal `section5-results.md`; six KPIs within 15 %, two outside and dropped, six is at least five.
- `perf-kpi` (`kpi1/kpi.md`, `kpi2/kpi.md`): comment-selection 8.9 and 9.35 ms, comment-create 107.9 and 107.6 ms.
- 45-minute fit: campaign totals 24 min 36 s and 24 min 44 s; pair 1 00:25:28 to 00:54:59 (29 min 31 s), pair 2 00:55:25 to 01:24:51 (29 min 26 s). End times match the log file times, campaign starts match the reports' `startedAt`; the command start times are the Driver's record.
- Budget runs: `budget8.log` shows `2m-1` cut after `open, comment, type, live`, `2m-2` and `2m-3` not run, `KPI 2m thread.firstAction: no sample`, exit 1; `budget0.log` shows the refusal, exit 2. The budget run's total is 8 min 2 s for an 8 min budget (2 s of kill and last load sample).

## Claim 5: the runner changes since 1a162bd leave the default run unchanged (judged 9a8ca5e)

- `git diff --stat 1a162bdc HEAD`: `perfCampaign.ts`, `perfCampaignReport.ts`, its test, `CONTRIBUTING.md`, `how-we-test.md`, `ci.guidelines.md`. No change to `perfComplex.ts`, `test/probe`, `run-tests.ts`, `test/shared`, `src`.
- Launch plan of the compiled `1a162bd` runner and of the head's: identical, every launch field.
- Code diff read: KPI list without the two `open` entries, `open` added back to the journeys by name, margin campaigns recorded; new-folder removal after `io.launch` returns and after the launch is timed; an unreadable launch report no longer throws. None of these is inside a measured launch.

## Claim 6: **UNVERIFIED:** runs made again after a runner change (judged 9a8ca5e)

The specification ("Real runs") says: "If the code of the runner or of the scenario changes after these runs, they are made again." The runner changed after the runs (claim 5) and none was made again (`work/coder/r3.md`; `out/reports/perf-campaign/` holds only the three `1a162bdc` reports). So no real window has run the head's folder removal or unreadable-report path; unit tests with a stub launcher cover them (claim 1). The KPI list edit is itself what section 5 of the specification requires after the runs. Accepted here on claim 5: the margins describe what the head measures. The posted PR states it under "Autonomous decisions" and "Known gaps".

## Claim 7: protected files (judged 9a8ca5e)

`git diff --stat b25bc32e HEAD -- test/shared/perfKpi.ts test/integration/perfComplex.ts test/probe test/integration/perfKpiCampaign.ts src requirements package.json docs/performance`: empty. The `ci-perf` recipe of the `justfile` is identical (31 lines compared); the only `justfile` change is the comment above `perf-campaign`. `dumpOnDeadline` defaults to true and the launch environment drops an inherited `STUDIO_BUDGET_DEADLINE`, so other callers keep their hang dump.

## Claim 8: documentation and report format (judged 9a8ca5e)

Read in the diff: `CONTRIBUTING.md` gives the default run, budget, argument, quiet-machine rule, six KPIs with limits and margins, and the dropped cases with reason and command (the two `open` figures with both values); `docs/how-we-test.md` and `AGENTS.md` give the budget and the KPI list; the `justfile` comment no longer says "about 1 h". Raw `summary.md` opens with total time, waiting, launches not run, then the KPI table with its nine columns and the noise sentence.

## Claim 9: gates and CI (judged 9a8ca5e)

- `gh pr checks 778` at `9a8ca5e`: embed, security, static-windows, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope pass; `report` pending at the time of this note; real VS Code jobs skipped by scope; `static` fail.
- `static` log: `audit` stops on es-toolkit GHSA-mc5p-3gj7-h877, `ci-static: FAILED`. The CR changes no lock file; the bump is the open PR 779.
- Before first push at 9a8ca5e: `just check`: pass (Driver's note; `work/gates/check-r3-rerun.log` ends `check: passed`, `exit 0`; the changed files were last written before that run started). The first run `check-r3.log` failed in `unit`.
- `just preflight` and the long gate have no pass recorded at this head.

## Claim 10: the PR body claims nothing unproved (posted body at 9a8ca5e)

The posted body equals `work/pr-body.md` (one trailing newline aside). Its figures and statements have proof in claims 1 to 9 or in their sources: 1 h 37 min and 4 h 22 min (`docs/performance`, 2026-12-19 and 2026-12-20), more than 14 minutes for the session (10 min plus two rests of 130 s in `perfComplex.ts`), the 3 minute hang dump (`DUMP_TOTAL_TIMEOUT_MS` on Windows), the flaky test (`check-r3.log`, `work/coder/r3.md`), the review (the CR log: approved, committed as `9a8ca5e`). Unchecked boxes: "Verified", "CI green". No image; no visible change, so no screenshot is owed.

One omission against the specification: it asks the pull request for the start and end of both commands of each run; the body gives durations only.

Wording: Test plan: "" -> "Start and end (local time, 2026-12-23) at `1a162bd`: campaign 1 00:25:28-00:50:17, `just perf-kpi` 1 00:50:43-00:54:59; campaign 2 00:55:25-01:20:16, `just perf-kpi` 2 01:20:42-01:24:51. Each pair took under 30 min, compilation and waits included."
Wording: Test plan: "New or changed tests (they fail on the previous code)" -> "New or changed tests (16 of the 18 new or renamed ones fail on the previous code; the other 2 hold kept behaviour)"
Wording: Autonomous decisions: "(a test holds them)" -> "(tests hold the launches and journeys; the scenario and measure files have no diff)"
