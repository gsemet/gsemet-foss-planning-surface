# CR-550 investigation (section 5 in depth, map of sections 1-4, 6, 7)

## 1. Finding that changes section 5: the campaign did not hang, the runner never exited

The spec (D4) says the reload campaign hung and the watchdog missed it. The CI evidence of the
original run says otherwise. Run 43075537311, job `integration` (130714262816), head ffca17bf (PR #365,
CR 288), still downloadable with `gh run view` / `gh run download -n e2e-integration-attempt-1`.

What the log and the artifact prove:

- The reload campaign PASSED. `e2e/screenshots/reload-e2e-LXvYta/manifest.json` says
  `suiteResult: passed`, `completedAt 18:25:37.263Z`; `RELOAD-LATEST.md` exists (written only on pass).
- `e2e/integration-manifest.json` says `status: "passed"`, `completedAt 18:25:37.415Z`. So `main()`
  resolved and `runIntegration`'s `.finally` ran. All launches had ended 7.5 minutes before the step
  timeout (18:33:10, "action ... timed out after 20 minutes").
- The log has nothing after 18:25:22.5 (the reload campaign's `codeExecutablePath()` lines) because the
  campaign spawns VS Code with `stdio: "ignore"`. That silence made it look like a hang in the
  campaign. At that commit the reload campaign was the last launch (reverse migration came on 2026-11-23).
- `hang-dumps/post-step/ps.txt` (taken at 18:33:10): no VS Code process, but the runner is alive:
  `node out/test/integration/run-tests.js` (pid 2701, elapsed 20:06) with children
  `tar -xzf - --strip-components=1 -C .../.vscode-test/vscode-linux-x64-1.146.0` (pid 2742/2743) and
  `gzip -d` (2744), elapsed 20:05, state S, 0 % CPU: they started at 18:13:05, when the first VS Code
  download began.
- The log at 18:13:32.554: `Error downloading, retrying (attempt 1 of 3): aborted`. The second attempt
  downloaded and extracted fine (18:13:56), which is why every launch worked.

Root cause (strong, one inference): `@vscode/test-electron` 3.1.0, `out/download.js`,
`spawnDecompressorChild` (line 312): on a download stream error it only does `input.on('error', reject)`.
It never ends `child.stdin` and never kills the `tar` child. The aborted first attempt leaves
`tar | gzip` waiting on an open stdin pipe, a ref'd child process with ref'd pipe handles of the runner. The
runner never exits after all launches end, so the job runs until its step timeout. The inference not
proven by the log: that this tar is the only handle that held the loop (no `process.getActiveResourcesInfo()`
was logged). It is the only handle visible in `ps` and its timing matches the abort exactly.

What this means for the spec:

- The 3-minute `RELOAD_LAUNCH_DEADLINE_MS` did not fail to fire: `watchLaunch` had already returned. The
  watchdog is not at fault, and none of the three suspects of section 5 (CDP connection, a campaign timer,
  a swallowing `waitFor`) is the cause. `runReloadCampaign` closes the browser, kills the child and awaits its exit.
- The bullet "when the campaign's VS Code process is gone and the campaign has not ended, fail at the next
  poll" and "the campaign records its current step" are still sound hardening of `launchWatchdog.ts` but
  would not have prevented this incident. They are real gaps in themselves (see 3b), keep them as
  secondary, small items.
- The bullet "once every launch of the run has ended, the runner exits, and nothing keeps the job alive" is
  the actual fix and must be done for real.
- The same leak can hit any job that downloads VS Code: `integration`, `acceptance` (`mainAcceptance` has the
  same shape, `acceptanceRunner.ts` uses `codeExecutablePath`), `stress`. `ci.yml` has no `.vscode-test`
  cache (`grep vscode-test .github/workflows/ci.yml` finds nothing), so every job, and with this CR three
  integration jobs, downloads the 390 MB each time. Three parts = three downloads = more exposure.
- It also bears on D3 (trusted launch deadline flake): not studied here (no log of run 45774743144 was read).

## 2. Smallest change for section 5

A. `test/integration/run-tests.ts`: end the process explicitly once the run is over. In `runIntegration`'s
   `.finally` (after writing the manifest) and in the `mainAcceptance` chain: log
   `process.getActiveResourcesInfo()` filtered of the usual (`TTYWrap`, `Timeout`...) only when something
   unusual remains (names the leaker in the log), then `process.exit(process.exitCode ?? 0)`.
   `process.exit` closes the leaked tar's stdin, so tar and gzip end. Put the logic in a small testable module
   (for example `test/shared/runnerExit.ts`: `finishRun({exitCode, activeResources, exit, log})`) so the unit test needs no process.
   Optional extra, if the owner wants the cause removed and not only masked: a `codeExecutablePath()` that
   resolves the download once, with a bounded wait, and kills a leftover `tar` child it spawned; not
   worth it, the third-party function does not expose the child. Also pin nothing: do not patch node_modules.
B. `test/shared/launchWatchdog.ts`: add `launchDeadline`-independent exit check. When `rootPid()` is given and
   that pid is no longer alive (`process.kill(pid, 0)` throws ESRCH) and the launch promise is still pending at the
   next poll, fire with `LAUNCH LOST: <name>: the VS Code process <pid> exited ...`. Note the reload
   campaign: `child.kill()` in its own `finally` also ends the pid, but then the launch promise settles within
   ms, so a one-poll grace (fire only if gone on two consecutive polls, or when `launch` is still pending after
   `pollMs`) avoids a false fire.
C. A step label for the campaign: add an optional `progress?: () => string | undefined` to `LaunchWatchdogOptions`;
   `describeHeartbeat` becomes `describeProgress(heartbeat, options.progress?.())`, so a campaign without
   heartbeat prints `last campaign step: <step>` instead of "no heartbeat was ever written (the suite did not start)".
   `runReloadCampaign` gets an optional `onStep(step: string)` callback (like `onSpawn`), called at: connecting the
   browser, workbench page, viewport/ready, window focus, preview open, each `capture` (name), `Reload Window`,
   close/reopen, palette mode checks. `runWatchedReloadCampaign` keeps the last step in `launch.step`.
   Thresholds stay in `hangWatchdog.ts` (nothing to add there beyond maybe the 5 s grace if named).
D. Unit tests (no vscode): `test/build/hangWatchdog.test.ts` already imports `launchWatchdog`; add cases there or a new
   `test/build/launchWatchdog.test.ts` with a real child process (`node -e "setTimeout(()=>{},1e5)"` killed
   from the test) and `pollMs: 20`, `screenshots: false`, `dumpRoot` in a temp dir, `log` captured.

Risks of section 5: `process.exit` right after the manifest write is safe (sync `writeFileSync`); do not
exit before `finally` blocks of launches (they are done by then: `main()` awaited). `SwRS-MDOKFSTUDIO-LIFE-170#S3/S4`
mark `runReloadCampaign` (`@tests_req` in reload-suite.ts): keep the markers if the function is edited.

## 3. Map: sections 1 to 4, 6, 7 (worktree state, base origin/main)

Section 1, the launches:
- `test/shared/trustedParts.ts` lines 98-121 `integrationLaunches`: today `isPart2` filter, part 1 = everything else.
  Doc comment (lines 94-97) says "two". Part 3 = `scroll, untrusted, standalone, reverse-migration, reload`
  in full-run order; part 1 = trusted launch 1 only; part 2 = trusted launch 2 only. Note: the `trusted` and
  scoped (`--trusted-only`) paths call it with `part` undefined; a `STUDIO_REAL_INPUT_SCENARIO` run has a single
  trusted launch with `part undefined` (`trustedLaunch(undefined)`): with `--part 1` and a scenario set, today
  part 1 returns that launch; keep that sane (filter by `launch.part === "1"` would drop it; decide: a scenario run
  has no CI part, so ignore part there or keep it in part 1).
- `test/shared/runnerArgs.ts`: type line 29, `partArgument` (lines 56-62: refusal text; also the "Write the part as
  `--part <1|2>`" message at line 58 and the comment at line 15 and line 28).
- `test/integration/run-tests.ts` line 241 `...(args.part ? { part: args.part } : {})` already works for "3".
- Tests: `test/build/trustedParts.test.ts`, `test/build/runnerArgs.test.ts` (grep `part 2`, `needs 1 or 2`).

Section 2, justfile: line 513 `ci-integration PART=""` (usage text at line 519), comment above (line ~507), line 548
comment of `ci-hang-dump` ("integration" and "acceptance"). `just preflight` calls `just ci-integration` at line 705
(no part, unchanged). Test: `test/build/test_ci_parts.py`.

Section 3, `.github/workflows/ci.yml`: line 10 `heavy` description, lines 374-378 comment, `matrix.part` of
`integration` (near line 380-392), artifact output line 391, stress comment 485-493, step "Run the stress rounds" line 525
(add `timeout-minutes: 25`), then new "Collect hang diagnostics" (`if: always()`, `just ci-hang-dump`), then the existing
upload (line 533). Mirror `acceptance` (lines 469-476) for the hang dump step. Test: `test/build/test_workflows.py`
(acceptance check near line 996, stress step near line 1022).
  Note on `ci-hang-dump` in `stress`: `ci-stress` writes `out/reports/`; the dump path is
  `out/reports/e2e/hang-dumps/post-step`, the upload path is `out/reports/`, so it is included.

Section 4:
- `scripts/merge-integration-parts.mjs`: line 1 and 7-11 comments, `ARTIFACT` regex line 27 `[12]` to `[123]`,
  `PARTS` constant, messages at 72-74 take the part number already.  Test: `test/build/mergeIntegrationParts.test.ts`.
- `scripts/select_e2e_run.py`: line 50 `INTEGRATION_PARTS`, 52 `INTEGRATION_ARTIFACT`, 59 `REQUIRED_JOBS`, `required_bases`
  line 141-145 (the pre-first-split fallback: Q1), messages lines 97-105. Test: `test/build/test_select_e2e_run.py`.
- `.github/workflows/pages.yml` line 132 comment. `pages.yml` fallback step unchanged.
- Not in the spec: `scripts/e2e-campaign.mjs` (only a comment, no change), `test/integration/review-index.ts`
  (matched grep: check the `part` wording when editing), `test/build/test_visual_parts.py` and `test/visual/*` are the
  visual job's parts (no change).

Section 6, `test/integration/realInput/run.ts` (392 lines, `run()` from line 211):
- 94 `await scenario...` call sites in the file; the default run is lines ~268-345: about 46 straight calls plus
  `for (const replay of QA210_REPLAYS)`, `for (const gap of [scenarioImagePaste, scenarioFigureInsert])` and a
  `withIncrementalUpdates(false, ...)` wrapper (each loop iteration or array member needs its own name).
- The `single` table (lines 225-262) already has keys; names for scenarios not in it must be invented in kebab case
  and kept unique. Several single keys group two scenarios (`table-stale-render`, `table-grid-paste`,
  `table-row-tokens`): the default run calls them separately, so give each call its own name (the CR says "key if it
  already has one"; for grouped keys decide per call).
- Helper: `async function logged(name, scenario: () => Promise<unknown>)` in a new no-vscode module, for example
  `test/shared/scenarioLog.ts` (unit-testable with injected `log` and `now`). The `only` single-run path
  (line ~265) uses it with the table key.
- Count check for the CI evidence: the number of `passed:` lines must equal the number of helper calls; a unit test can
  count them by running the default list is not possible (vscode); instead export the list of names as a const
  array used by the run, test its uniqueness and kebab case.
- Mind `STRESS_SCENARIOS` (line 83), `runStress` lines 123-139: lines `PASS stress` stay untouched.

Section 7, docs: `.agents/guidelines/ci.guidelines.md` (rules 11, 13, recovery item 4, rule 16 on diagram),
`docs/how-we-test.md`, `AGENTS.md` line 97, `CONTRIBUTING.md` (~364-365, ~890 and grep `integration (2)`),
`.agents/guidelines/release-process.guidelines.md` (67, 96, 168), `requirements/tiers/swrs/rendering-core/SwRS-MDOKFSTUDIO-CORE-076.md`
(87, 127-129, 133, 196), `requirements/tiers/log.md` (dated entry). No SwRS holds the heavy jobs' timeouts or hang dump
(`grep timeout-minutes|hang dump` in `requirements/tiers/swrs` found none): put the stress hang dump in CORE-076.
`docs/releases-notes/2026-11-13-v1.8.0/...` mentions the parts: history, do not edit.
Also grep the old value: `grep -rn "integration (2)\|two parts\|1|2\|needs 1 or 2" ` over the files above before closing.

## 4. Risks / values derived

- `report` job and `needs.integration.outputs.artifact` pattern `e2e-integration-*-attempt-*` already covers part 3.
- Visual job / `e2e-campaign.mjs` 'stages started apart' limit: three parallel parts do not change it.
- `STUDIO_LAUNCH_TIMEOUT_MS` / `launchDeadlineMs()` per launch: unchanged. Part 3 holds five launches in one 20-minute
  test step: scroll 122 s plus untrusted, standalone, reverse, reload; expected well under 20 min, but the first
  measure only comes from CI (evidence plan).
- With three parts, part 1 and 2 each download VS Code, as before; part 3 does too. Without a `.vscode-test` cache, the
  abort/retry leak (section 1) appears more often. The explicit exit is therefore the item that protects D7's three runs.
- `just ci-integration` with no part must keep running every launch locally (scoped `--part` absent).

## 5. Questions for the user / Chief of Staff

- Q-new. The spec's section 5 premise is wrong (the campaign passed; the runner stayed alive on a leaked `tar` of an
  aborted VS Code download). Decide: (a) re-scope D4 to "the runner exits when every launch ended, and logs what held it",
  plus the two hardening items B and C kept small; or (b) keep the spec as written. Recommendation: (a). It needs the
  spec's section 5 and the `reload-campaign-watchdog-misses-hang` wording amended; D3's absorbed flake is untouched.
- Q-cache. Add an `actions/cache` of `.vscode-test` keyed on the VS Code version? It removes 3 x 390 MB downloads and the
  leak trigger, but is a CI change outside the spec (rule 9/12 would prefer a cause fix). Out of scope unless asked.
- Q1 and Q2 of the spec stay with the Chief of Staff.

## 6. Evidence plan

Kind of change: CI structure and test-runner behaviour (no UI, nothing to screenshot). Technique: unit tests, the shipped
`ci.yml`/`justfile` read by Python tests, and the real CI logs and artifacts (the project's CI rules 9, 12 and 16 apply).

Before and after:
- Section 5 root cause, before: the log lines and `ps.txt` of run 43075537311 quoted above (already collected; the PR
  body can cite the run id and job id). After, local: a unit test of `finishRun` showing exit is called with the run's exit
  code and the leftover handle names are logged; an optional manual repro on Windows or Linux: a script that spawns
  `tar -xzf -` with an open stdin as a child, then calls the runner's exit helper, shows the process ends (command output
  captured in the PR, not committed).
  After, CI: three heavy dispatches `-f heavy=true -f gallery=false` (D7): per run the id, each leg's duration, part 1's
  trusted launch duration, and the absence of `LAUNCH TIMEOUT`; to prove the exit fix, the log's last line of each
  integration leg is followed by the step's end within seconds (compare step end time with `integration-manifest.json`
  `completedAt`). `gh run view <id> --json jobs` gives the durations.
- Watchdog hardening B/C: unit tests (child exits while pending: fails at next poll with the step; deadline message names the step).
- Section 6: unit test of the helper's two lines and the unchanged rethrow; CI log of `integration (2)` counted with grep
  `passed: real-input/` against the exported name list.
- Sections 1-4, 7: the unit and Python tests listed in the spec; `just check`, `just requirements-update`, `just requirements-lint`
  (Windows runs static stages only; `just preflight` is partial on Windows).

Cannot be shown locally: the real `integration (n)` timings, the stress hang-dump step running, the gallery and site built from
three parts (needs the default-`gallery` dispatch, Q2), and the aborted-download leak itself (a network abort; it is only
reproduced in CI or with a fake server). The fix is proven by absence over three runs, which is weak against a flake that
occurred once in 3 weeks; say so in the PR rather than claim it closed (D3, rule 12).
