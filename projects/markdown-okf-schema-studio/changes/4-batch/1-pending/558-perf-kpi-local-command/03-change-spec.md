# Local performance KPI command, and real-window tests on Windows

## Goal

The owner wants to compare, on his own Windows development machine, the real-window performance
KPIs that CI enforces: one local command, `just perf-kpi`, that runs the same campaign as the CI
`perf` job and shows each score next to its CI maximum, without failing on a maximum.

That command needs the real VS Code window tests to work on this machine, and today they do not:
`npm run test:integration` and `npm run test:acceptance` fail on Windows, on `main` too (the CR
`local-integration-acceptance-fail-on-windows`, merged into this one). So this CR first diagnoses
and fixes those failures, then adds the command. CI guideline rule 13 asks both runs locally before
a change to the extension host, the webview or the real-window tests: after this CR, the owner's
machine can give that proof again.

Written against main 8d44f0bf, on top of CR-518 `perf-kpi-real-window-tests` (in batch, not merged).

## Sources of the decisions

This CR has no grill of its own (no `01-intent.md`, no `02-answers.md` in its folder). Its decisions
come from:

- `intake/request.md`: the owner-approved plan of 2026-12-06 (wave 3).
- CR-518's `02-answers.md` (`changes/4-batch/2-actives/518-perf-kpi-real-window-tests/`), whose
  local and Windows part was split out to this CR by the update of 2026-12-06 and by the Chief of
  Staff's answer 1 of that day.
- The request of `changes/3-ready/local-integration-acceptance-fail-on-windows/intake/request.md`,
  merged into this CR by the plan.
- CR-518's earlier specification (planning surface commit 2b86bac27, lines 181-218 and its Windows
  evidence), which the request points to. Its findings were checked again on main 8d44f0bf (see
  "What the code says today").

## Decisions

1. Split from CR-518 (request): this CR is the local command that runs the real-window KPI campaign
   on a Windows development machine for comparison. It depends on CR-518 (now CI only) and is
   based on a head where CR-518 is merged.
2. Where it runs (CR-518 answer 3, "C. Les deux"): CI carries the maximums; a local command serves
   to compare.
3. Locally, compare, never fail on a maximum (CR-518 answer 8, "A. Comparer"): the maximums hold
   for the CI runner only.
4. Windows included (CR-518 answer 10, "B. Windows dès batch-09", and the Chief of Staff's reading
   under it): `just perf-kpi` runs on Windows too. The question was about that command only.
5. The whole local command moves here (the Chief of Staff's answer 1 of 2026-12-06 in CR-518):
   all of `just perf-kpi`, on every system. CR-518 keeps `just ci-perf compare` and its run in
   `just preflight` on Linux and macOS.
6. One entry per purpose (CR-518 answer 7, "A. Les remplacer"): no second campaign; `just perf-kpi`
   reuses `just ci-perf compare`, it does not measure on its own.
7. Merge (request): `local-integration-acceptance-fail-on-windows` is merged into this CR, since the
   same real-window infrastructure must work on this machine first.
8. Diagnose that first (request): the first work of the CR is the diagnosis of the Windows failures,
   before the command.
9. Budget (request): 3 rounds.
10. `just preflight` on Windows still runs the static and security stages only (CR-518 decision 9,
    unchanged by the split; answer 10 left the other real-window stages on Linux and macOS).

## What the code says today (main 8d44f0bf, read-only)

The failures reported by CR-537's Driver (2026-12-02, origin/main f9a111d9, VS Code 1.149.0,
Windows 11):

- Integration, part 1: `STEP failed: scroll-sync-suite: the fixture must support inline edits`,
  preceded by `Failed to fetch dynamically imported module ... textMateTokenizationWorker.workerMain.js`
  in the VS Code log.
- Acceptance: `trust-004-s1-local-image` (`test/integration/acceptance/trust-security.acceptance.ts`)
  and `trust-001-s1-restricted-edit` (`trust-security.restricted.acceptance.ts`) time out after 30 s;
  the `trust-security.vsix` group passes.

Leads found by reading, none proved by a run:

- `/tmp` in the launcher. `runScenario` of `test/integration/run-tests.ts` creates the workspace
  directory with `fs.mkdtempSync(path.join("/tmp", ...))` and writes `{ "path": "/tmp" }` as the
  second folder of `liveview.code-workspace`. Node resolves `/tmp` to `\tmp` on the current drive.
  On a normal Windows machine that folder does not exist and `mkdtempSync` fails before VS Code
  starts. On the owner's machine `C:\tmp` exists (dated 2026-12-02, the day of the report), which
  would explain why the launches started.
- The scroll-sync assertion. `test/integration/scroll-sync-suite.ts` writes its fixture under
  `path.join("/tmp", "studio-scroll-")` (line 289) and asserts `restrictedReads` false (line 464).
  `restrictedReads` is true when `host.workspace.folderOf(documentPath)` finds no folder
  (`src/session/sessionFactory.ts` line 79, `src/session/previewManager.ts` line 603;
  `folderOf` is `vscode.workspace.getWorkspaceFolder` in `src/host-vscode/vscodeHost.ts`). Lead: on
  Windows the workspace folder `"/tmp"` resolves to a URI without a drive letter, which then does
  not contain `C:\tmp\studio-scroll-...`, so the fixture is outside every folder. This would make the
  assertion fail with no product fault. To prove in the diagnosis.
- `test/integration/previewEditing.test.ts` lines 273 and 288 also create directories under `"/tmp"`.
- The hang watchdog. `listProcesses` of `test/shared/hangDump.ts` runs `ps -A -o pid=,ppid=,args=`,
  and `psForest` runs `ps -eo ...` then `ps -axo ...`. Git for Windows' `ps` refuses `-A`. The
  watchdog catches the error and kills only its root pids, and a `runTests` launch has none: a
  launch that passes its deadline on Windows is reported, but its VS Code stays open. The watchdog's
  unit tests are skipped on Windows (`needsPs` in `test/build/hangWatchdog.test.ts`; CONTRIBUTING.md
  "Windows").
- The acceptance runner already uses `shortTemporaryRoot()` of `test/shared/runIsolation.ts`
  (`os.tmpdir()` on Windows, `/tmp` elsewhere) in `test/integration/acceptanceRunner.ts`; no lead was
  found by reading for the two trust timeouts. The flake the other request names,
  `trusted-suite-launch-deadline-flake`, is about the integration launch deadline in CI, not about
  30 s acceptance steps; it is absorbed by CR-550 `integration-three-parts` and is not a lead here.
- The textMate worker import failure: whether it is noise of VS Code 1.149 on Windows or a cause is
  not known; no code of this repository loads that worker.
- What CR-537's run already shows: `downloadAndUnzipVSCode` gives a Windows build that starts, loads
  the extension under development and runs suites (part 1 ran up to the scroll-sync suite). Input
  over the CDP port (`chromium.connectOverCDP`, `test/integration/realInput/harness.ts`) on Windows,
  and the `perf-547` scenario there, are still unproved.

## What changes

### Part 1: the diagnosis (round 1, first)

- On the owner's Windows machine, in the CR's worktree after `just dev`, one VS Code test window at
  a time (`.agents/guidelines/local-worktree.guidelines.md`, "App-window tests"), the Coder runs
  `npm run test:integration` (both parts) and `npm run test:acceptance` at the base, and keeps their
  last lines and the failing steps' logs and hang dumps under the worktree's `out/reports/`.
- For each failure of "What the code says today", the diagnosis names its cause, with the evidence
  (a log line, a captured value such as the workspace folders' URIs and the fixture's path seen by
  the extension host, a run with one change and its result). A lead the evidence does not confirm
  is written as such.
- The diagnosis is written in the PR's test plan and in the Driver's report. A cause that is a
  product bug (a behaviour of `src/` on Windows) is not fixed silently: see Question 2.

### Part 2: the Windows fixes of the real-window harness

What the diagnosis confirms is fixed at the cause. The changes the leads point to, each kept only
when the diagnosis confirms it, or when it is needed on a machine without `C:\tmp`:

- `test/integration/run-tests.ts`: the workspace directory and the second workspace folder use
  `shortTemporaryRoot()` instead of `"/tmp"` (Linux and macOS keep `/tmp`). The workspace definition
  is built by a pure, exported helper `trustedWorkspaceDefinition(workspaceRoot, temporaryRoot)` so
  that a unit test checks it.
- `test/integration/scroll-sync-suite.ts` (line 289) and `test/integration/previewEditing.test.ts`
  (lines 273, 288): `shortTemporaryRoot()` instead of `"/tmp"`.
- `test/shared/hangDump.ts`: on `win32`, `listProcesses` reads `powershell.exe -NoProfile
  -NonInteractive -Command "Get-CimInstance Win32_Process | Select-Object
  ProcessId,ParentProcessId,CommandLine | ConvertTo-Json -Compress"`, turned into the same
  `ProcessEntry` list by a pure, exported `parseWindowsProcessList(json)` (an array or a single
  object; a null `CommandLine` becomes `""`). `psForest` uses the same list on Windows. Linux and
  macOS keep `ps`. `process.kill(pid, "SIGKILL")` already ends a process on Windows.
- The two trust acceptance timeouts and the textMate failure: fixed at the cause the diagnosis
  finds, in the test harness when the cause is there.

The harness changes are test tooling: no SwRS is touched. A marker-carrying file that moves keeps
its markers.

### Part 3: the local command `just perf-kpi`

- `justfile`, `perf-kpi: (_require-unlocked-screen "perf-kpi")` (new), under a comment that says it
  compares the performance KPIs on this machine against the CI maximums, on Linux, macOS and
  Windows, and opens real VS Code windows. It runs `just ci-perf compare` (CR-518) and ends with
  `perf-kpi: done` when that passes, or `perf-kpi: FAILED` and exit 1 when a launch or the measure
  fails. A KPI over its maximum never fails it (decision 3): `ci-perf compare` marks it
  `OVER (CI maximum)` and exits 0.
- On a locked screen it stops with exit code 3 before any launch, through `_require-unlocked-screen`
  (`STUDIO_SCREEN_LOCKED=1` forces it on every OS). There is no lock probe on Windows, as on Linux.
- It writes nothing but what `ci-perf compare` writes: `out/reports/perf/` (`kpi.json` with
  `machine.os` `win32` on Windows, `kpi.md`, `runs/`). `out/reports/e2e/`, `acceptance/` and
  `visual/` stay as they were (CR-518, "The perf launches leave the integration stage's report
  alone").
- `ci-perf` keeps no Windows branch (CR-518); the recipes run in Git for Windows' bash and
  `{{ npm }}` calls `npm.cmd` through `fnm`. If the diagnosis shows `ci-perf` needs a Windows change
  (a path, a copy, the bundle step), it is made in `ci-perf` itself, so that CI and the local
  command stay one campaign (decision 6).
- `preflight` is unchanged on every system (decision 10), except its Windows skip line, which
  points to the command: `preflight: visual, viewer-graph, integration, acceptance, perf, report and
  gallery stages skipped on Windows; CI runs them (just perf-kpi compares the performance KPIs on
  this machine)`. This sentence is the specification's proposal, from CR-518's earlier draft; see
  Question 3.

### Guidelines and docs

- `CONTRIBUTING.md`:
  - "Windows": `npm run test:integration`, `npm run test:acceptance` and `just perf-kpi` run on
    Windows with an unlocked desktop session and one VS Code test window at a time; VS Code is
    downloaded once, or `STUDIO_VSCODE_EXECUTABLE` names a `Code.exe`; `just preflight` still runs
    the static and security stages only. The sentence that says the hang-watchdog tests are skipped
    on Windows is corrected to what stays skipped.
  - "Performance KPIs" (added by CR-518): `just perf-kpi`, the local comparison on Linux, macOS and
    Windows, next to `just ci-perf` (CI, enforces) and `just ci-perf compare` (preflight).
- `test/integration/run-tests.ts`: the comment of `localCodePath` names `Code.exe` on Windows.
- `AGENTS.md`, "Main targets": `just perf-kpi` (local comparison of the performance KPIs, real
  VS Code windows, Linux, macOS and Windows).
- `docs/how-we-test.md`, the "Performance KPIs" section CR-518 adds: one sentence on `just perf-kpi`.
- `.agents/guidelines/ci.guidelines.md`: unchanged (rule 13 already asks the local runs; rule 7 is
  about `preflight`, which does not change).

## Out of scope

- The CI `perf` job, `ci-perf`, the maximums, their SwRS and the score files: CR-518. The site
  page: CR-519 `perf-kpi-pages`.
- Running the real-window stages of `just preflight` on Windows (`ci-visual`, `ci-integration`,
  `ci-acceptance`, `ci-perf compare`, `ci-stress`), a `perf` or integration job on a Windows CI
  runner (decision 10).
- A lock probe on Windows, and a Windows equivalent of `caffeinate` in the worktree guideline.
- `reload-suite.ts`'s own temporary paths, unless the diagnosis finds them in a failure of
  `npm run test:integration`.
- The integration launch deadline in CI (`trusted-suite-launch-deadline-flake`): CR-550.
- A fix in VS Code itself; a product change in `src/` without the Chief of Staff's answer to
  Question 2.

## Evidence

- Unit (`just check`; so also on Windows in `static-windows`, and on the owner's machine):
  - `parseWindowsProcessList`: an array, a single object, a null `CommandLine`, an empty output;
    `processTree` finding a launch by a Windows user-data path (backslashes, a drive letter) in the
    command line. On `win32` only (skipped elsewhere, so proved by `static-windows`):
    `listProcesses()` returns a list holding the test's own `process.pid`.
  - `trustedWorkspaceDefinition`: the workspace folder and the second folder are under the given
    temporary root; the launcher passes `shortTemporaryRoot()`, `"/tmp"` on Linux and macOS and
    `os.tmpdir()` on Windows (checked by reading `run-tests.ts` at the head under test, not a copy).
  - The hang-watchdog tests that need no `ps` run on Windows (the `needsPs` skip narrowed to the
    tests that call the real `ps`).
  - `test/build/test_workflows.py` (or the justfile tests CR-518 extends), reading the `justfile` at
    the head under test: `perf-kpi` runs `ci-perf compare` and ends with `perf-kpi: done` or
    `perf-kpi: FAILED`; with `STUDIO_SCREEN_LOCKED=1` it exits 3 before any launch; with `ci-perf`
    stubbed to exit 1 it prints `perf-kpi: FAILED` and exits 1; the Windows skip line of
    `preflight` is the new one (if Question 3 keeps it).
- Real window on the owner's Windows machine (unlocked session, one VS Code test window at a time),
  each output's last lines in the PR's test plan:
  - the diagnosis of Part 1, before and after each fix;
  - `npm run test:integration` (both parts) and `npm run test:acceptance` pass at the final head;
  - `just perf-kpi` makes three launches, writes `out/reports/perf/kpi.json` with `machine.os`
    `win32` and both KPIs scored, prints the two KPI lines and ends with `perf-kpi: done`; a listing
    with checksums of `out/reports/e2e/` taken before and after is the same (absent stays absent);
  - one launch with `STUDIO_LAUNCH_TIMEOUT_MS` below a launch's length stops with `LAUNCH TIMEOUT`,
    leaves a hang dump whose process list is not empty, and no VS Code process of that user-data
    directory (checked with the same CIM query).
- A machine without `C:\tmp`: not tried on the owner's machine (the folder is his and is not
  removed or renamed). The unit check of `trustedWorkspaceDefinition` and a search showing no
  `"/tmp"` left in the launcher, the scroll-sync suite and `previewEditing.test.ts` stand for it, and
  the PR says so.
- Linux and macOS: `just perf-kpi` is `ci-perf compare`, proved there by CR-518; CI's heavy
  dispatch (`gh workflow run ci.yml --ref <branch> -f heavy=true`) proves that the `/tmp` and
  `hangDump.ts` changes leave the Linux integration, acceptance and stress jobs green. Its run id
  goes in the PR's test plan.
- `just preflight` at the final head (on Windows the static and security stages; CI runs the
  others).

System matrix (no agent-host or default-setting dependency):

- Windows: `just perf-kpi` and the two `npm run` suites, proved on the owner's machine.
- Linux: the harness changes, proved by the heavy CI dispatch; `just perf-kpi` through CR-518's
  `ci-perf compare`.
- macOS: no machine at hand; `/tmp` and `ps` paths unchanged there, proved by reading and the unit
  tests.

## Round budget

Three rounds (decision 9). The split is this specification's proposal:

1. The diagnosis (Part 1), then the fixes it confirms (Part 2), with their unit tests.
2. `just perf-kpi` (Part 3), the docs, the Windows real-window runs at the head, the heavy CI
   dispatch.
3. Reserve, for a review finding.

The work stops, and the Driver reports to the Chief of Staff with the evidence rather than taking
more rounds, on any of (also the specification's proposal):

- a failure whose cause round 1 does not find;
- a cause in VS Code itself, or a product bug in `src/` (Question 2);
- the screen locked or the machine not available for window runs.

## Open questions for the Chief of Staff

1. This CR has no `01-intent.md` or `02-answers.md`: its decisions above are taken from its request,
   from CR-518's answers and from the merged CR's request. Is that the grill, or should these
   decisions be recorded in this CR's `02-answers.md` first?
2. If the diagnosis finds a product bug on Windows (for example, a document under a workspace folder
   not recognised as such, so reads are narrowed), is it fixed in this CR with its SwRS, or filed as
   a CR of its own while this CR fixes only the harness?
3. The new Windows skip line of `preflight`, pointing to `just perf-kpi`: keep it, or leave CR-518's
   line as it is?
4. The bar for the merged CR: must `npm run test:integration` and `npm run test:acceptance` pass in
   full on Windows at the final head, or are only the reported failures in scope, with any other
   Windows failure found on the way filed apart?
5. The merged CR `local-integration-acceptance-fail-on-windows` stays in `3-ready`: who moves it
   (absorbed into this CR), and when?
6. CR-518 is not merged yet: this CR is planned on top of it in the stack, or waits for its merge?
