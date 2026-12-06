# Heavy integration job in three parts

## Goal

The heavy `integration` job runs well under its time limits and no longer fails without a change.
Today `integration (1)` takes 621 s: the scroll-sync suite alone takes 122 s and the first trusted
launch about 440 s (estimated from the log timestamps). The trusted launch has a 900 s deadline
(`STUDIO_LAUNCH_TIMEOUT_MS`) and once went past it (run 45774743144). After this change:

- the job runs in three parts side by side: `integration (1)` (the first trusted launch),
  `integration (2)` (the second trusted launch) and a new `integration (3)` (scroll-sync, Restricted
  Mode, standalone file, reverse migration and the reload campaign);
- the `stress` test step has its own timeout and leaves a hang dump, like the `integration` and
  `acceptance` test steps;
- a hung reload campaign fails fast and names the step where it stopped;
- the integration log prints one line per real-input scenario, with its name and result;
- repeated heavy runs show that the trusted-suite launch timeout is gone.

Source of the decisions: `intake/request.md`, the plan the owner approved on 2026-12-06 (wave 2, CI
speed and stability). This CR has no `02-answers.md`; the decisions below are the ones that plan
states, numbered D1 to D5.

## Decisions

- D1. The `integration` job gets a third part. Part 3 runs the scroll-sync, untrusted, standalone,
  reverse-migration and reload launches, which leave part 1. Part 1 keeps only the first trusted
  launch; part 2 is unchanged (the second trusted launch).
- D2. The `stress` test step gets its own `timeout-minutes`, below the job's, and is followed by the
  `if: always()` hang dump step (`just ci-hang-dump`) before the upload, as rule 11 of
  `.agents/guidelines/ci.guidelines.md` asks for `integration` and `acceptance`.
- D3. This CR absorbs `trusted-suite-launch-deadline-flake`: repeated heavy runs prove that the
  launch timeout is gone (rules 9 and 12); a re-run does not close it.
- D4. This CR absorbs `reload-campaign-watchdog-misses-hang`: a hung reload campaign fails quickly
  with a message that names the campaign step.
- D5. This CR absorbs `ci-logs-name-real-input-scenarios`: the real-input suite logs one line per
  scenario with its name and result, like the visual job (`passed: <group>/<id>`).

The three absorbed CR folders (in `3-ready/`) are dropped once this one is specified; that is the
Chief of Staff's step, not part of the code change. Budget: 3 rounds.

## What changes

### 1. The launches of each part (D1)

- `test/shared/trustedParts.ts`, `integrationLaunches`: with a part, part 1 returns the trusted launch
  of trusted part 1 only, part 2 the trusted launch of trusted part 2 only, part 3 every other launch
  (`scroll`, `untrusted`, `standalone`, `reverse-migration`, `reload`), in the order of the full run.
  Without a part, the full run keeps today's order (scroll sync, untrusted, the two trusted launches,
  standalone, reverse migration, reload). The doc comment above the function says three parts.
  The trusted window itself keeps its two launches (`TRUSTED_PART_STEPS` and the names
  `trusted-suite.js part 1/2`, `part 2/2` do not change): the CI parts and the trusted parts are two
  different things, and the code and comments keep them apart.
- `test/shared/runnerArgs.ts`: `IntegrationPart` becomes `"1" | "2" | "3"`; `--part 3` is accepted;
  the refusal message says `--part needs 1, 2 or 3`.
- `test/integration/run-tests.ts`: no logic change expected beyond the new part; the manifest's
  `part` field can be `"3"`.

### 2. The justfile (D1)

- `ci-integration PART=""`: accepts `""`, `1`, `2`, `3`; the usage line becomes
  `usage: just ci-integration [1|2|3]; got '<part>'` (exit 2). The comment above the recipe
  describes the three parts and their healthy durations.
- `ci-hang-dump`: its comment names the jobs `integration`, `acceptance` and `stress`.
- The recipe without a part (local runs, `just preflight`) still runs every launch on one machine.

### 3. The workflow `.github/workflows/ci.yml` (D1, D2)

- `integration`: `matrix.part: [1, 2, 3]`; the comment above the job (lines 370 to 378) describes the
  three parts. The job keeps `timeout-minutes: 30`, its test step `timeout-minutes: 20`, the hang
  dump and the upload `e2e-integration-${{ matrix.part }}-attempt-${{ github.run_attempt }}`, and
  the output pattern `e2e-integration-*-attempt-*`, which already covers part 3.
- The `heavy` dispatch input's description (line 10) says three parts and their durations.
- `stress`: the step "Run the stress rounds" gets `timeout-minutes` (value: open question Q1), below
  the job's 30; after it, a step "Collect hang diagnostics" with `if: always()` and
  `run: just ci-hang-dump`, then the existing upload. The comment above the job says why.

### 4. The report and the site (D1)

- `scripts/merge-integration-parts.mjs`: `PARTS = ["1", "2", "3"]`, the artifact pattern accepts part
  3, and the header comment names the three legs. It keeps the newest attempt of each part and
  reports a missing part 3 like a missing part 1 or 2.
- `scripts/select_e2e_run.py`: `INTEGRATION_PARTS` and the required legs include
  `e2e-integration-3` and `integration (3)`; a run made before the split to three parts (two
  integration artifacts) is still accepted the way a run made before the split to two is today, or
  refused with a message that names the missing part (the current behaviour for runs older than the
  two-part split is the model; the Coder states which one applies and tests it).
- `.github/workflows/pages.yml`: the comment at line 132 names the three integration artifacts.

### 5. The reload campaign watchdog (D4)

Facts: the hang was seen on PR #365 (merged 2026-11-11); `RELOAD_LAUNCH_DEADLINE_MS` (3 min, in
`test/shared/hangWatchdog.ts`) already guarded the campaign then (commit 15de2ac4, 2026-10-29), yet
the job ran to its timeout with no VS Code process alive. So the deadline alone did not catch it.

- Root cause first (rule 12): collect the log of that run if it still exists
  (`gh run view <id> --log-failed`), write down what it proves and what it does not, and trace each
  path that can leave the job running once the campaign's VS Code is gone. Candidates to check, not
  conclusions: the launcher's Node process kept alive after `watchLaunch` resolved or rejected (an
  open CDP connection, a child or a timer of `runReloadCampaign` in
  `test/integration/reload-suite.ts`); a wait in `runReloadCampaign` outside the promise that
  `watchLaunch` races; a `waitFor` loop whose predicate swallows errors (line 18) while the window is
  gone.
- Behaviour after the fix, in `test/integration/run-tests.ts` (`runWatchedReloadCampaign`) and
  `test/shared/launchWatchdog.ts`:
  - when the campaign's VS Code process is gone while the campaign has not ended, the watchdog fails
    the launch at its next poll, without waiting for the deadline;
  - the campaign records its current step (the browser connection, the workbench page, the preview,
    each capture, the window reload...), and every LAUNCH TIMEOUT or failure line of the campaign
    names that step instead of "no heartbeat was ever written (the suite did not start)";
  - once every launch of the run has ended, the runner exits: nothing keeps the job alive.
- The thresholds stay in `test/shared/hangWatchdog.ts` (rule 11: one module for every threshold);
  no budget is raised.

### 6. One log line per real-input scenario (D5)

- `test/integration/realInput/run.ts`, the default run of `run()` (the long list of
  `await scenario...(page, evidence)` calls, run by the trusted step `real-input` in part 2): each
  scenario call goes through one helper that prints `passed: real-input/<name> (<ms> ms)` when it
  ends and `failed: real-input/<name>: <message>` before rethrowing. `<name>` is a stable kebab-case
  name; where the scenario already has a key in `STRESS_SCENARIOS` or in the `single` table of
  `run()`, that key is the name.
- A single-scenario run (`STUDIO_REAL_INPUT_SCENARIO=<name>`) prints the same line for its scenario.
  The stress lines (`PASS stress <round>/<repeat> <name>`) and the toc-loop lines do not change.
- The trusted-suite steps already log `STEP start` / `STEP done` (`runStep`, `hangWatchdog.ts`);
  this CR does not change them.

### 7. Documentation and rules (D1, D2; rules 13 and 16)

- `.agents/guidelines/ci.guidelines.md`: rule 11 says the `stress` test step also has its own
  timeout and is followed by `just ci-hang-dump`, so the jobs with a third target are
  `integration`, `acceptance` and `stress`; rule 13 says `integration` is three legs
  (`integration (1)`, `(2)`, `(3)`, `just ci-integration [PART]`); the recovery section's item 4
  names three integration parts.
- `docs/how-we-test.md`: the table row and the "Real VS Code integration" section describe the three
  parts and what each runs; the diagram if it draws the parts (rule 16).
- `AGENTS.md` (line 97), `CONTRIBUTING.md` (lines 364 to 365 and 890, and every other place that
  lists the integration legs), `.agents/guidelines/release-process.guidelines.md` (lines 67, 96 and
  168): name `integration (3)` with the other legs.
- `requirements/tiers/swrs/rendering-core/SwRS-MDOKFSTUDIO-CORE-076.md`: the row "the integration
  stage of a CI run" (line 196) describes three legs and what each runs; the scenarios and rows that
  list the legs (lines 87, 127 to 129, 133) include `integration (3)` and `e2e-integration-3`. The
  hang-dump behaviour of the stress step goes in the SwRS that carries the heavy jobs' timeouts, if
  one does; otherwise in CORE-076 (the Coder names which). After the change:
  `just requirements-update` and a dated entry in `requirements/tiers/log.md`.

## Out of scope

- The trusted window's own split (`TRUSTED_PART_STEPS`) and the steps of each trusted launch.
- Any change of a launch deadline, step budget or job timeout other than the new stress step
  timeout; no timeout is raised (rule 11).
- The `acceptance`, `toc-loop` and `perf-547` jobs, and the stress sharding.
- Moving the absorbed CR folders: the Chief of Staff does it.

## Evidence

Local, before the push (Windows runs the static and security stages only; the real-window stages run
in CI):

- Unit tests of the split: `test/build/trustedParts.test.ts` and `test/build/runnerArgs.test.ts`
  prove that parts 1, 2 and 3 together are every launch of the full run once, in its order; part 1
  is only trusted launch 1, part 2 only trusted launch 2, part 3 the five other launches; `--part 3`
  is accepted and `--part 4` refused with its message.
- `test/build/test_ci_parts.py`: the `integration` matrix is `[1, 2, 3]`, the upload name is the
  part's, `just ci-integration 4` exits 2 with `usage: just ci-integration [1|2|3]; got '4'`. These
  checks read the shipped `ci.yml` and `justfile` at the head under test.
- `test/build/test_workflows.py`: the `stress` job gets the same check as `acceptance` (line 996 and
  after): its test step has `0 < timeout-minutes < job timeout <= 30`, and is followed by
  `just ci-hang-dump` with `if: always()`, then the upload with `if: always()`; the existing stress
  step test (line 1022) still holds.
- `test/build/mergeIntegrationParts.test.ts`: three parts merged into one run; a missing or red part
  3 is reported by its number; part 3's newest attempt is kept.
- `test/build/test_select_e2e_run.py`: `integration (3)` is a required leg; `e2e-integration-3` is a
  stage artifact; the case of a run made before the three-part split.
- Reload watchdog: a unit test of `launchWatchdog.ts` (or of the campaign's progress) proves that a
  launch whose root process exits while its promise is pending fails at the next poll with a message
  that names the last recorded step, and that the deadline message names that step too.
- Real-input lines: a unit test of the helper proves the `passed:` and `failed:` lines and that the
  error is rethrown unchanged.
- `just check`, `just requirements-lint`, `just requirements-update`; `just preflight`.

Only CI can prove (the job runs on `ubuntu-latest` with Xvfb, a fresh checkout, `just dev-ci`, no
local VS Code and the downloaded one instead, no local caches but npm and uv):

- A heavy dispatch, `gh workflow run ci.yml --ref <branch> -f heavy=true`: `integration (1)`,
  `integration (2)` and `integration (3)` green; `report` merges the three parts into one run; the
  gallery and site artifact are built. The duration of each leg and of the first trusted launch is
  written down from the logs (expected: part 1 about 440 s of launch, well under the 900 s deadline).
- In the log of `integration (2)`: one `passed: real-input/<name>` line per scenario of the default
  run, and a count that matches the number of scenario calls in `run.ts`.
- `stress (1)` and `stress (2)` green, with the "Collect hang diagnostics" step run and
  `out/reports/e2e/hang-dumps/post-step/` in their artifacts.
- D3, the absence of the launch timeout: the number of repeated heavy runs given in Q2, each with
  every integration leg green and no `LAUNCH TIMEOUT` line; the run ids and leg durations are listed
  in the PR's test plan. A red run is a flake to fix at its cause (rule 12), not a re-run.

## Questions for the Chief of Staff

- Q1. The `stress` step timeout. Rule 11 asks for about twice the healthy duration (a shard takes
  about 8 min, so about 16 to 20), below the job's 30. But a stress dispatch with
  `stress_repeat`/`stress_scenarios` may compute a launch deadline up to 24 min, for the trusted
  window and then the Restricted Mode window: a 20-minute step would cut such a loop before its own
  deadline. Which value: 20 (like the integration parts, and narrow loops stay below it), or 25
  (above the 24-minute launch ceiling, below the job's 30), or another? Does the job timeout stay 30?
- Q2. How many repeated heavy runs prove D3 (for example 5 dispatches with `-f gallery=false`), and
  on which commit: the branch head only, or also `main` after the merge?
- Q3. Rule 11 gives the `integration` legs a 30-minute job and a 20-minute test step. Part 3 should
  take about 3 to 4 minutes and part 1 about 8. Keep 30/20 for all three parts as the rule says, or
  set per-part values from the measured healthy durations (which needs a rule 11 change)?
- Q4. Should a run made before the three-part split (two integration artifacts) still be accepted by
  `scripts/select_e2e_run.py` for the Pages deploy, or refused once the split is merged?
