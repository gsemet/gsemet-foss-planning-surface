# Real-window performance KPI job with maximums in heavy CI

## Goal

The owner wants performance measured in a real VS Code window on a complex rendering case, given as
KPI scores, with requirements that set the maximum each score must meet (`intake/request.md`,
`02-answers.md`).

First scope: the generated document of issue 547
(https://github.com/gsemet/markdown-okf-schema-studio/issues/547), two paths: text selection and
comment creation. Each score is a median time in milliseconds and its ratio to the maximum (1 or
less means met). The campaign runs in a heavy CI job, `perf`, where a median over its maximum turns
the job red and so blocks a release. `just preflight` on Linux and macOS runs the same campaign to
compare, without failing on a maximum.

Scope, as the update of 2026-12-06 sets it: the CI part only. This CR ends at the KPI job, the
maximums, their requirements and the score files the site reads (`out/reports/perf/kpi.json`,
`kpi.md`). The local command (`just perf-kpi`, Windows included) is the CR `perf-kpi-local-command`,
which depends on this one. The page of the scores on the GitHub Pages site is `519-perf-kpi-pages`,
stacked above this one.

Written against main 8d44f0bf.

## What this CR builds on (main 8d44f0bf)

CR-516 and CR-517 are merged. What exists:

- `test/integration/perf547.ts`, `scenarioPerf547`: the real-window scenario `perf-547`
  (`STUDIO_REAL_INPUT_SCENARIO=perf-547`, listed in `test/integration/realInput/run.ts`). One trusted
  launch opens the generated document of `test/probe/perf547Document.ts` (22 tables, 11 images,
  9 comment threads) and writes `out/reports/probe/perf-547.json` (`PERF547_REPORT` of
  `test/reportPaths.ts`). Under `interactions`, the report holds every sample and the median of
  `selectionRelease` (14 samples per launch: from the mouse release that ends a selection to the
  frame after the Comment button is shown) and `commentCreate` (9 samples per launch: from the click
  on Save to the frame after the new highlight is drawn and the box is gone). Its other series are
  not KPIs here (`authorWait`, the longest tasks, the restyled elements).
- `test/probe/perf547Measure.ts`: the measure, and `median(samples)` (odd count: the middle; even:
  the mean of the two middle values; rounded to two decimals).
- `test/probe/perf547ThreadIndex.ts`: a Node step that adds `threadIndex` to a report file (its
  first argument, `PERF547_REPORT` by default).
- `justfile`, `ci-perf-547`: one launch through
  `STUDIO_REAL_INPUT_SCENARIO=perf-547 npm run test:integration -- --trusted-only`, then the thread
  index step. It sets no limit. Through `runIntegration` (`test/integration/run-tests.ts`), that
  launch rewrites `out/reports/e2e/integration-manifest.json`.
- `.github/workflows/ci.yml`: the `workflow_dispatch` input `perf_547` and the on-demand job
  `perf-547` (job 5 minutes, measure step 4, artifact `perf-547-attempt-<n>`), in no `needs`.
- Places that name that job: `.agents/guidelines/ci.guidelines.md` rule 13, `docs/how-we-test.md`
  "Repro tools and probes", `CONTRIBUTING.md` "Preview performance probe",
  `test/build/test_workflows.py`
  (`test_the_perf_547_job_runs_only_on_demand_and_uploads_its_report_whatever_happens`, and the
  `ci-perf-547` row of the locked-screen test), and the known issue of
  `SwRS-MDOKFSTUDIO-REVIEW-223`.
- No requirement sets a time limit. `SwRS-MDOKFSTUDIO-CORE-076` lists `integration`, `acceptance`
  and `stress` as the heavy jobs a version change needs.

This CR never repeats the measure. It runs the scenario three times, scores the pooled samples,
checks them against the maximums and runs all this in CI. It replaces `perf-547` and `ci-perf-547`
(answer 7).

## Decisions (from `02-answers.md`)

1. Answers 1 and 2, then items 13 to 18: the batch history. The CR was planned for batch-09 with the
   fix of issue 547, then left it for the backlog P1 (close-Q1, item 18). It is now in `3-ready`,
   rewritten under the owner's word of 2026-12-06 (plan waves 0 to 4 approved, stack mode).
2. Where it runs (answer 3, "C. Les deux"): in GitHub CI, which carries the maximums, and locally to
   compare. The local part left in this CR is `just preflight` (decision 8) and `just ci-perf
   compare` (CI rule 2: every `ci-*` target runs locally). The local command and Windows are the CR
   `perf-kpi-local-command` (update of 2026-12-06; decision 15).
3. A maximum exceeded (answer 4, "A. Job rouge"): requirements with a maximum and a wide margin.
   Exceeding a maximum fails the heavy job, so it blocks a release. The margin is about twice the
   median measured after the fix (CR-516 and CR-517 are both on main, so any head of this CR is
   "after the fix").
4. First cases (answer 5, "B. Ticket 547 seul"): selection and comment creation on the issue 547
   document only; other cases later.
5. Score form (answer 6, "A. ms et ratio"): the median time and the ratio measured / maximum; 1 or
   less means met.
6. The site shows the latest run only, with no history (said in the text before the questions, with
   no objection). The site itself is `519-perf-kpi-pages` (answer 9, "A. Deux CR").
7. CR-516's job and command (answer 7, "A. Les remplacer"): this CR removes `perf-547`, its input
   `perf_547` and `ci-perf-547`. `perf` and `ci-perf` are the only entries. A one-off measure is
   then a heavy dispatch.
8. `just preflight` on Linux and macOS (answer 8, "A. Comparer"): it runs the campaign and shows the
   differences without failing on a maximum. Only CI enforces the maximums.
9. Windows (answers 10 and 11): moved out of this CR to `perf-kpi-local-command` by the update of
   2026-12-06. `just preflight` on Windows still runs the static and security stages only.
10. The perf launches leave the integration stage's report alone (critic, second pass; applied with
    no owner decision at stake).
11. Calibration (item 12, replaced by the update of 2026-12-06, then by the Chief of Staff's answer
    3 of 2026-12-06): the maximums come from at least three calibration runs of the `perf` job on
    the CI runner. To keep the cost down, each is a dispatch through a temporary input that runs
    `perf` alone, removed before merge, not a full heavy run. The final proof is one full heavy run
    at the final head. The specification states the margin and how a release is protected from a
    noisy red (see "Calibration of the maximums" and "A noisy red on a release push"). Item 12's
    "three `perf_547` dispatches" and item 13's "no heavy run at its head" applied to the night of
    2026-11-27 and are replaced.
12. Local tests (local-Q1, item 15, "A"): no visual tests on the owner's PC (CI runs them). The Coder
    runs `just check` once per round and the reviewer does not run it again; targeted tests while
    working; `just preflight` once at the final head.
13. The job does not depend on the integration job's layout, and the files it shares with the CI
    stack ahead of it are named (update of 2026-12-06; see "Files shared with the CI stack").
14. Round budget: 4 rounds (update of 2026-12-06; see "Round budget").
15. The local command (the Chief of Staff's answer 1 of 2026-12-06): all of `just perf-kpi`, on every
    system, moves to `perf-kpi-local-command`. This CR keeps `just ci-perf compare` and its run in
    `just preflight` on Linux and macOS.
16. The headroom stop (the Chief of Staff's answer 2 of 2026-12-06): the work stops when the headroom
    over the slowest calibration run is below 1.2 (see "Round budget"). The rule is this
    specification's proposal, not the owner's; the Chief of Staff kept it.

Repetition: the owner asked for real-window analysis run "2 ou 3 fois pour avoir un peu de
stabilité" (perf547-Q1). The campaign makes three window launches per run.

## What changes

### KPI definitions, scores and calibration: `test/shared/perfKpi.ts` (new)

- `PERF_KPIS` holds one entry per KPI, in this order:
  - `comment-selection`, "Text selection on the issue 547 document": the `selectionRelease` samples
    of the scenario report.
  - `comment-create`, "Comment creation on the issue 547 document": the `commentCreate` samples.
  Each entry holds `id`, `title`, `series` (the key under `interactions`), `requirement`
  (`<the new REVIEW SwRS>#S1`, `#S2`) and `maximumMs`: a number, or `null` only on the calibration
  commits (see "Calibration of the maximums"). The run ids that gave each number are in a comment
  next to it.
- Pure functions, no I/O. `median` is the one of `test/probe/perf547Measure.ts`, imported, not
  written again:
  - `scoreKpi(kpi, samples)` gives `{ id, title, requirement, samples, medianMs, maximumMs, ratio,
    met }`. `ratio = medianMs / maximumMs`, rounded to two decimals; `met` is true when `medianMs <=
    maximumMs`. With `maximumMs` null, `ratio` is null and `met` is false. No samples is an error
    that names the KPI, never a score of 0.
  - `calibrateKpi(kpi, runs)`, where `runs` holds the pooled samples of each calibration run. It
    gives the median of each run, the pooled median of all runs, the proposed maximum (twice the
    pooled median, rounded up to the next 10 ms), the margin (proposed maximum / pooled median) and
    the headroom over the slowest run (proposed maximum / the largest run median), each rounded to
    two decimals. Fewer than three runs is an error that says three are needed.

### Campaign script: `test/integration/perfKpiCampaign.ts` (new, compiled to `out/test/integration/perfKpiCampaign.js`)

- Default mode: reads `out/reports/perf/runs/run-<k>.json` (k = 1, 2, 3), pools the samples of each
  KPI's series over the three launches (never the reports' own medians) and scores them with
  `scoreKpi`.
- In both modes, before any verdict, it writes `out/reports/perf/kpi.json`:
  `{ "schema": 1, "commit": <full sha of HEAD>, "runId": <STUDIO_E2E_RUN_ID, or "local">,
  "startedAt", "machine": { "os": process.platform, "cpuModel", "cpus" }, "launches": 3, "kpis":
  [<one score per KPI, in PERF_KPIS order>] }`, and `out/reports/perf/kpi.md`, the same table in
  Markdown. These two files are the contract `519-perf-kpi-pages` reads. Its specification expects
  this shape and the artifact named below.
- Prints one line per KPI: `<id>: median <m> ms, maximum <M> ms, ratio <r> (<met|OVER>) [<n>
  samples]`; with no maximum: `<id>: median <m> ms, no maximum yet [<n> samples]`.
- `--enforce` (CI): exit 1 when a KPI is over its maximum or has none, with the last line
  `perf KPI: FAILED, <id> <m> ms > <M> ms` (each failing KPI, comma-separated; a KPI with no maximum
  reads `<id> has no maximum`). Otherwise the last line is `perf KPI: all <n> KPIs within their
  maximums`.
- Without `--enforce` (compare): exit 0 whatever the ratios. An over KPI is marked `OVER (CI
  maximum)`, and the last line is `perf KPI: compared on this machine, the maximums hold for the CI
  runner`.
- In either mode, a missing run report or a KPI with no sample exits 1 and names the launch or the
  KPI.
- `calibrate <kpi.json> <kpi.json> <kpi.json> [...]`: reads the `samples` of each KPI from the
  `kpi.json` of each calibration run (at least three) and prints, per KPI, the run medians, the
  pooled median, the proposed maximum, the margin and the headroom (`calibrateKpi`). It writes
  nothing.
- Carries `@tests_req <the new REVIEW SwRS>#S1` at the comparison of `comment-selection` and `#S2`
  at that of `comment-create`.

### Justfile

- `ci-perf MODE="enforce": (_require-unlocked-screen "ci-perf")` (new): the CI job's target, under
  a comment that names the job, the report folder and the two modes. `MODE` is `enforce` (the
  default, what CI runs) or `compare`. Any other value stops at once with `ci-perf: MODE must be
  enforce or compare, got "<value>"`, exit 2. The target removes `out/reports/perf/`, compiles and
  bundles once (`{{ npm }} run compile && {{ npm }} run bundle`), then runs three launches, each
  `node out/test/integration/run-tests.js --perf-only --launch <k>` (k = 1, 2, 3; see "The perf
  launches leave the integration stage's report alone"). It copies each launch's
  `out/reports/probe/perf-547.json` to `out/reports/perf/runs/run-<k>.json`. It then runs `node
  out/test/probe/perf547ThreadIndex.js out/reports/perf/runs/run-1.json` (the thread index CR-516's
  job measured, kept; not a KPI) and `node out/test/integration/perfKpiCampaign.js`, with `--enforce`
  in `enforce` mode only. The last line is `ci-perf: passed`, `ci-perf: passed (compared, maximums
  not enforced)` in `compare` mode, or `ci-perf: FAILED` (CI rule 8). A launch that fails stops the
  target red; there is no retry (rule 9).
- On a locked screen it stops with exit code 3 before anything, like `ci-integration`
  (`_require-unlocked-screen`; `STUDIO_SCREEN_LOCKED=1` forces it on every OS), and its message
  points to `gh workflow run ci.yml --ref <branch> -f heavy=true`.
- `preflight`, on Linux and macOS: runs `just ci-perf compare` after `just ci-acceptance` and
  before `ci-report`, counted in the failures (a failed launch or measure, never a maximum; its exit
  3 counts as a failure, as `ci-integration`'s does). Its exit 3 does not join the `locked` list that
  skips `ci-report` and `ci-gallery`, since neither reads the perf run in this CR; preflight then
  prints `ci-perf: skipped, the screen is locked`. On Windows the skip line becomes `preflight:
  visual, viewer-graph, integration, acceptance, perf, report and gallery stages skipped on Windows;
  CI runs them`.
- `ci-perf-547` is removed (answer 7). The scenario stays and still runs by hand with
  `STUDIO_REAL_INPUT_SCENARIO=perf-547 npm run test:integration -- --trusted-only`, which writes the
  integration manifest, as every scenario run by hand does.
- `ci-perf` has no Windows branch, like the other real-window `ci-*` targets. What fails there today
  is the subject of `perf-kpi-local-command`.
- No `perf-kpi` target in this CR (decision 15).

### The perf launches leave the integration stage's report alone

Through `runIntegration`, a scenario launch rewrites `out/reports/e2e/integration-manifest.json`,
which `scripts/e2e-campaign.mjs report` (called by `ci-report`) reads as the integration stage. It
also writes its heartbeat, hang dumps (`HANG_DUMP_ROOT` of `test/shared/hangDump.ts`) and captures
(`E2E_SCREENSHOT_ROOT`) under `out/reports/e2e/`. In preflight, three perf launches would replace the
report that `ci-report` then judges. The change:

- `test/shared/runnerArgs.ts`: a mode `--perf-only --launch <k>` gives `{ mode: "perf", launch: k }`,
  `k` an integer from 1 to 3. These are refused, with a line that names the reason, before any
  manifest is written and any VS Code starts: a missing or other `--launch`, `--launch` given twice
  or as `--launch=<k>`, `--perf-only` with a scope flag, `--part`, `--acceptance-only` or `--group`,
  and a `STUDIO_REAL_INPUT_SCENARIO` set to anything but `perf-547` (unset is accepted).
- `test/integration/run-tests.ts`: in that mode it makes the one trusted launch of the scenario
  (`runScenario("trusted-suite.js", false, trustedLaunch(undefined))`, with
  `STUDIO_REAL_INPUT_SCENARIO=perf-547` set for the launch). It never calls `runIntegration` or
  `integrationLaunches`, so it does not read `--part` or the part lists of
  `test/shared/trustedParts.ts`. It writes no `integration-manifest.json`. Its record is
  `out/reports/perf/runs/launch-<k>/launch-manifest.json` (`status` running, then passed or failed,
  `launch`, `command`, `instanceId`, `revision`, `dirty`, `startedAt`, `completedAt`). A failed
  launch exits 1.
- `test/reportPaths.ts`: with `STUDIO_PERF_LAUNCH=<k>` set, `E2E_REPORT_ROOT` is
  `out/reports/perf/runs/launch-<k>/` instead of `out/reports/e2e/`. `E2E_SCREENSHOT_ROOT`,
  `HANG_DUMP_ROOT` and the default root of `heartbeatFileFor` (`test/shared/hangWatchdog.ts`) follow
  it, in the launcher and in the extension host. The perf mode sets `STUDIO_PERF_LAUNCH` in its own
  process before these modules load (a re-exec or a dynamic import, the implementer's choice, proved
  by the test below) and passes it in `extensionTestsEnv`. Unset, every path is as today.
  `PERF547_REPORT` is unchanged.
- `ci-perf` does not call `node scripts/e2e-campaign.mjs begin`: it writes no `campaign-*.json` and
  invalidates no stage manifest. `ci-report` and `ci-gallery` read nothing under
  `out/reports/probe/` or `out/reports/perf/` in this CR.
- Result: after `ci-perf` (either mode, a locked screen included), `out/reports/e2e/`,
  `out/reports/acceptance/` and `out/reports/visual/` are what they were, file for file.

### CI workflow: `.github/workflows/ci.yml`

- New heavy job `perf`, built like the other real VS Code jobs (CI rules 1, 3, 11, 13), and written
  so that it does not depend on the layout of `integration`:
  - `needs: release-check` only, and its own copy of the heavy `if`: `${{ !cancelled() &&
    ((github.event_name == 'workflow_dispatch' && inputs.heavy) || needs.release-check.result ==
    'success') }}` (every push to `main`, a dispatch with `heavy`, never a pull request). No
    `needs: integration`, no matrix, no `--part`, no read of `integration`'s outputs or artifacts.
    On the calibration commits only, the `if` also accepts the temporary input (see "Calibration of
    the maximums").
  - `runs-on: ubuntu-latest`, `permissions: contents: read`, output `artifact:
    e2e-perf-attempt-${{ github.run_attempt }}`.
  - Steps: checkout with LFS, LFS pull and fsck, Node, uv, just (the same pinned actions as the other
    jobs), `just dev-ci`, then `xvfb-run --auto-servernum -s "-screen 0 2600x1440x24" just ci-perf`
    with its own `timeout-minutes` and `STUDIO_VIEWPORT_GUARD: strict`, then `just ci-hang-dump` and
    the upload of `out/reports/` as `e2e-perf-attempt-${{ github.run_attempt }}`, both
    `if: always()`.
  - Timeouts (rule 11): at first, job 15 and step 12 (CR-516's single launch took under 2 minutes of
    step and 2 min 20 s of job; here there are three launches and one build). They are then set to
    about twice the healthy durations of the calibration runs, the step below the job, never above
    30 and 20. The comment above the step names the run ids they come from.
- `tag-release`: `needs` gains `perf`. On a version change, the refusal step and the tag step require
  `needs.perf.result == 'success'`, like `stress`. The "Release not tagged" summary and the
  `::error::` line list `perf: $PERF`.
- `checks` is unchanged: `perf` is not one of its needs (rule 13). So a red `perf` on a push without
  a version change is a red job that does not fail `checks`. On a version change it blocks the tag
  (decision 3).
- The `heavy` input's description names the perf job.
- Removed (answer 7): the input `perf_547`, the job `perf-547` and its comment.
- `report`, `gallery`, `pages`, `reports_from_caller` and `scripts/select_e2e_run.py` are not
  touched: bringing the perf report into `studio-reports` and the site is `519-perf-kpi-pages`.

### Calibration of the maximums

- Temporary input, for the calibration commits only (decision 11): a `workflow_dispatch` boolean
  `perf_calibrate`, description "Temporary, removed before merge: run the perf job alone to
  calibrate its maximums", default false. The `perf` job's `if` becomes `${{ !cancelled() &&
  ((github.event_name == 'workflow_dispatch' && (inputs.heavy || inputs.perf_calibrate)) ||
  needs.release-check.result == 'success') }}`. No other job reads the input, so a dispatch with
  `perf_calibrate=true` and `heavy=false` runs the pull-request-weight jobs and `perf`, and no
  integration, acceptance, stress or gallery. The input takes the place `perf_547` leaves (one input
  out, one in, then out).
- On a commit of the branch where the job, the scripts, the requirements and the temporary input are
  in place and both `maximumMs` are `null`: at least three dispatches, `gh workflow run ci.yml --ref
  <branch> -f perf_calibrate=true`, on the CI runner (`ubuntu-latest`, virtual screen). In each,
  `perf` is red with `perf KPI: FAILED, comment-selection has no maximum, comment-create has no
  maximum`, and its artifact holds `perf/kpi.json` with the pooled samples of three launches. A run
  whose `perf` job fails for another reason (a launch, a measure) does not count.
- `node out/test/integration/perfKpiCampaign.js calibrate` on the three (or more) downloaded
  `kpi.json` gives each maximum: twice the pooled median of all calibration samples (at least
  3 runs x 3 launches: 126 `selectionRelease` and 81 `commentCreate` samples), rounded up to the next
  10 ms. That is the margin answer 4 asks for: a factor of 2 over the median after the fix.
- Stated with the maximum, in the comment of `PERF_KPIS`, in the new SwRS's rationale and in the
  PR's test plan: the run ids, each run's median, the pooled median, the maximum, the margin, the
  headroom over the slowest calibration run, and the CPU model of each run (`machine.cpuModel`).
- The same calibration runs give the job's healthy duration, which sets the two timeouts.
- The commit that writes the maximums also removes `perf_calibrate` and its term in `perf`'s `if`;
  the `if` is then the heavy one quoted above. The final proof is one full heavy dispatch at the
  final head (see "Evidence"), which runs `perf` with the integration, acceptance and stress jobs,
  as a release push does.
- To change a maximum later: the same procedure (the temporary input on a branch, three runs,
  `calibrate`, the input removed), with `PERF_KPIS` and the SwRS's numbers changed in the same PR
  (`CONTRIBUTING.md`, "Performance KPIs").

### A noisy red on a release push

Hosted runners vary from run to run. What keeps a noisy red from blocking a release, without a
retry (rule 9):

- A KPI fails only on the median of all samples of three launches (42 selections and 27 creations
  per run), so one slow launch or a few slow samples do not move it far.
- The maximum is twice the median of at least three calibration runs, and its headroom over the
  slowest of them is stated, so the spread seen across runners is known when the number is set. A
  headroom below 1.2 stops the work before merge (decision 16, "Round budget").
- `perf` runs on every push to `main`, so a drift or a noisy runner shows on the merge that causes
  it, before any version commit. The version commit is made only after a green heavy run of `main`
  HEAD or of the top branch (CI rule 14, `.agents/guidelines/release-process.guidelines.md`), and
  that heavy run now includes `perf`.
- On the version push itself, a red `perf` is recovered like a red `stress` or `integration`: "Re-run
  failed jobs" of the same run (the recovery section of the CI guidelines) re-runs `perf`, then
  `tag-release`, which tags when it is green. That is a manual re-run, read in its `kpi.json`, not an
  automatic retry.
- Red again: it is a regression to fix, or a maximum to recalibrate (above) in a PR; then a new
  version is released, as the recovery section says for a real bug.
- `kpi.json` names the runner's CPU, so a red on a slower runner model shows as such.

### Requirements (okfreq)

Created with `okfreq new ... --lifecycle proposed` (IDs from okfreq, never by hand), then
`just requirements-update` and a dated entry in `requirements/tiers/log.md`.

- New SwRS in scope `review-annotations`, derived from `StRS-MDOKFSTUDIO-REVIEW-003` (approved; its
  authored text does not change). Title: "Selection and comment creation on a large document stay
  under their maximums". Scenarios:
  - `S1 (nominal): Text selection` - GIVEN the generated issue 547 document
    (`test/probe/perf547Document.ts`) in the preview of a real VS Code window on the CI runner
    (`ubuntu-latest`, virtual screen) - WHEN text selections end by a mouse release, over three
    window launches - THEN the median time from the release to the Comment button shown is at most
    `<maximumMs of comment-selection>` ms.
  - `S2 (nominal): Comment creation` - the same GIVEN - WHEN new comments are saved, over three
    window launches - THEN the median time from the click on Save to the new highlight drawn is at
    most `<maximumMs of comment-create>` ms.
  `verification_method: test`; criteria: `just ci-perf` in the `perf` job. Rationale: the calibration
  figures (run ids, run medians, pooled median, maximum, margin, headroom); a machine other than the
  CI runner compares, it does not judge. `@implements_req` sits at the code of the two paths at the
  head under test: the selection handling of `src/page/modules/commentCompose.ts` (the `released`
  handler and the Comment button it shows) and `handleCreate` of `src/session/features/comments.ts`.
- `SwRS-MDOKFSTUDIO-CORE-076` (proposed): the normative text names `perf` among the heavy jobs every
  push to main runs and a version change needs. New scenario `S13 (boundary): The performance KPI
  job`: it runs where the other heavy jobs run, never on a pull request; a red `perf` on a version
  change makes `tag-release` refuse and list it; it does not fail `checks`; its artifact name ends
  with the attempt. S1, S4, S5 and S10 name `perf` where they list the heavy jobs.
- `SwRS-MDOKFSTUDIO-REVIEW-223` (proposed), known issue: "the manual CI job `perf-547` measures that
  time and asserts no threshold" becomes a pointer to the `perf` job and the new SwRS, which set a
  maximum on the time.
- No approved requirement's authored text changes, so no owner agreement is needed (project
  guidelines, "Approved requirements").

### Guidelines and docs

- `.agents/guidelines/ci.guidelines.md`: rule 7 (preflight runs `ci-perf` in `compare` mode, the one
  `ci-*` target it runs with another argument than CI, since the maximums hold for the CI runner
  only); rule 11 (the `perf` job and step timeouts, from the calibration runs); rule 13 (`perf` is a
  real VS Code job, run on every push to `main` and on a heavy dispatch, not part of `checks`; the
  `perf-547` paragraph removed); rule 14 (`tag-release` needs `checks` and the four heavy jobs;
  "Release not tagged" lists `perf`); the recovery section (`perf` among the jobs "Re-run failed
  jobs" re-runs, its `artifact` output, and the noisy-red path above). The temporary input is not
  named in the guidelines.
- `CONTRIBUTING.md`: "Preview performance probe" keeps the description of the scenario and replaces
  `just ci-perf-547` and the `perf_547` dispatch with a short "Performance KPIs" part: what is
  measured; the score (median, ratio to the maximum); `just ci-perf` (CI, enforces) and `just ci-perf
  compare` (preflight on Linux and macOS); `out/reports/perf/`; that a one-off measure on a branch is
  a heavy dispatch; and the calibration procedure for a maximum, with its temporary input.
- `AGENTS.md`, "Main targets": `just ci-perf [MODE]` (job `perf`) in the CI job list.
- `docs/how-we-test.md` (rule 16; `test/site/howWeTest.test.ts` fails while a job of `ci.yml` is not
  named there):
  - a row "Performance KPIs" in the table (`just ci-perf [MODE]`; `perf`, push to `main`, heavy
    dispatch; proves a SwRS scenario; `@tests_req <SwRS-ID>#S<n>`);
  - a section "Performance KPIs" under "The test levels": what it runs, `test/shared/perfKpi.ts` and
    `test/integration/perfKpiCampaign.ts`, when it runs, that a red blocks a version change, its
    marker;
  - "The levels at a glance" naming it in the real VS Code lane;
  - the `perf-547` sentences removed from "Repro tools and probes".
  `images/how-we-test/test-levels.svg` gains the level in the real VS Code lane, with its
  `@tests_req` arrow and its sentence in the `<desc>`.
- Docstrings that name `ci-perf-547`: `test/integration/perf547.ts`,
  `test/probe/perf547ThreadIndex.ts`, the `PERF547_REPORT` comment of `test/reportPaths.ts`.
- `.agents/glossary/common.md`: **KPI score** (a median time in ms of one measured path and its
  ratio to its maximum, `scoreKpi` of `test/shared/perfKpi.ts`) and **Performance maximum** (the time
  a KPI's median must not pass on the CI runner, set by a SwRS and `PERF_KPIS`).

## Files shared with the CI stack

The CRs `ci-concurrency-pr`, then `visual-four-parts` and `integration-three-parts`, change the same
files. Whichever lands first, the other rebases; nothing in this CR reads what they change:

- `.github/workflows/ci.yml`: a new job, `tag-release`'s gates, and the inputs block (`perf_547`
  out; `perf_calibrate` in, then out). No change to `visual`, `visual-2`, `integration`, `stress`,
  `report` or `checks`. A PR concurrency group does not touch `perf`, which never runs on a pull
  request.
- `justfile`: `ci-perf` (new), `ci-perf-547` (removed), `preflight` (one stage and the Windows skip
  line).
- `test/shared/runnerArgs.ts` and `test/integration/run-tests.ts` (also changed by
  `integration-three-parts` for a third part): the perf mode is its own branch and does not read
  `--part`, `integrationLaunches` or `TRUSTED_PART_STEPS`. It uses `trustedLaunch(undefined)` of
  `test/shared/trustedParts.ts`, the single scenario launch, which the parts do not change.
- `test/build/test_workflows.py`, `test/build/runnerArgs.test.ts`.
- `.agents/guidelines/ci.guidelines.md` (rules 7, 11, 13, 14, recovery), `docs/how-we-test.md` and
  `images/how-we-test/test-levels.svg`, `AGENTS.md`, `CONTRIBUTING.md`.
- `requirements/tiers/swrs/rendering-core/SwRS-MDOKFSTUDIO-CORE-076.md` (S12 is the parts' scenario;
  this CR adds S13) and `requirements/tiers/log.md`.

## Out of scope

- The local command (`just perf-kpi`, on every system) and Windows: `perf-kpi-local-command`.
- The site page, bringing the perf report into `studio-reports`, `report`, `pages`,
  `scripts/select_e2e_run.py`: `519-perf-kpi-pages`.
- Other rendering cases, documents or paths (decision 4); a history of scores (decision 6); a mark
  out of 100 (decision 5); counts in place of times, a CPU calibration or a dedicated machine.
- A permanent dispatch input that runs `perf` alone: `perf_calibrate` lives on the calibration
  commits only.
- The fix of issue 547, its measure and generator (CR-516, CR-517, merged).
- `npm run probe`, `test/probe/previewProbe.ts`, `test/integration/performanceProbe.ts`: unchanged.
- A claim of conformance to a standard. No "ISO 28149" was found; the likely meaning, ISO/IEC/IEEE
  29148:2018, with ISO/IEC 25010:2023 and ISO/IEC 25023:2016, was answered in chat, and no mention
  was asked for.

## Evidence

- Unit (`just check`, so also on Windows in `static-windows`):
  - `test/build/perfKpi.test.ts`: `scoreKpi` at the maximum (met, ratio 1.00), 1 ms over (not met),
    with a null maximum (ratio null, not met), with no sample (an error naming the KPI);
    `calibrateKpi` on three prepared runs (run medians, pooled median, maximum rounded up to 10 ms,
    margin, headroom) and its refusal of two runs. The shipped `PERF_KPIS` has the two ids in order
    and a number for each `maximumMs`, and those numbers equal the ones in S1 and S2 of the new SwRS,
    read from `test/shared/perfKpi.ts` and the SwRS file at the head under test. (On the calibration
    commits, with null maximums, this check is red by design; it is green from the commit that
    writes the maximums.)
  - The campaign script, on prepared run reports in a temporary folder. Prepared texts are used only
    for the cases the shipped files cannot hold (a KPI over, a null maximum, a missing run, a run
    without samples): `--enforce` exits 1 with the FAILED line naming each KPI; without it, exit 0
    with `OVER (CI maximum)`; a missing run exits 1 in both; `kpi.json` and `kpi.md` are written
    before the verdict; `calibrate` on three `kpi.json` prints the proposed maximums. Paired with the
    shipped-file check above.
  - `test/build/runnerArgs.test.ts`: `--perf-only --launch 2` gives `{ mode: "perf", launch: 2 }`.
    `--launch 0`, `4`, `x`, missing, twice or `--launch=2`, `--perf-only` with `--trusted-only`,
    `--part 1`, `--acceptance-only` or `--group`, and `STUDIO_REAL_INPUT_SCENARIO=probe` are refused
    with their line.
  - `test/build/reportPaths.test.ts` (new): in a child Node process with `STUDIO_PERF_LAUNCH=2`,
    `E2E_REPORT_ROOT`, `E2E_SCREENSHOT_ROOT`, `HANG_DUMP_ROOT` and `heartbeatFileFor(...)` are under
    `out/reports/perf/runs/launch-2/`; without it, under `out/reports/e2e/`.
  - The perf mode of `run-tests.ts`, with the VS Code launch replaced by a stub (a seam added for
    it): in a temporary `out/reports/` holding `e2e/integration-manifest.json` and
    `e2e/campaign-integration.json`, a passed and a failed perf launch leave both byte for byte and
    write `perf/runs/launch-<k>/launch-manifest.json` with the status, and the failed one exits 1.
  - `test/build/test_workflows.py` (markers `CORE-076#S13` and the scenarios it touches), reading
    `ci.yml` and the `justfile` at the head under test:
    - the `perf` job's `if` for each event (push to `main` with `release-check` success, heavy and
      plain dispatch, pull request); its `needs` is `release-check` only and it has no matrix;
    - its step runs `just ci-perf` under the Xvfb screen with the strict guard and a timeout below
      the job's; the hang dump and upload follow with `if: always()`; the artifact name and the
      `artifact` output carry the attempt;
    - the `tag-release` truth table with `perf`: a version change tags only with `checks` and the
      four heavy jobs `success`; any other `perf` result runs the refusal step, whose summary lists
      `perf`; `checks` does not need `perf`;
    - the input `perf_547`, the job `perf-547` and `ci-perf-547` are gone, and so is
      `perf_calibrate` (this assertion lands with the input's removal, in the commit that writes the
      maximums);
    - `ci-perf` with an unknown `MODE` exits 2; `ci-perf` stops with exit 3 on a locked screen
      (`STUDIO_SCREEN_LOCKED=1`, the row replacing `ci-perf-547`, dispatch `heavy=true`);
    - `ci-perf` passes `--perf-only --launch <k>` for k 1 to 3, runs the thread index on
      `run-1.json`, passes `--enforce` only in `enforce` mode, never calls `e2e-campaign.mjs begin`,
      and ends with its passed or FAILED line;
    - `preflight` runs `ci-perf compare` after `ci-acceptance` and before `ci-report` off Windows,
      and prints the new skip line on Windows; with `ci-perf` stubbed to exit 3, preflight still runs
      `ci-report` and `ci-gallery` and counts one failure.
  - `test/site/howWeTest.test.ts` passes with `perf` in `ci.yml` and on the page, and without
    `perf-547`.
- Requirements: `just requirements-update`, `just requirements-lint`, `just check-markers`, and
  `okfreq validate --check-links --project-root .` with CI's okfreq version.
- CI, on the branch (CI rule 13; the job is new, so only CI proves it):
  - at least three calibration dispatches with `perf_calibrate=true` (see "Calibration of the
    maximums"), their run ids and the `calibrate` table in the PR's test plan;
  - at the final head, with the maximums and timeouts written and `perf_calibrate` removed, one full
    heavy dispatch (`gh workflow run ci.yml --ref <branch> -f heavy=true`): `perf` green and both
    ratios at most 1, and the integration, acceptance and stress jobs green beside it. Its
    `e2e-perf-attempt-<n>` artifact holds `perf/kpi.json`, `perf/kpi.md`, `perf/runs/run-<k>.json`
    and `perf/runs/launch-<k>/`, and no `e2e/integration-manifest.json` or `e2e/campaign-*.json`.
    Its run id goes in the PR's test plan.
- The job's environment, from `ci.yml`: `ubuntu-latest`, Xvfb at 2600x1440, no VS Code cache (each
  run downloads VS Code through `downloadAndUnzipVSCode`), no npm cache across jobs beyond
  `setup-node`'s, no secret. What only CI proves: the timings under the virtual screen and their
  spread between runner instances and CPU models; the job's healthy duration; that the three
  launches fit the step's timeout. The red of an exceeded maximum in a real run is not forced (no
  knob lowers a maximum). The unit tests of the exit code and the FAILED line prove it, and so does
  the calibration runs' red on a null maximum.
- Real window on Linux or macOS, when a machine is at hand: `just preflight` runs `ci-perf compare`
  and does not fail on an over KPI. A listing with checksums of `out/reports/e2e/`,
  `out/reports/acceptance/` and `out/reports/visual/`, taken after `ci-acceptance` and again after
  `ci-perf`, is the same. Otherwise the unit and `test_workflows.py` checks stand alone, and the PR
  says so.
- `just preflight` at the final head (on Windows the static and security stages; CI runs the
  others).

No host or default matrix: nothing in this CR depends on the agent host or on a shipped default
versus a configured setting.

## Round budget

Four rounds, no open-ended hunt:

1. The code, the unit and workflow tests, the requirements and docs, with null maximums and the
   temporary `perf_calibrate` input; the first calibration dispatch.
2. The other calibration dispatches; the maximums, SwRS numbers and timeouts from them; the
   temporary input removed.
3. The final full heavy dispatch at the head; the review's fixes.
4. Reserve, for a review finding or a CI-only failure.

The work stops, and the Driver reports to the Chief of Staff with the run ids rather than taking
more runs or more rounds, on any of:

- a CI-only failure that the logs and hang dumps do not explain within the budget;
- a calibration whose runs keep failing for a reason other than the null maximums;
- a headroom over the slowest calibration run below 1.2 (the slowest run within 20 % of the
  maximum). This guard is this specification's proposal, kept by the Chief of Staff (decision 16).

## Open questions for the Chief of Staff

None. The three questions of the earlier draft are answered (decisions 11, 15 and 16).
