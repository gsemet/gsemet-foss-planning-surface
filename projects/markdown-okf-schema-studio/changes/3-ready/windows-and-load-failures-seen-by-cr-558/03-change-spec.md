# Windows real-window and load failures left by CR-558

## Goal

The owner, 2026-12-07: "Fix ces problèmes Windows". These are the Windows problems that CR-558
(PR 630, merged into `main` as 0577cefc) found and did not fix. On a Windows development machine,
the real VS Code window suites and `just check` must work, and a check must prove on Windows what
it proves on Linux. Each item is fixed with evidence. An item marked `UNVERIFIED` in CR-558 is
reproduced first; one that does not reproduce is reported as "not reproduced", never "fixed".

Every change follows `.agents/constitution.md` and `AGENTS.md` of the repository
(`C:/Users/gaeta/Projets/markdown-okf-schema-studio`). Section 3 of the constitution: an assertion
keeps its intent (the pull request says why one changes), and a behaviour fix comes with a test
that fails on the previous code.

Base: `origin/main` (CR-558 changed the same harness and is merged; answer 4).

## Sources

- CR-558 coder round 1, "To file apart" a to g, and the PR 630 body, "Known gaps"
  (planning surface, `changes/4-batch/3-done/558-perf-kpi-local-command/work/coder/r1.md` and
  `work/pr-body.md`).
- CR-558's failed gate log `work/gates/preflight-15489320.log` and its Verifier's
  `work/verify.md` (B11) with `work/verifier/evidence/watchdog-alone.txt`.

## What changes

Line numbers are those of `main` at 0577cefc.

### 1. Drive-letter case in path comparisons (scroll-sync, standalone export, outside-root links)

On Windows, VS Code spells a file URI's `fsPath` with a lower-case drive (`c:\...`), while
`path.join(os.tmpdir(), ...)`, `fs.mkdtempSync` and `fs.realpathSync` give `C:\...`. A plain `===`
or `assert.equal` between the two then fails, or, in a "must not be open" check, always passes.

Places found (the coder searches `test/integration` for every other `fsPath` compared with a
path built by Node, and treats each one the same way):

- `test/integration/scroll-sync-suite.ts` line 381:
  `assert.equal(visibleSource[0].document.uri.fsPath, filePath, "source editor targets the scroll fixture")`,
  with `filePath` from `fs.mkdtempSync(path.join(fixtureRoot(), "studio-scroll-"))` (line 289).
  Today `npm run test:integration` on Windows stops here (PR 630 Known gaps, first bullet).
- `test/integration/standalone-suite.ts` lines 86, 108 and 117:
  `assert.equal(<preview>.outputDirectory, directory)`, `directory` from `fs.mkdtempSync` (line 52).
  `UNVERIFIED` in CR-558: reproduce first. `outputDirectory` comes from the product
  (`src/session/features/rendering.ts`, exposed by `src/host-vscode/testHooks.ts`).
- `test/integration/previewEditing.test.ts`:
  - line 220: the outside-root link waits for `activeTextEditor.document.uri.fsPath === expectedOutsidePath`,
    with `expectedOutsidePath = fs.realpathSync(outsidePath)` (line 1157);
  - lines 283-287 ("a filename-stem link that became ambiguous must remain blocked") and 300-305
    ("a bundle link whose symlink escaped at click time must remain blocked"):
    `visibleTextEditors.some((editor) => editor.document.uri.fsPath === <path>)` must be `false`.
    With different drive spellings this is `false` even when the file is open, so on Windows these
    two checks prove nothing (`UNVERIFIED` in CR-558: reproduce first).

The change:

- One pure helper in `test/shared/` (no `vscode`), unit-tested, that says whether two file-system
  paths name the same file on a given platform: on `win32`, the drive letter compares without case
  (and the separators are normalised); elsewhere, the paths compare as they are. Each place above
  compares through it. The comparison's intent stays the same; each changed assertion keeps its
  message.
- A check that proves nothing on Windows is made to prove something (answer 1): for the two
  "must remain blocked" checks, the evidence includes one local Windows run, not committed, where
  the block is removed or the path is made to be opened, and the check then fails.
- If the product, not the test, is wrong (for example `outputDirectory` should keep the document's
  real spelling), it is fixed in the product with its SwRS update (see "Requirements"; answer 3).
  The pull request says which case each place was, with the evidence.

### 2. Real input suite: "Timed out waiting for the first block to reach the buffer"

`UNVERIFIED` in CR-558 (seen at its base and after its change, on Windows only). The wait is in
`scenarioInsertBlocksFromPreview` (RI-T28) of `test/integration/realInput/renderPatching.ts`
line 554; its error already appends the buffer text. It runs in integration part 2
(`node out/test/integration/run-tests.js --part 2`, or `--trusted-only`).

The change: reproduce on Windows and read the printed buffer. Then:
- a test fault (for example key input over CDP that Windows delivers differently, or a wait that
  starts too early): fix the test, without lengthening a wait to hide it;
- a product bug (the typed block does not reach the document on Windows): fix it in the product,
  with a test that fails on the previous code and the SwRS update (answer 3);
- not reproduced: say so in the pull request, with the commands and their last lines.

### 3. `EPERM` removing temporary folders after a forced launch timeout

After a launch passes its deadline and the watchdog kills VS Code, removing the run's folders fails
with `EPERM`, and the user-data folder stays in `%TEMP%` (CR-558: `studio-a99da7aa-d-*`,
`studio-ba8ce300-{d,w,x}-*`). Once, in `standalone-suite.ts`, the `EPERM` of the `finally` removal
(line 146) hid the suite's real failure.

Removals concerned: `createRunDirectories(...).dispose()` in `test/shared/runIsolation.ts`
(lines 115-116), the workspace directory removals of `test/integration/run-tests.ts` (lines 144
and 188, and any other `fs.rmSync` of a launch's folder there), and `standalone-suite.ts` line 146.

The change: these removals retry (`maxRetries` with a `retryDelay`, as the Chromium page helpers of
`test/page/` and CR-567's clip-kit fix do). A removal that still fails after its retries keeps
failing. The evidence is a forced `LAUNCH TIMEOUT` on Windows (as CR-558 did with `--scroll-only`
and a 25000 ms deadline) that leaves no `studio-<tag>-*` folder of that run in `%TEMP%`.

### 4. Reload suite still uses `/tmp`

`test/integration/reload-suite.ts` line 123: `fs.mkdtempSync("/tmp/studio-reload-")`. On Windows
Node resolves it to `\tmp` on the current drive, so it fails on a machine without `C:\tmp`, and the
folder (used as the second workspace folder and for `profile`) gets no drive letter.

The change: the folder is made under `shortTemporaryRoot()` from `test/shared/runIsolation.ts`
(Linux and macOS keep `/tmp`; the short root matters for macOS socket paths under `profile`). After
it, `git grep -nE "[\"'\`]/tmp" -- test/integration test/shared` finds no path literal (the comment
in `realInput/qa210Replays.ts` line 266 is text, not a path). The `@tests_req SwRS-MDOKFSTUDIO-LIFE-170`
markers stay where they are.

### 5. Hang watchdog, integration-run-end and check-runner tests time out under load

In CR-558's first `just preflight` at 1548932, on a heavily loaded Windows machine, `just check`
failed:
- 4 unit tests: `test/build/hangWatchdog.test.ts` ("CR 173: the hang dump writes the processes ..."
  — `heartbeat.json missing from dump-errors.txt, summary.json`; "CR 173: without a root pid the
  watchdog kills the launch found by its user-data directory ...") and
  `test/build/integrationRunEnd.test.ts` ("CR-550: a launch whose root process is gone on two polls
  ...", "CR-550: a root process missing on one poll only ..."), each taking 29 to 99 s; the hang
  dumps of the log say "2 part(s) failed";
- 6 tests of `test/build/test_check_runner.py`, each a `subprocess.TimeoutExpired` after its
  `timeout=120` (`run-steps.sh` and `just ci-static` runs).

The three files pass alone (23 of 23, 18 passed), and the next `just preflight` passed. The
suspected cause, not proved: the Windows PowerShell CIM process query of `test/shared/hangDump.ts`
(`PROCESS_LIST_TIMEOUT_MS` 20 s on `win32`) is slow on a loaded machine, and the tests wait on
real time.

The change: reproduce under load (for example `just check` while another `just check` or a CPU
load runs; the pull request names the method and its result), show the cause from the logs or the
code, and fix that cause so the tests no longer depend on machine load. If a test needs no real
process query, it gets none. If the load failure does not reproduce, the pull request says so.

## Requirements

- Test-only changes keep the `@tests_req` / `@accepts_req` markers where they are.
- A product bug found (answer 3) is fixed with its SwRS updated (or a new one with `okfreq new`), a
  test that fails on the previous code, a dated entry in `requirements/tiers/log.md`, then
  `just requirements-update`.

## Out of scope

- The extension's frontmatter stem index walking the top folders of `/tmp` (19 times in integration
  run 47681488607, `MarkdownStemIndex.build` in `src/core/frontmatter/stemIndex.ts`): not fixed
  here. The pull request leaves a note in its Known gaps (answer 5).
- The flaky tests CR-567 covers (`trust-001-s1-restricted-edit`, `preview-editing` link fragment
  timeout, `stock-coexistence`, clip-kit `makeRepository`, `commentInContainerInChromium`;
  answer 5).
- Any CI job, matrix or retry setting.

## Evidence

- On Windows, one VS Code window at a time, at the final head: `npm run test:integration` and
  `npm run test:acceptance`, with their last lines quoted. Each item 1 to 4 that was reproduced
  passes there. A suite still red names its failing step and why it is outside this change.
- Item 1: the "before" failure of each reproduced place, the unit tests of the path helper (a
  lower-case and an upper-case drive, and a Linux path where case still counts), and the forced
  local run showing each "must remain blocked" check now fails when the file is opened.
- Items 2 and 5: the reproduction (or "not reproduced"), the cause shown, and the run after the
  fix. Item 5 after the fix: the same load method, `just check` passes.
- Item 3: the forced launch timeout and the `%TEMP%` listing after it (folder names only).
- Item 4: the `git grep` above with no hit, and `node out/test/integration/run-tests.js --reload-only`
  passing on Windows.
- Linux proof of the harness changes: a heavy run on the branch
  (`gh workflow run ci.yml --ref <branch> -f heavy=true`) with the integration, acceptance and
  stress jobs green.
- The pull request has one line per item: fixed (cause shown, test fault or product bug), or not
  reproduced.
- `just preflight` passes (on Windows, its static and security stages; CI runs the others).

## Questions for the Chief of Staff

1. Scroll-sync: CR-558 saw that once line 381 is patched, the suite fails further on, in
   `runBlockNavigation` (`assert.equal(await anchorButton.isDisabled(), true)` gets `false`, about
   line 201), cause not investigated. Is that failure in this change (diagnose it, fix it if test
   fault or product bug), or only reported?
2. Item 5: if the cause is shown to be slowness only (the work is correct, just late), may a test's
   timeout be raised, with the measured time quoted, or must the test stop waiting on real
   processes?
3. Two other CR-558 findings are not in answer 1: the intermittent `ENOTEMPTY` removing real-input,
   drop-files and blank-lines fixtures (`rmSync` without retries in `dispose`), and the `UNVERIFIED`
   "extension host unresponsive with the whole temporary folder as workspace folder" (the reason for
   `%TEMP%\studio-fixtures`). In this change, or left out?
4. Item 3: when the removal after a failed suite still fails after its retries, should its error be
   added to the suite's own failure instead of replacing it (as happened once in
   `standalone-suite.ts`)?
