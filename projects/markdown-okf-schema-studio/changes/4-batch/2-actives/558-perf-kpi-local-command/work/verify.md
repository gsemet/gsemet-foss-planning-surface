# CR-558 verification

Head: 253ce719ae7c353bc32e4a1a8157d2b271524c3b

Windows 11, VS Code 1.149.0, one test window at a time, 2026-12-07. Base for the before:
73b10426d4e2f326a090127a1b3c876823a8a6a8. Excerpts are in `verifier/evidence/` (home folder shown
as `~`). Every claim below was judged at 253ce71 unless it names the base.

Summary: every behaviour claim of the specification, as narrowed by `02-answers.md` answer 4,
holds. The verdict is NOT VERIFIED because of the posted PR description only (claims D1 and D2).

## Behaviour claims

### B1. Locked screen: exit 3, no launch. PASS (253ce71)

Command: `STUDIO_SCREEN_LOCKED=1`, `just perf-kpi` (`locked.txt`).
Output: `exit=3 seconds=0`; `perf-kpi: screen locked, ... the real VS Code tests did not run.`;
`out/reports/perf`, `e2e` and `probe` absent before and after; 0 `Code.exe`.

### B2. `just perf-kpi` on Windows. PASS (253ce71)

Command: `just perf-kpi` (`perf-kpi.txt`, `kpi-summary.txt`).
Output: exit 0 after 261 s; three launches;
`comment-selection: median 8.75 ms, maximum 40 ms, ratio 0.22 (met) [42 samples]`;
`comment-create: median 426.8 ms, maximum 1170 ms, ratio 0.36 (met) [27 samples]`;
`ci-perf: passed (compared, maximums not enforced)`; `perf-kpi: done`.
`kpi.json`: commit 253ce71..., `machine.os` `win32`, `launches` 3. `launch-1/launch-manifest.json`:
`status` passed, `dirty` false.

### B3. The command leaves the other reports alone. PASS (253ce71)

Command: SHA-256, size and write time of every entry of `out/reports/{e2e,acceptance,visual}` before
and after B2 (`reports-listing.txt`).
Output: 20 lines before, 20 after, 0 differences; `e2e` (12 files) and `acceptance` (1 file)
unchanged; `visual` absent stays absent.

### B4. `npm run test:acceptance` passes. PASS (253ce71; before at 73b1042)

Command: `npm run test:acceptance` (`acceptance.txt`, `base-acceptance.txt`).
Head: exit 0; `trust-security.acceptance` (13 s), `.restricted` (5 s), `.vsix` (29 s) all
`ACCEPTANCE passed`.
Base: exit 1; `STEP failed: trust-004-s1-local-image (30810 ms)` and
`STEP failed: trust-001-s1-restricted-edit (30238 ms)`, both `Last seen: undefined`.

### B5. The reported scroll-sync assertion passes. PASS (253ce71; before at 73b1042)

Command: `npm run test:integration` (`integration.txt`, `base-integration.txt`).
Base: exit 1, `STEP failed: scroll-sync-suite (745 ms): the fixture must support inline edits`.
Head: exit 1, 10 `PASS scroll E2E`, then
`STEP failed: scroll-sync-suite (85475 ms): source editor targets the scroll fixture`
(`c:\...` against `C:\...`). The reported assertion is at line 434 of the compiled suite, before the
loop that printed the 10 passes (line 561 onwards), so it ran and passed.
Where the run stops: that second assertion, in the first suite. Nothing after it ran. This failure is
outside the bar (answer 4).

### B6. The textMate worker error is gone. PASS (253ce71; before at 73b1042)

Command: search for `dynamically imported` in the run logs; `dir /s /b` of the worker file.
Output: 2 lines in the base acceptance log, 1 in the base integration log, 0 in the four head logs
(acceptance, integration, perf-kpi, launch timeout). Worker path 267 characters under the base
worktree's `.vscode-test`, 219 under `%LOCALAPPDATA%\studio-vscode-test`.

### B7. A launch past its deadline is dumped and closed. PASS (253ce71)

Command: `STUDIO_LAUNCH_TIMEOUT_MS=25000`, `node out/test/integration/run-tests.js --scroll-only`
(`launch-timeout.txt`).
Output: exit 1 after 28 s; `LAUNCH TIMEOUT: scroll-sync-suite.js exceeded its 25000 ms deadline`;
`HANG DUMP written: .../20261207T001924108Z-scroll-sync-suite`; `dump-errors.txt` `none`;
`ps-vscode.txt` 10 `Code.exe` processes, `ps-forest.txt` 311 lines. Afterwards the CIM query finds
0 processes naming `studio-7e6dfd6e-d-ZP2mSu`, 0 of the 10 dumped pids alive, 0 `Code.exe`.
Also seen: `EPERM` removing that user-data folder, which stays in `%TEMP%` (listed in Known gaps).
Cause at the base: Git for Windows' `ps -A -o pid=,ppid=,args=` answers `ps: unknown option -- A`.
The hang itself was not reproduced at the base (it would leave a window open).

### B8. Unit and justfile checks on Windows. PASS (253ce71)

Commands: `node --test` of `hangWatchdog`, `runnerArgs` and `runIsolation` tests (`unit.txt`);
`uv run --no-sync python -m pytest test/build/test_perf_workflows.py test/build/test_workflows.py
-k "perf_kpi or preflight"` (`pytest.txt`).
Output: 44 tests, 44 pass, 0 skipped (the Windows list parser, `processTree`, the real CIM list, the
workspace definition, the `/tmp` check among them); 15 passed.

### B9. No `/tmp` literal left where the specification names it. PASS (253ce71)

Command: `git grep -nE "[\"'\`]/tmp" -- test/integration test/shared`.
Output: no hit in `run-tests.ts`, `scroll-sync-suite.ts`, `previewEditing.test.ts`. Left:
`reload-suite.ts:116`, `shortTemporaryRoot()` itself, and two comments.

### B10. Linux proof (read on the forge). PASS (253ce71)

Command: `gh run view 47719148970`.
Output: `workflow_dispatch`, `headSha` 253ce71..., `success`; `integration (1)`, `integration (2)`,
`acceptance (trust-security)`, `stress (1)`, `stress (2)`, `perf`, `static`, `static-windows`,
visual jobs, `security`, `report`, `gallery`, `checks` all `success`.
`gh pr checks 630`: every check that ran passes; the heavy-only jobs are skipped on the PR.

### B11. Gate. PASS (253ce71)

`work/gates/preflight-253ce719.log`: `check: passed`, `ci-static: passed`,
`security-scan: passed for commit 253ce719...`, the new Windows skip line. `$CHANTIER handoff
CR-558` shows it as the last gate log (its "long gate passed" box is unticked: no named gate).
`out/reports/check/unit.log`: 6025 tests, 6021 pass, 0 fail, 4 skipped; `release-tests.log`: 583
passed. Not run again here.

### B12. Scope. PASS (253ce71)

Command: `git diff --name-only origin/main..HEAD -- src requirements CHANGELOG.md package.json`.
Output: 0 files. 18 files changed: tests, `justfile`, three documents. `CONTRIBUTING.md` says that
`npm run test:integration` has known failures on Windows. Both commits end with `Assisted-by:`.

## PR description (posted text, updated 2026-12-07T00:12:34Z, same as `work/pr-body.md`)

The CI boxes that were missing earlier are now posted and match B10. The listed changes match the
diff. The cause table matches B4 to B7. "Review at cf61084 plus ... 253ce71" matches the log
(`r2 approved at cf61084..., committed as 253ce719`). No image; Impacts says "No visual change".

### D1. A proof in the description names no SHA. FAIL (253ce71)

Command: `gh pr view 630 --json body`.
Output: the KPI table (10.45 ms, 451.1 ms) and the whole "Windows runs, one VS Code window at a
time:" list name no SHA. Their source, `evidence/r2-windows-evidence.txt`, says
`Head cf61084f plus the uncommitted round 2 changes`.
The results themselves reproduce at 253ce71 (B2 to B7), so the fix is text only: name 253ce71 on
that list and on the table (figures of this pass at that head: 8.75 ms and 426.8 ms).

### D2. Statements with no proof in this file, the gates or `evidence/`. FAIL (253ce71)

Found only in `work/coder/r1.md`, not run in this pass (the integration run stops before them):
- Known gaps: "then a block navigation assertion";
- Known gaps: the real input suite's "Timed out waiting for the first block to reach the buffer"
  "(also before)";
- Known gaps: the standalone export and outside-root link checks and their drive-letter case;
- Autonomous decisions: "with the whole temporary folder the extension host became unresponsive".
To mark `UNVERIFIED` or narrow. The third sentence also reads as if both checks "prove nothing";
the Coder's note says that of the link check only, and `standalone-suite.ts:86` is a plain
`assert.equal`, which would fail rather than pass emptily.

Proved from Known gaps: the drive-letter stop (B5), `EPERM` (B7), the reload suite's `/tmp` (B9).
Other description claims: "fail on the previous code": the base has no `parseWindowsProcessList`,
`fixtureRoot`, `trustedWorkspaceDefinition`, `vscodeCachePath` or `acceptanceModulePath`
(`git grep` at `origin/main`: 0 files each) and no `perf-kpi` recipe; the base tests were not run.
VS Code cache: `du -sh` gives 1.1G; `just clean` removes only the checkout's `.vscode-test`.

## Not part of the verdict, for the Driver

- `02-answers.md` answer 4 says the other failures are filed apart. A search of
  `changes/` (without done, archive and trash folders, and this CR) for their messages finds no
  filed item yet.
- Left in `%TEMP%`: `studio-7e6dfd6e-{d,w,x}-*` (this pass, B7) and `studio-3abf5494-{d,w,x}-*`
  (an earlier run). `C:\tmp` was not removed or renamed.
- No VS Code window, no process of this worktree and no background task is left; the base worktree
  is removed; `git status` of the CR's worktree is clean.

NOT VERIFIED
