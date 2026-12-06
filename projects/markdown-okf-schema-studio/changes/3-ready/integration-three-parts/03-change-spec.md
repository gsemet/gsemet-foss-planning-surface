# Heavy integration job in three parts

## Goal

The heavy `integration` job finishes well inside its time limits and stops failing when nothing
changed. Today `integration (1)` takes 621 s. The scroll-sync suite takes 122 s of that, and the
first trusted launch about 440 s (estimated from the log timestamps). The trusted launch has a 900 s
deadline (`STUDIO_LAUNCH_TIMEOUT_MS`) and once went past it (run 45774743144). After this change:

- the job runs in three parts side by side: `integration (1)` (the first trusted launch),
  `integration (2)` (the second trusted launch) and a new `integration (3)` (scroll-sync, Restricted
  Mode, standalone file, reverse migration and the reload campaign);
- the `stress` test step has its own timeout and leaves a hang dump, like the `integration` and
  `acceptance` test steps;
- a hung reload campaign fails fast and names the step where it stopped;
- the integration log prints one line per real-input scenario, with its name and result;
- repeated heavy runs show that the trusted-suite launch timeout is gone.

Where the decisions come from: `intake/request.md`, the plan the owner approved on 2026-12-06
(wave 2, CI speed and stability), gives D1 to D5. `02-answers.md` (the Chief of Staff, 2026-12-06)
gives D6 to D9.

## Decisions

- D1. The `integration` job gets a third part. Part 3 runs the scroll-sync, untrusted, standalone,
  reverse-migration and reload launches, which leave part 1. Part 1 keeps only the first trusted
  launch. Part 2 is unchanged (the second trusted launch).
- D2. The `stress` test step gets its own `timeout-minutes`, below the job's. It is followed by the
  `if: always()` hang dump step (`just ci-hang-dump`), then the upload. Rule 11 of
  `.agents/guidelines/ci.guidelines.md` asks the same of `integration` and `acceptance`.
- D3. This CR absorbs `trusted-suite-launch-deadline-flake`. Repeated heavy runs prove that the
  launch timeout is gone (rules 9 and 12). A re-run does not close it.
- D4. This CR absorbs `reload-campaign-watchdog-misses-hang`. A hung reload campaign fails quickly,
  with a message that names the campaign step.
- D5. This CR absorbs `ci-logs-name-real-input-scenarios`. The real-input suite logs one line per
  scenario, with its name and result, like the visual job does (`passed: <group>/<id>`).
- D6 (answer 1). The `stress` test step timeout is 25 minutes. The `stress` job keeps its own 30.
- D7 (answer 2). Three heavy dispatches with `-f gallery=false`, on the branch head, prove that the
  launch timeout is gone. After the merge, the Chief of Staff checks the next natural heavy runs on
  `main`. Any red one becomes a new CR; it does not reopen this one.
- D8 (answer 3). All three integration parts keep rule 11's 30-minute job and 20-minute test step.
  Rule 11 does not change.
- D9 (answer 4). Once this change is merged, `scripts/select_e2e_run.py` refuses a run made before
  the three-part split (one that holds only two integration artifacts). Pages then builds the site
  through its fallback (`pages.yml`, "Build Pages site by running the suite (fallback)").

The Chief of Staff drops the three absorbed CR folders (in `3-ready/`) once this CR is specified.
That step is not part of the code change. Budget: 3 rounds.

## What changes

### 1. The launches of each part (D1)

- `test/shared/trustedParts.ts`, `integrationLaunches`, when given a part:
  - part 1 returns only the launch of trusted part 1;
  - part 2 returns only the launch of trusted part 2;
  - part 3 returns every other launch (`scroll`, `untrusted`, `standalone`, `reverse-migration`,
    `reload`), in the order of the full run.

  Without a part, the full run keeps today's order: scroll sync, untrusted, the two trusted launches,
  standalone, reverse migration, reload. The doc comment above the function says three parts.

  The trusted window keeps its two launches: `TRUSTED_PART_STEPS` and the names
  `trusted-suite.js part 1/2` and `part 2/2` do not change. The CI parts and the trusted parts are
  two different things, and the code and comments keep them apart.
- `test/shared/runnerArgs.ts`: `IntegrationPart` becomes `"1" | "2" | "3"` and `--part 3` is
  accepted. The refusal message becomes `--part needs 1, 2 or 3`.
- `test/integration/run-tests.ts`: no logic change is expected beyond the new part. The manifest's
  `part` field can be `"3"`.

### 2. The justfile (D1)

- `ci-integration PART=""`: accepts `""`, `1`, `2` and `3`. Any other value prints
  `usage: just ci-integration [1|2|3]; got '<part>'` and exits 2. The comment above the recipe
  (today line 507) describes the three parts and how long each takes when healthy.
- `ci-hang-dump`: its comment names the jobs `integration`, `acceptance` and `stress`.
- The recipe without a part (local runs, `just preflight`) still runs every launch on one machine.

### 3. The workflow `.github/workflows/ci.yml` (D1, D2, D6, D8)

- `integration`:
  - `matrix.part` becomes `[1, 2, 3]`, and the comment above the job (lines 370 to 378) describes
    the three parts;
  - per D8, the job keeps `timeout-minutes: 30` and its test step keeps `timeout-minutes: 20`;
  - the hang dump step and the upload `e2e-integration-${{ matrix.part }}-attempt-${{ github.run_attempt }}`
    stay;
  - the output pattern `e2e-integration-*-attempt-*` stays; it already covers part 3.
- The description of the `heavy` dispatch input (line 10) names three integration parts and how long
  each takes.
- `stress`:
  - the step "Run the stress rounds" (line 525) gets `timeout-minutes: 25` (D6). The job keeps
    `timeout-minutes: 30`;
  - after it comes a new step "Collect hang diagnostics", with `if: always()` and
    `run: just ci-hang-dump`, then the existing upload;
  - the comment above the job explains why 25 minutes: it is above the 24-minute launch deadline a
    `stress_repeat`/`stress_scenarios` dispatch can compute, and below the job's 30.

### 4. The report and the site (D1, D9)

- `scripts/merge-integration-parts.mjs`: `PARTS = ["1", "2", "3"]`, the artifact pattern accepts part
  3, and the header comment names the three parts. It keeps the newest attempt of each part, and it
  reports a missing part 3 the same way it reports a missing part 1 or 2.
- `scripts/select_e2e_run.py`:
  - `INTEGRATION_PARTS` gets `e2e-integration-3`, and `REQUIRED_JOBS["integration"]` gets
    `integration (3)`;
  - per D9, a run that holds `e2e-integration-1` and `e2e-integration-2` but no `e2e-integration-3`
    is refused, with today's message naming the missing artifact
    (`missing artifacts: no e2e-integration-3-attempt-<n> (need ...)`);
  - a run whose `integration (1)` and `integration (2)` are green but which has no green
    `integration (3)` is refused, and the message names `integration (3)`;
  - the module docstring and the comments above `INTEGRATION_PARTS`, `INTEGRATION_ARTIFACT` and
    `REQUIRED_JOBS` describe the three parts;
  - what happens to the older branch, a run that holds the one `e2e-integration` artifact from before
    the first split, is open question Q1.
- `.github/workflows/pages.yml`: the comment at line 132 names the three integration artifacts.

### 5. The reload campaign watchdog (D4)

What we know: the hang happened on PR #365 (merged 2026-11-11). `RELOAD_LAUNCH_DEADLINE_MS` (3 min,
in `test/shared/hangWatchdog.ts`) already guarded the campaign at that time (commit 15de2ac4,
2026-10-29). Yet the job ran until its timeout with no VS Code process alive, so the deadline alone
did not catch the hang.

- Find the root cause first (rule 12):
  - collect the log of that run if it still exists (`gh run view <id> --log-failed`), and write down
    what it proves and what it does not;
  - trace each path that can keep the job running once the campaign's VS Code is gone.

  Paths to check (suspects, not conclusions):
  - the launcher's Node process stays alive after `watchLaunch` resolves or rejects, because of an
    open CDP connection, a child process or a timer of `runReloadCampaign` in
    `test/integration/reload-suite.ts`;
  - `runReloadCampaign` waits on something outside the promise that `watchLaunch` races;
  - a `waitFor` loop whose predicate swallows errors (line 18) keeps polling after the window is
    gone.
- Behaviour after the fix, in `test/integration/run-tests.ts` (`runWatchedReloadCampaign`) and
  `test/shared/launchWatchdog.ts`:
  - when the campaign's VS Code process is gone and the campaign has not ended, the watchdog fails
    the launch at its next poll, without waiting for the deadline;
  - the campaign records its current step: the browser connection, the workbench page, the preview,
    each capture, the window reload, and so on. Every LAUNCH TIMEOUT or failure line of the campaign
    names that step, instead of "no heartbeat was ever written (the suite did not start)";
  - once every launch of the run has ended, the runner exits, and nothing keeps the job alive.
- The thresholds stay in `test/shared/hangWatchdog.ts` (rule 11: one module holds every threshold).
  No budget is raised.

### 6. One log line per real-input scenario (D5)

- `test/integration/realInput/run.ts`, the default run of `run()`: this is the long list of
  `await scenario...(page, evidence)` calls that the trusted step `real-input` runs in part 2. Every
  scenario call goes through one helper, which:
  - prints `passed: real-input/<name> (<ms> ms)` when the scenario ends;
  - prints `failed: real-input/<name>: <message>` when it throws, then rethrows the error.

  `<name>` is a stable kebab-case name. When the scenario already has a key in `STRESS_SCENARIOS` or
  in the `single` table of `run()`, that key is its name.
- A single-scenario run (`STUDIO_REAL_INPUT_SCENARIO=<name>`) prints the same line for its scenario.
  The stress lines (`PASS stress <round>/<repeat> <name>`) and the toc-loop lines do not change.
- The trusted-suite steps already log `STEP start` and `STEP done` (`runStep`, `hangWatchdog.ts`).
  This CR does not change them.

### 7. Documentation and rules (D1, D2, D6, D8; rules 13 and 16)

- `.agents/guidelines/ci.guidelines.md`:
  - rule 11 says that the `stress` test step also has its own timeout (25 minutes, under the job's
    30) and is followed by `just ci-hang-dump`, so the jobs with this extra step are `integration`,
    `acceptance` and `stress`. The integration values (30/20) do not change (D8);
  - rule 13 says that `integration` has three legs, `integration (1)`, `(2)` and `(3)`
    (`just ci-integration [PART]`);
  - item 4 of the recovery section names three integration parts.
- `docs/how-we-test.md`: the table row and the "Real VS Code integration" section describe the three
  parts and what each one runs. If the diagram draws the parts, it shows three (rule 16).
- These files name `integration (3)` alongside the other legs:
  - `AGENTS.md` (line 97);
  - `CONTRIBUTING.md` (lines 364 to 365 and 890, and every other place that lists the integration
    legs);
  - `.agents/guidelines/release-process.guidelines.md` (lines 67, 96 and 168).
- `requirements/tiers/swrs/rendering-core/SwRS-MDOKFSTUDIO-CORE-076.md`:
  - the row "the integration stage of a CI run" (line 196) describes the three legs and what each
    one runs;
  - the scenarios and rows that list the legs (lines 87, 127 to 129 and 133) include
    `integration (3)` and `e2e-integration-3`;
  - the refusal of a run made before the three-part split (D9) is a scenario.

  The hang dump of the stress step goes in the SwRS that holds the heavy jobs' timeouts, if one
  exists; otherwise it goes in CORE-076. The Coder says which one. After the change, run
  `just requirements-update` and add a dated entry to `requirements/tiers/log.md`.

## Out of scope

- The trusted window's own split (`TRUSTED_PART_STEPS`) and the steps of each trusted launch.
- Changing any launch deadline, step budget or job timeout, apart from the new 25-minute stress step
  timeout. No timeout is raised (rule 11), and no per-part integration timeouts (D8).
- The `acceptance`, `toc-loop` and `perf-547` jobs, and the stress sharding.
- Moving the absorbed CR folders: the Chief of Staff does it.
- The check of the natural heavy runs on `main` after the merge (D7): the Chief of Staff does it,
  after this CR's PR is merged.

## Evidence

### Local, before the push

Windows runs only the static and security stages; the real-window stages run in CI.

- Unit tests of the split, `test/build/trustedParts.test.ts` and `test/build/runnerArgs.test.ts`,
  prove that:
  - parts 1, 2 and 3 together hold every launch of the full run, each once, in the full run's order;
  - part 1 is only trusted launch 1, part 2 only trusted launch 2, and part 3 the five other
    launches;
  - `--part 3` is accepted, and `--part 4` is refused with its message.
- `test/build/test_ci_parts.py` reads the shipped `ci.yml` and `justfile` at the head under test and
  checks that:
  - the `integration` matrix is `[1, 2, 3]` and the upload name is the part's;
  - each integration leg keeps a 30-minute job and a 20-minute test step;
  - `just ci-integration 4` exits 2 with `usage: just ci-integration [1|2|3]; got '4'`.
- `test/build/test_workflows.py` reads the shipped `ci.yml` and gives the `stress` job the same check
  as `acceptance` (line 996 onwards):
  - its test step has `timeout-minutes: 25`, and `0 < 25 < job timeout <= 30`;
  - the test step is followed by `just ci-hang-dump` with `if: always()`, then by the upload with
    `if: always()`;
  - the existing stress step test (line 1022) still passes.
- `test/build/mergeIntegrationParts.test.ts`:
  - three parts merge into one run;
  - a missing or red part 3 is reported by its number;
  - the newest attempt of part 3 is the one kept.
- `test/build/test_select_e2e_run.py`:
  - `integration (3)` is a required job, and `e2e-integration-3` a stage artifact;
  - a run with the two artifacts and green jobs of a two-part run is refused, and the message names
    `e2e-integration-3` (D9);
  - a run whose `integration (3)` is not green is refused, and the message names it;
  - the case of the one-artifact run made before the first split, as Q1 decides.
- Reload watchdog: a unit test of `launchWatchdog.ts` (or of the campaign's progress) proves that:
  - a launch whose root process exits while its promise is pending fails at the next poll, with a
    message that names the last recorded step;
  - the deadline message names that step too.
- Real-input lines: a unit test of the helper proves the `passed:` and `failed:` lines, and that the
  error is rethrown unchanged.
- `just check`, `just requirements-lint`, `just requirements-update` and `just preflight`.

### In CI only

CI runs the job on `ubuntu-latest` with Xvfb, a fresh checkout and `just dev-ci`. It has no local
VS Code (it downloads one) and no local caches except npm and uv.

- D7: three heavy dispatches on the branch head,
  `gh workflow run ci.yml --ref <branch> -f heavy=true -f gallery=false`. Each one needs every
  integration leg green and no `LAUNCH TIMEOUT` line. A red run is a flake to fix at its cause
  (rule 12), not a re-run. The PR's test plan lists, for each run:
  - its run id;
  - the duration of each integration leg;
  - the duration of part 1's trusted launch (expected about 440 s, well under the 900 s deadline).
- In each of those runs:
  - `report` merges the three parts into one run (`report` runs even with `gallery=false`);
  - `stress (1)` and `stress (2)` are green, the "Collect hang diagnostics" step ran, and their
    artifacts hold `out/reports/e2e/hang-dumps/post-step/`;
  - the log of `integration (2)` has one `passed: real-input/<name>` line per scenario of the
    default run, and the number of lines matches the number of scenario calls in `run.ts`.
- The gallery and site artifact (`studio-site-attempt-<n>`) are built from three parts. The
  `gallery=false` runs skip the gallery job, so this needs one heavy dispatch with the default
  `gallery`; open question Q2 asks whether that dispatch is wanted.

## Questions for the Chief of Staff

- Q1. D9 refuses a run that holds the two integration artifacts. `select_e2e_run.py` also still
  accepts a run made before the first split, one that holds the single `e2e-integration` artifact
  (`INTEGRATION_ARTIFACT`, `required_bases`). If that stays, an older run is accepted while a newer
  two-part run is refused. Remove that branch too, so that only three-part runs are accepted? Or
  keep it?
- Q2. The three D7 runs use `-f gallery=false`, so none of them builds the gallery or the site from
  the three parts. Add one heavy dispatch with the default `gallery` on the branch head to prove
  them? Or is the first natural heavy run on `main` after the merge enough (D7's follow-up)?
