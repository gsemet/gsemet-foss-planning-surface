# CR-662 investigation (before round 1, Q1-Q4 at their recommendations)
Smallest change: `test/integration/perfCampaign.ts` + `perfCampaignReport.ts` + `test/build/perfCampaign.test.ts` + 4 docs; measure code and documents untouched. Fits the budget: default run about 17-23 min of 38.
Question Q5: when can the owner's machine be held for the two real runs (about 1 h, unlocked, idle)? Needed before section 5, not before coding.
Question Q6: run before CR-663 (spec recommends yes)? 663 is also active in the batch.
Risk R1: a KPI check over all KPIs would fail every named run; check only the KPIs the run asked for.
Risk R2: a budget below one launch, or a fraction of ms, makes an invalid `STUDIO_LAUNCH_TIMEOUT_MS`.
Risk R3: a launch cut by the capped timeout is today a failure (exit 1); Q2 does not say.
Risk R4: the default journeys derive from the KPI list; a KPI dropped in section 5 can change what runs.
Risk R5: dropping scroll and select changes what precedes comment/type/live; figures not strictly the 12-20 context.
Risk R6: a full 40-character commit SHA in the KPI list can trip detect-secrets; store 8 characters.
Risk R7: the spec gives two openings for `summary.md` and no formula for "differ by 15 %".
Risk R8: stability is unproven for first readable content (13 % between 12-19 and 12-20) and first comment action (one run).

## Files and entry points

`test/integration/perfCampaign.ts`
- `parseCampaignArgs` (l.66): default `maxWaitMinutes` 30 -> 2; `--budget-minutes` in `NUMBERS` (least 1, not an integer flag); default budget 38 only when neither `--document` nor `--journey` is given.
- `runPerfCampaign` (l.134): "default run" = no document and no journey named. Documents default to those of the KPI list (2m), journeys to those of the list (open, comment, type, live, thread). Delete the variants loop (l.205-210) with `MIXED` and `ASKED_BY_NAME`. `withSession` = `journeys?.includes("session")` (l.179). `--journey x` with no `--document` then runs on 2m only (today both mixed documents).
- `launch` closure (l.151): skip when time left < longest launch of the same document; wait at most `min(maxWait, left - longest)`, check again after the wait; pass the capped timeout to `io.launch`; set `noisy` when `loadBefore >= 25`; record `notRun` with the spec's message.
- `CampaignIo.launch` (l.127): one more argument, the time left. `launchVsCode` (l.277) takes the minimum of it and of `STUDIO_LAUNCH_TIMEOUT_MS` or `launchTimeoutMs(run)`.
- `waitQuiet` (l.264): threshold 20 -> 25, one exported constant shared with `noisy`. One `io.load()` at the start with a console line.
- Header comment (l.1-14).

`test/integration/perfCampaignReport.ts` (533 lines, limit 1 500)
- New exported KPI list: document, journey, key, margin %, short commit, dates. Label and limit come from `METRICS` (no second copy).
- Pure function for the KPI rows: pooled median, per-launch medians (lowest, highest), samples, over, noisy. `pooledFigures` on one report at a time gives the launch medians.
- `CampaignReport` (l.406): `schema` 2, `kpis`, total and waited seconds, `notRun`, `noisy` per launch. `campaignMarkdown` (l.513): timing lines and KPI table after the header; `noisy` column in "Launches".
- `journeysOver` stays: `--profile` still uses it.
- Nothing else reads the campaign's `schema` or `report.json` (the site reads `perf/kpi.json`).

KPI keys: `open.firstContent`, `open.complete`, `comment.buttonToBox`, `comment.saveToHighlight`, `type.blockOpen`, `type.commitToRender`, `live.keyToPreview`, `thread.firstAction`.

`test/build/perfCampaign.test.ts`
- Rewrite l.94 (no-argument run) and l.124 (variants); trim the second half of l.178. Say why in the PR (constitution, section 3): the default plan changed on purpose.
- The stub needs a clock that `waitQuiet` and `launch` advance, a settable `load`, and the new `launch` argument.

Docs: `CONTRIBUTING.md` l.847-889 (30 min, 20 %, "about 1 h", default run, argument table, session rule, report content); `docs/how-we-test.md` l.62 and l.274-284; `AGENTS.md` l.93-95; `justfile` l.848-852 (comment only). No CHANGELOG line needed (neither feat nor fix), no requirement or log entry.

Unchanged: `perfComplex.ts`, `perfComplexMeasure.ts`, `perfComplexDocument.ts`, `test/shared/perfKpi.ts`, the `ci-perf` and `perf-kpi` recipes, `test_perf_workflows.py`.

## Time budget, from the 12-20 raw report

2 MB launches: 311, 324, 311 s. Three of them with at most 2 min of wait each: 17-23 min (dropping scroll and select saves seconds only). `just perf-kpi`: 4 min 15 s. Both compilations are outside the 38 minutes and must fit in about 2 min 45 s in the worst case. Two campaigns plus two `perf-kpi`: about 45-55 min, under the 90 of Q5.

## Risks

R1. "A KPI with no sample is exit 1" must apply to the KPIs whose document and journey the run asked for. `--document 500k --journey comment` or `--journey session` covers none and must stay exit 0. With the budget: a covered KPI with no launch is a failure; a `notRun` launch alone is not.

R2. `launchDeadlineMs` (`test/shared/hangWatchdog.ts` l.103) accepts only `^\d+$` above 0: `Math.floor` the time left and never start a launch with 0 or less. The wait loop can overrun its cap by up to 10 s (l.266): re-read the time left after it. The cap bounds the VS Code launch only, not the runner's own start.

R3. A launch killed by the capped timeout exits non-zero and leaves a partial report, whose samples are pooled. Recommended: keep it a failure (no new path). It needs a launch slower than every earlier one of its document, or a budget under one launch. State it in the docs.

R4. `live` and `thread` each carry one KPI. If section 5 drops a whole journey's KPIs, the derived default run loses that journey, and later journeys then run in another context: "made again" applies. Removing `thread` (last) affects no other figure. Editing only margin, commit and dates after the runs is data, not a run change; say so in the PR.

R5. Order is open, scroll, select, comment, type, live, thread. Scroll and select change no document, and Q1 drops them. Their effect on later timings (a page already scrolled through) is not measured. Section 5 compares the new run with itself, so margins stay valid; comparison with 12-19/12-20 is weaker.

R6. The stack can be restacked: the measured SHA in the list and the PR may then differ from the head's history. It stays the SHA that was measured. 8 characters stay under detect-secrets' hex entropy limit (inferred from its default 3.0, not run).

R7. Section 2 says `summary.md` starts with the times, section 4 that it opens with the KPI table: put title and commit, timing lines, then the table. Margin formula to state once and use in docs: `|a - b| / min(a, b)` (strictest).

R8. A candidate may fall out in section 5; under five kept means stop. Count the eight campaign candidates, not the two of `perf-kpi` (9.5 -> 9.55 and 108.4 -> 112.9 ms between 12-19 and 12-20; their limits stay in `perfKpi.ts`). The two campaigns of the same commit that differed by 28 % (500 kB keystroke) show that two close runs do not prove later stability.

## Questions for the user

Q5 and Q6 above. The dropped-case table and the loss of the memory figure are for the owner to accept in the PR.

## Evidence plan

Kind of change: measurement tooling (test code and docs). Nothing visible in the product: the PR's Impacts says "No visual change" and gives the text evidence below. No screenshot.

| What | Before | After |
|---|---|---|
| Default launch list | base: 6 mixed launches, variants, session (existing test l.94, l.124) | new tests: `2m-1..3` only; new tests fail on the base |
| Duration | archived 12-20 report: 16 launches, 4 h 22 min (do not re-run it) | two real pairs `just perf-campaign` + `just perf-kpi`, start and end of each command, on one SHA |
| Output | archived 12-20 `summary.md` head | head of each new `summary.md` with the KPI table; both medians, difference, kept or dropped per candidate; the two `perf-kpi` values |
| Budget on a real window | no such argument | one short run `just perf-campaign --budget-minutes 8` (one launch, the others "not run", reports written, exit 0). The stub cannot test `launchVsCode` or the real wait |
| Bad value | - | `--budget-minutes 0` exits 2 (real CLI) |
| Kept unchanged | - | empty `git diff origin/main -- test/shared/perfKpi.ts test/integration/perfComplex.ts test/probe`; justfile diff is the comment only; `perfComplexDocument.test.ts` passes unchanged |

Environment: the owner's Windows machine, unlocked and idle, after `just dev`; time `perf-kpi` with `date` around it (it records no duration). Copy `summary.md`, `report.json`, `kpi.md` to the CR folder; raw launch logs can hold home paths, keep them out. Runner or scenario code changed after the runs means new runs.

Cannot be shown: Linux and macOS; that margins hold on later commits or another machine; the effect of 20-25 % load; the `noisy` marking on a loaded machine (unit test only, unless a real launch happens to be noisy); leak detection, which leaves the default run.
