# The performance campaign fits in 45 minutes with stable KPIs

## Goal

The owner, 2026-12-19: "Tu mettras une CR en P1 aussi pour donner un budget maximum de 45 minutes
pour les tests de performance, qui doivent se concentrer uniquement sur les cas les plus révélateurs,
qui permettent de sortir des KPI stables et impactants."

Today the owner blocks the machine for hours and gets many figures without knowing which can be
trusted. After this change, `just perf-campaign` and `just perf-kpi` together take 45 minutes at most
on the owner's Windows machine, and end with a short list of KPIs. Each KPI is:

- **impactful**: it moves when something the user feels changes;
- **stable**: a repeat run on the same commit gives the same figure within a stated margin.

## Decisions

From `02-answers.md`:

1. The CR runs in batch-16.
2. There was no grill: the intent is the owner's own words, in `intake/request.md`.

From `intake/request.md`:

3. The budget is 45 minutes, end to end, for `just perf-campaign` with `just perf-kpi`.
4. Only the most revealing cases stay. The output is a short KPI list, each with its limit.
5. A KPI is called stable only on the evidence of at least two campaigns.
6. Each dropped case is listed for the owner with its reason. Nothing is removed silently.
7. Figures are measured, never estimated; a figure from one run says "one run".
8. The campaign keeps using real VS Code windows, and is proven on Windows only.
9. `just ci-perf` keeps its meaning. A change of its limits is the owner's decision.

The request left the KPI list, the margin and the quiet-machine rule to a grill that did not take
place. They are questions Q1 to Q6 below, each with a recommendation. "(Q1)" in the text marks a part
that depends on an answer.

## What is known today

Source, unless said otherwise: `docs/performance/2026-12-19-performance-analysis.md` and
`docs/performance/2026-12-20-performance-analysis.md`, one run each.

### Where the time goes

| Run | Total | Waiting for a quiet machine | Measuring |
|---|---|---|---|
| `just perf-campaign`, 2026-12-19 | 1 h 37 min | 21 to 91 s per launch | not totalled |
| `just perf-campaign`, 2026-12-20 | 4 h 22 min | 3 h 00 min | 1 h 21 min for 16 launches |
| `just perf-kpi`, 2026-12-20 | 4 min 15 s | none | 4 min 15 s |

- The runner waits before every launch, 30 minutes at most, for three load readings in a row under
  20 %. On 2026-12-20 the owner's own programs held the load near 20 %: 11 of 16 launches still began
  at 20 % or more, and 3 of 16 at 25 % or more.
- Removing the waits is not enough: the measuring alone takes 1 h 21 min. Cases must go too.

### How stable the figures are

Medians in ms. The two campaigns measured different commits (CR-648 and CR-649 came between them), so
a difference can be noise or a product change.

| Figure | 500 kB, 12-19 to 12-20 | 2 MB, 12-19 to 12-20 | Limit |
|---|---|---|---|
| First readable content | 802 to 746.8 | 978 to 862.5 | 2000 |
| Complete preview | 2009 to 2183 | 8619 to 8388 | none |
| Wheel scroll | 10 to 19.7 | 22.7 to 22.6 | 100 |
| Selection to Comment button | 13.6 to 13.3 | 20 to 21.3 | 100 |
| Compose box | 113 to 59 | 487 to 227.2 | 100 |
| Comment Save | 369 to 333 | 2950 to 1739.5 | 500 |
| Edit-mode toggle | 91 to 93 | 345 to 310 | 100 |
| Edit-mode leave | 82 to 82 | 299 to 319 | 100 |
| Block open | 63 to 75.9 | 213 to 219.9 | 100 |
| Preview-editor keystroke | 17.9 to 17.9 | 31.8 to 35.5 | 100 |
| Block commit | 114 to 155.9 | 305 to 318.8 | 500 |
| Source-editor keystroke | 90 to 108.5 | 234 to 242.2 | 100 |
| First comment action | 515.7 (one run) | 2174.7 (one run) | 500 |

- The 2 MB editing figures repeat better than the 500 kB ones: block open, block commit and
  source-editor keystroke moved by 3 to 5 % at 2 MB, and by 20 to 37 % at 500 kB.
- The compose box and Save moved with a real product change, CR-649.
- The 2 MB variants mostly repeat the 2 MB mix. Save follows the number of threads: 688.7 ms
  (`diagrams`) and 851.4 ms (`nesting`), against 1739.5 ms (mix) and 1850.4 ms (`comments`).
- **Launches that agree do not prove a stable figure.** Two campaigns on the same commit
  (`dd673991`, 2026-12-12, 07:22 and 07:42 UTC, load mostly 2 to 5 %) gave these medians for the
  500 kB source-editor keystroke: 877, 880 and 865 ms, then 1124, 1122 and 1136 ms. The launches agree
  within 2 %; the campaigns differ by about 28 %. The cause is not known. (Raw reports in the ignored
  `out/` folder of a local worktree.)

## What changes

### 1. The default run (`test/integration/perfCampaign.ts`)

- With no argument, `just perf-campaign` runs only the cases that give the KPIs (Q1). It no longer
  starts the variants or the work session on its own (`journeysOver` no longer adds launches to the
  default run).
- Every case removed from the default run stays available by name through the existing `--document`
  and `--journey` arguments, `--journey session` included. No generator, journey or document is
  deleted, and the documents keep their pinned bytes.
- The way a kept figure is measured does not change (`test/integration/perfComplex.ts`,
  `test/probe/perfComplexMeasure.ts`), so new figures compare with those of 2026-12-19 and 2026-12-20.

### 2. The time budget (`test/integration/perfCampaign.ts`)

- The default run has a total budget that covers waits and launches (Q2). A new argument,
  `--budget-minutes <n>`, changes it. A value under 1 or not a number is refused with exit code 2, as
  for the other arguments.
- A run that names a document or a journey has no budget unless the argument is given.
- The remaining budget caps both the wait before a launch and the launch's own timeout
  (`STUDIO_LAUNCH_TIMEOUT_MS`).
- A launch is not started when the time left is shorter than the longest launch of the same document
  so far. It is recorded as not run, with the message
  `perf-campaign: <launch> not run, <n> min left of the <budget> min budget`.
- The reports are always written, also when the budget ends the run. `summary.md` starts with the
  total time, the time spent waiting and the launches not run.

### 3. The quiet machine (`test/integration/perfCampaign.ts`)

- The load is checked once at the start, and the console says at once whether the machine is quiet.
- The load threshold and the longest wait change as answered in Q3. `--max-wait-minutes` stays.
- A launch that begins at or above the threshold is marked `noisy` in `report.json` and `summary.md`,
  and so is each KPI that uses it.

### 4. The KPI list in the report (`test/integration/perfCampaignReport.ts`)

- One exported list defines the campaign's KPIs: document, figure, limit, repeat margin, and the
  commit and dates of the campaigns that set the margin. The runner, the report and the tests read
  this list.
- `summary.md` opens with a KPI table: KPI, median, limit, over the limit or not, lowest and highest
  launch median, repeat margin, samples, `noisy` or not.
- Under the table, one sentence says how to read it: a difference smaller than the margin is noise.
- The existing detailed tables stay below, for the figures that were measured.
- `report.json` gets the same data under `kpis`, with `schema` raised from 1 to 2.
- A KPI limit stays information: a figure over it never fails the command. A KPI with no sample is a
  measure failure (exit 1), as today.

### 5. Setting the margins

This is part of the CR, on the owner's machine, before the list is final:

1. Run the new default campaign twice on the same commit, plus `just perf-kpi` each time, with the
   machine left alone.
2. For each candidate KPI, compute the difference between the two campaign medians.
3. Keep the KPIs within the margin of Q4. A candidate outside it leaves the list and joins the
   dropped cases, with its two figures. The margin is not widened to keep it.
4. If fewer than five KPIs remain, stop and report to the Chief of Staff.

### 6. Documentation

- `CONTRIBUTING.md`, "Performance campaign": the new default run, the budget, the new argument, the
  quiet-machine rule, the KPI list with limits and margins, and the table of dropped cases (case,
  reason, command that still runs it). "about 1 h" is corrected.
- `docs/how-we-test.md` ("Performance campaign") and `AGENTS.md` ("Main targets"): the 45-minute
  budget and the KPI list, in one line each.
- `justfile`: the comment above `perf-campaign`, which also says "about 1 h".

## Out of scope

- Making the product faster. The findings on Save, the compose box and the first comment action
  belong to `perf-findings-after-campaign-2026-12-19`.
- The KPIs, limits and CI job of `just ci-perf`, and `test/shared/perfKpi.ts`.
- The length of a CR cycle (`normal-cr-in-40-minutes-to-green-ci`).
- Linux and macOS support for the campaign.
- The cause of the 28 % difference between the two campaigns of 2026-12-12.
- A new report in `docs/performance/`, and any change to the existing ones.
- Requirements: the campaign is a measurement tool and carries no okfreq marker.

## Evidence

### Unit tests, `test/build/perfCampaign.test.ts`

They use the existing stub of `CampaignIo`, whose clock the test controls, and fail on the code
before this CR:

- With no argument, the launches are exactly those of the KPI list. No variant or session starts,
  even with a figure over its limit.
- Long waits and slow launches never push the run past its budget: the launches that do not fit are
  recorded as not run, and both reports are written.
- The wait and the launch timeout never exceed the time left.
- `--budget-minutes` is applied, and a bad value is refused.
- A named variant, `references` and `--journey session` still run.
- A launch that begins above the threshold marks itself and its KPIs `noisy`.
- The KPI table shows the median, limit, launch range and margin, computed from known samples.
- A KPI without a sample gives exit 1; a KPI over its limit gives exit 0.
- Every KPI in the list names an existing document and figure, and has a margin.

`test/build/perfComplexDocument.test.ts` passes unchanged: the documents kept their bytes.

### Real runs, on the owner's Windows machine

- The two campaigns of section 5, on one commit. The pull request gives the SHA and, for each run,
  the start and end of both commands. Each pair of commands takes 45 minutes at most, compilation and
  waits included.
- The pull request shows both medians of every candidate KPI, their difference, and the KPIs kept.
- It also lists every dropped case with its reason, for the owner to accept before the merge.
- If the code of the runner or of the scenario changes after these runs, they are made again.

### Gates

- `just preflight` passes, and CI is green on the pull request.
- `git diff` shows no change to `test/shared/perfKpi.ts` or to the `ci-perf` recipe.

## Questions for the Chief of Staff

**Q1. Which KPIs stay?** Recommendation: eight figures, all on the 2 MB mix, three launches.

| KPI on 2 MB | Why it stays |
|---|---|
| First readable content | The first thing the user waits for |
| Complete preview | Shows the cost of diagrams; no limit today |
| Compose box | Over its limit; moved with CR-649 |
| Comment Save | Over its limit; moved with CR-649 |
| Block open | Over its limit; close between the campaigns |
| Block commit | Close between the campaigns |
| Source-editor keystroke | Over its limit; close between the campaigns |
| First comment action | Over 2 s; one run, so stability is still to be shown |

`just perf-kpi` adds its two on a 261 kB document: comment selection and comment creation. The cases
that would leave the default run:

| Dropped case | Reason |
|---|---|
| 500 kB mix | Its editing figures vary more; `just perf-kpi` covers a medium document |
| `diagrams`, `nesting`, `comments` | They mostly repeat the 2 MB mix |
| Wheel scroll, preview-editor keystroke | Far under their limit; no known product change moved them |
| Selection to Comment button | Same, and `just perf-kpi` measures it |
| Edit-mode toggle and leave | Few samples per launch; block open covers entering an edit |
| Reply, Resolve, Reopen, Delete | The first comment action is the slowest of the five |
| Work session (memory) | More than 14 minutes for one launch |

The `type` and `thread` journeys still produce some of these figures. They would stay in the detailed
tables, without being KPIs. The main loss is the memory figure: a leak would no longer show unless
someone runs `just perf-campaign --journey session`.

**Q2. How is the budget split, and what happens when it runs out?** Recommendation: 38 minutes for
`just perf-campaign`, which leaves 7 for `just perf-kpi` (4 min 15 s measured) and the compilations.
When time runs out, exit 0 if every KPI has at least one launch, and exit 1 otherwise.

**Q3. What counts as a quiet machine?** Recommendation: a load under 25 %, and a wait of 2 minutes at
most per launch, then start and mark the launch `noisy`. On 2026-12-20, 13 of 16 launches began under
25 %. The effect of a 20 to 25 % load on the figures is not measured; the two runs of section 5 test
it indirectly.

**Q4. What margin makes a KPI stable?** Recommendation: the two campaign medians differ by 15 % at
most. The 2026-12-20 report says that 10 to 20 % between two campaigns can be noise.

**Q5. When can the owner's machine be used?** Section 5 needs it for about 90 minutes, unlocked and
left alone, with no other CR running. Recommendation: hold the other slots of batch-16 for that time.

**Q6. Which CR goes first, this one or `perf-findings-after-campaign-2026-12-19`?** The request asked
the grill to merge or close that CR, and that was not done; both are in batch-16. Recommendation: keep
them separate and run this one first, so that the fixes are measured with the shorter campaign.
