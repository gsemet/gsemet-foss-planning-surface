# CR-518 investigation (read only, worktree at main 8d44f0bf)

## Files and entry points (the smallest change)

New files
- `test/shared/perfKpi.ts`: `PERF_KPIS`, `scoreKpi`, `calibrateKpi`. Imports `median` from
  `test/probe/perf547Measure.ts` (its runtime imports are `node:assert` only; `playwright-core` is a
  type import, so a unit test can load it). It is exported already; no change there.
- `test/integration/perfKpiCampaign.ts`: default / `--enforce` / `calibrate`. Not unit-importable if it
  runs at load: guard with `if (require.main === module)` as `perf547ThreadIndex.ts` does, and export
  a `run(args, io)` for the tests (prepared run reports in a tmp folder).
- `test/build/perfKpi.test.ts`, `test/build/reportPaths.test.ts`; additions to
  `test/build/runnerArgs.test.ts` and `test/build/test_workflows.py`.
- The perf-mode seam for the stub (see run-tests below): a small module, for example
  `test/integration/perfLaunch.ts`, holding `runPerfLaunch(k, runScenario)`.

Changed seams
- `test/shared/runnerArgs.ts` (89 lines): add `{ mode: "perf"; launch: 1|2|3 }` to `RunnerArgs`.
  `parseRunnerArgs` today reads `--group` and `--part` first, then `--acceptance-only`. Add a
  `--perf-only` branch BEFORE them (so `--perf-only --part 1` and `--perf-only --group x` get the perf
  message, not the `--group`/`--part` ones), refusing: `--launch=<k>`, twice, missing, not 1..3,
  scope flags (`Object.values(FLAGS)`), `--part`, `--acceptance-only`, `--group`. The
  `STUDIO_REAL_INPUT_SCENARIO` check needs the environment: `parseRunnerArgs(args)` has no env
  parameter, so add `environment = process.env` as a second parameter (tests pass their own).
  `--launch` without `--perf-only` must be refused too (else it is silently ignored).
- `test/integration/run-tests.ts` (262 lines): everything of consequence runs at import
  (`artifactRoot = E2E_REPORT_ROOT`, `parseRunnerArgs` at the bottom, `runScenario` closes over
  `artifactRoot`). `runScenario` mkdirs `artifactRoot` and `E2E_SCREENSHOT_ROOT`, passes
  `heartbeatFileFor(...)`, and the `watchLaunch` default dump root `HANG_DUMP_ROOT`. In perf mode:
  `STUDIO_REAL_INPUT_SCENARIO=perf-547` in `process.env`, then
  `runScenario("trusted-suite.js", false, trustedLaunch(undefined))`, and the launch manifest at
  `out/reports/perf/runs/launch-<k>/launch-manifest.json` written with the same fields as
  `runIntegration` (reuse its `revision`/`dirty` code; extract a helper to avoid a third copy). It must
  exit 1 on failure like `runIntegration` (`process.exitCode = 1`). The stub seam: pass `runScenario`
  as a parameter of the exported perf function, and test that function from a unit test with a fake;
  `run-tests.ts` cannot be imported by a test (it executes). The existing launcher test
  (`runnerArgs.test.ts`, `spawnSync` of `out/test/integration/run-tests.js`) shows the pattern for a
  process-level refusal test: add `--perf-only --launch 9` there.
- `test/reportPaths.ts` (16 lines): `E2E_REPORT_ROOT` becomes
  `STUDIO_PERF_LAUNCH ? REPORTS_ROOT/perf/runs/launch-<k> : REPORTS_ROOT/e2e`. `E2E_SCREENSHOT_ROOT`
  derives from it already. `HANG_DUMP_ROOT` (`test/shared/hangDump.ts:20`) and the default root of
  `heartbeatFileFor` (`test/shared/hangWatchdog.ts:255`) both import `E2E_REPORT_ROOT`, so they follow
  with no edit. Validate the value (1 to 3 only, else throw): an unvalidated env value would build a
  path. `PERF547_REPORT` stays (`out/reports/probe/perf-547.json`).
- Ordering trap: the modules read the env at load. `run-tests.ts` imports `reportPaths` (and
  `hangWatchdog`, `hangDump`, `launchWatchdog`) at the top, and TypeScript emits CommonJS `require`s in
  import order, so setting the env after parsing is too late. Cheapest proof-able choice: a first
  import `import "./perfEnvironment"` in `run-tests.ts` (side effect: looks at `process.argv`, sets
  `STUDIO_PERF_LAUNCH` when `--perf-only --launch <k>` is valid). Do not duplicate the parsing:
  `perfEnvironment` can call `parseRunnerArgs` inside try/catch and let the real parse later report
  the error. The extension host gets it through `extensionTestsEnv` (add
  `...(perfLaunch ? { STUDIO_PERF_LAUNCH: String(perfLaunch) } : {})`) and the child-process
  `reportPaths.test.ts` proves the launcher side.
- `justfile`: remove `ci-perf-547` (l. 627-644), add `ci-perf MODE="enforce": (_require-unlocked-screen
  "ci-perf")`. Note the helper's second parameter `DISPATCH` defaults to `heavy=true`: exactly what
  the spec wants, so no second argument. Pattern for the MODE check: `ci-integration`'s `case` and
  `exit 2`. `rm -rf out/reports/perf` first. Preflight: add `just ci-perf compare` after the
  `ci-acceptance` block (l. ~712), capture its code like `acceptance` but do NOT add it to `locked`;
  on exit 3 print `ci-perf: skipped, the screen is locked`; on Windows change the skip line (l. 695)
  to the spec text.
- `.github/workflows/ci.yml`: remove input `perf_547` (l. 41) and job `perf-547` (l. 614-662); add job
  `perf` (copy `acceptance`/`stress` step block: checkout lfs, lfs pull/fsck, setup-node, setup-uv,
  setup-just 1.58.0, `just dev-ci`, xvfb step, `ci-hang-dump`, upload). `heavy` description (l. 10)
  to name the perf job. Add `perf_calibrate` input on calibration commits. `tag-release` (l. 827):
  `needs` gains `perf`; the refuse step `if`, `env` (`PERF`), summary, `::error::` line; the tag step
  `if`. `checks` untouched.
- Docs and requirements: `ci.guidelines.md` rules 7, 11, 13 (paragraph l. 127-135 removed), 14,
  recovery; `CONTRIBUTING.md` l. 520-545 and l. 682-684 (the timeout paragraph also names `perf-547`);
  `docs/how-we-test.md` l. 224-228 and table, glance, new section; `AGENTS.md` CI job list;
  `images/how-we-test/test-levels.svg`; `.agents/glossary/common.md`; docstrings of
  `perf547.ts`, `perf547ThreadIndex.ts`, `reportPaths.ts` (PERF547_REPORT comment);
  `REVIEW-223.md` known issue (l. 56); `CORE-076.md` (S1, S4, S5, S10 text plus new S13);
  `requirements/tiers/log.md`. `CHANGELOG.md` mentions perf-547 once (history, leave).

## Tests that will break and must change (found by searching)

In `test/build/test_workflows.py`:
- `test_ci_integration_and_stress_stop_on_a_locked_screen`: row `ci-perf-547`/`perf_547=true` becomes
  `["ci-perf"]`/`heavy=true`.
- `test_the_perf_547_job_runs_only_on_demand_...` (l. 1452): replaced.
- `test_heavy_jobs_run_on_every_push_to_main_and_on_a_heavy_dispatch`: parametrize gains `perf`.
- `test_tag_release_needs_the_heavy_jobs...`, `test_tag_step_requires_checks_and_both_heavy_jobs...`,
  `test_every_untagged_version_change_explains_why` (a 4-way `itertools.product` over
  checks/integration/acceptance/stress becomes 5-way), `test_refused_tag_names_each_heavy_result_in_the_job_summary`
  (asserts `refuse["env"] == {...}` exactly and the summary text): all enumerate the four results, and
  `_context` reads a missing result as `''`, so without `perf=` they would see perf not `success`.
- `test_preflight_skips_only_the_stages...` (Windows skip line text), and
  `test_preflight_skips_report_and_gallery_when_the_screen_is_locked` (its `order` list and the stub
  `just()`; the sliced `part` runs `ci-perf compare` through the stub: the `*)` branch prints `ran
  ci-perf`, so the `ran == [...]` asserts change; it needs a `ci-perf` return-code parameter for the
  "exit 3 counts one failure, report still runs" case).
- `test_every_xvfb_screen...` counts 5 `xvfb-run` calls: perf-547 out, perf in, still 5.
- `test_every_ci_artifact_name_carries_the_attempt`, `_uploads`: perf upload name
  `e2e-perf-attempt-${{ github.run_attempt }}`; the `artifact` output `e2e-perf-attempt-${{ github.run_attempt }}`
  has no consumer, so `test_a_consumed_artifact_is_announced_by_its_job` does not need a row (add one
  for the perf job only if you want it checked).
- `_after_a_skippable_job` and `test_every_needs_reference_names_a_job_the_job_needs`: `tag-release`
  reads `needs.perf.result`, so `perf` must stay in its `needs` (it will).
- `test_ci_parts.py`: grep shows no perf reference; no change expected.
- `test/site/howWeTest.test.ts` reads `ci.yml` job names and fails until the page names `perf`.

The "no `perf-547`" assertion must not forbid the scenario name `perf-547` itself (it stays in
`realInput/run.ts`).

## Risks and decisions for the Coder

- Stress sets `continue-on-error: bump != 'true'`, so a red stress on a plain push does not turn the
  run red. The spec for `perf` says a red perf "is a red job that does not fail `checks`" and gives no
  `continue-on-error`. I recommend none (a red perf on `main` should show: decision 3 and "a drift ...
  shows on the merge that causes it"). Note it in the PR. If the Chief of Staff wanted stress's
  behaviour, it is one line.
- `ci-hang-dump` writes `out/reports/e2e/hang-dumps/post-step/` by hard-coded path. In the perf job
  the artifact will therefore hold `e2e/hang-dumps/post-step/` (not `integration-manifest.json` or
  `campaign-*.json`, so the spec's artifact assertion holds, but it must say "no integration manifest"
  not "no e2e folder"). The watchdog's own dumps go to `perf/runs/launch-<k>/hang-dumps/`, which
  `ci-hang-dump` does not copy; the upload of `out/reports/` takes them anyway.
- `ci-perf` leaves `out/reports/e2e/` alone only if nothing else writes there: `just ci-hang-dump` is a
  CI step, not part of `ci-perf`, so the "file for file" claim is about the target. `test/shared/evidence.ts`,
  `acceptanceRunner.ts`, `realInput/harness.ts` also import `E2E_*` roots and follow the env; check
  `harness.ts` uses `E2E_SCREENSHOT_ROOT` (not a literal path) during the manual run of the scenario.
- `perf547.ts` deletes `PERF547_REPORT` at start and writes it at the end: the justfile copy after each
  launch must fail (not silently skip) when the file is missing; the `perf-547` launch failing already
  stops the target. `perf547ThreadIndex.js` takes `run-1.json` as its argument and asserts
  `scenario == "perf-547"`: fine.
- `process.argv.join(" ")` is the `command` of the manifests; `STUDIO_E2E_COMMAND` stays unset in
  `ci-perf` (no `begin`), so the launch manifest `command` is the node line.
- `run-tests.ts` uses `/tmp` literally for the workspace (l. 63): Linux/macOS only, consistent with
  "no Windows branch".
- `calibrateKpi` reads `samples` from `kpi.json`; so `kpi.json` MUST carry each KPI's samples (the
  spec's `scoreKpi` result has `samples`). It makes `kpi.json` large (69 numbers): fine.
- `PERF_KPIS` maxima null on the calibration commits make the unit test "shipped numbers equal the
  SwRS numbers" red by design; the Coder must not push these commits as "green" for `just check` (the
  calibration commits are only dispatched, so the PR head must be the final commit). CI on a PR runs
  `static` with `just check`, so the pushed calibration branch head is red in `static`; the dispatch
  runs `static` too, but `perf` has `needs: release-check` only, so it is not blocked. Say in the PR.
- Calibration costs: each dispatch with `perf_calibrate=true heavy=false` still runs the PR-weight
  jobs (static, security, visual...), as the spec says.
- Hosted-runner variance: 126 and 81 pooled samples; if a headroom is under 1.2 the work stops per
  decision 16, reported with run ids.
- The `okfreq new swrs` command takes `--description --project --scope --derives-from --lifecycle`
  (no scenario flags); scenarios must then be edited into the file's front matter and body (as the
  neighbours, e.g. `REVIEW-230.md`, show: `scenarios: - id/title`, `implemented_in_files`,
  `tested_in_files`). Run `okfreq` as `uv run --no-sync --group requirements okfreq`. IDs: the next
  REVIEW number is above 230, from okfreq. `@implements_req` goes at the `released` handler
  (`src/page/modules/commentCompose.ts:530`) and `handleCreate` (`src/session/features/comments.ts:616`);
  `just check-markers` and `check-marker-companions.mjs` (baseline `scripts/marker-baseline.json`)
  read them.
- `check:limits` file-size ratchet (`scripts/file-size-baseline.json`): `run-tests.ts` is at 262
  lines; check the limit before adding the perf mode there (another reason for the separate
  `perfLaunch.ts` module).
- `scripts/check-unused-exports.mjs`: every export of `perfKpi.ts` must be used by the campaign or a
  test; `calibrateKpi` is used by the script's `calibrate` mode.

## Questions only the user can answer

None needed. Two points for the Chief of Staff, defaulted: (1) no `continue-on-error` on `perf`
(above); (2) the unit test of the shipped maxima is red on the calibration commits by design, as the
spec says.

## Evidence plan

Kind of change: CI job, test tooling, requirements, docs. No UI. No screenshot needed; the visible
results are text and files.

Before/after and technique
- Unit and workflow behaviour: `just check` output (the new `perfKpi`, `runnerArgs`, `reportPaths`,
  perf-launch-stub tests and `test_workflows.py` cases), once per round; targeted runs while working
  (`node --test`-style per `scripts/node-test.mjs`, `uv run pytest test/build/test_workflows.py -k
  perf`). Kept as the log excerpt in the PR.
- Locked screen and bad MODE, runnable on Windows too with git bash: `STUDIO_SCREEN_LOCKED=1 just
  ci-perf` exit 3 and `just ci-perf bogus` exit 2 with the exact line (the `test_workflows.py` rows
  prove it; paste one command output).
- The campaign script: its output on prepared reports (OVER line, FAILED line, `kpi.json`/`kpi.md`
  head), from the unit test's temporary folder; paste the printed lines and one `kpi.md`.
- Requirements: `just requirements-update`, `just requirements-lint`, `just check-markers`, okfreq
  `validate --check-links --project-root .`.
- CI (only CI proves the job, rule 13): at least three `perf_calibrate=true` dispatches (run ids,
  `calibrate` table, each run's `machine.cpuModel`), then one full `heavy=true` dispatch at the final
  head with `perf` green, both ratios <= 1, the artifact listing
  (`gh run download` then a file listing showing `perf/kpi.json`, `kpi.md`, `runs/run-<k>.json`,
  `runs/launch-<k>/`, and no `e2e/integration-manifest.json` or `e2e/campaign-*.json`). Evidence is
  text (a listing, the `kpi.md` table, the job's last log lines); store them in the CR's `evidence/`.
  A screenshot of a GitHub run page is optional and must not show the username.
- Preflight on Linux/macOS (`ci-perf compare`, checksum listings of `e2e`, `acceptance`, `visual`
  before and after): not possible on this Windows machine; the PR says so and the unit/workflow
  checks stand alone, as the spec allows.
- `just preflight` on Windows runs the static and security stages only: run once at the final head.

Cannot be shown: timings on the CI runner before the dispatches; the red of a real exceeded maximum
(no knob lowers a maximum; the unit tests and the null-maximum calibration red prove the FAILED path);
`ci-perf` on a real window from this machine (Windows, `perf-kpi-local-command`'s subject).
