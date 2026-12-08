# CR-558 verification

Head: 15489320e9b06f61cd529a35a01591228d289d65

Third pass, 2026-12-07: the posted PR description only (body updated 2026-12-07T06:58:38Z), at the
same head as the second pass. No VS Code window and no test suite was run. Behaviour claims B1 to
B12 are the second pass's results, judged at 1548932 and carried from 1548932: the head has not
moved (`git rev-parse HEAD` gives 15489320e9b06f61cd529a35a01591228d289d65, `git status --porcelain`
empty). Second pass: after the rebase of 253ce71 onto a6209bf (one resolved `AGENTS.md` conflict),
every behaviour claim was judged again at 1548932, on Windows 11, VS Code 1.149.0. Excerpts are in
`verifier/evidence/` (home folder as `~`).

Summary: every behaviour claim of the specification, as narrowed by `02-answers.md` answer 4, holds
at 1548932, CI is green there, and the two description failures of the second pass (D1, D2) are
fixed in the posted text. VERIFIED.

## This machine's KPI figures at 1548932

| KPI | This machine (median) | CI maximum | Ratio | Result | Samples |
| --- | --- | --- | --- | --- | --- |
| comment-selection | 13.65 ms | 40 ms | 0.34 | met | 42 |
| comment-create | 447.4 ms | 1170 ms | 0.38 | met | 27 |

Other batch work was running on the machine (CPU load 17% just before the run). At 253ce71 the
figures were 8.75 ms and 426.8 ms.

## Behaviour claims (all carried from 1548932: head unchanged)

### B1. Locked screen: exit 3, no launch. PASS (1548932)

Command: `STUDIO_SCREEN_LOCKED=1 just perf-kpi` (`locked.txt`).
Output: `exit=3 seconds=0`; `perf-kpi: screen locked, ... the real VS Code tests did not run.`;
`out/reports/{perf,e2e,probe,acceptance,visual}` absent before and after.

### B2. `just perf-kpi` on Windows. PASS (1548932)

Command: `just perf-kpi` (`perf-kpi.txt`, `kpi-summary.txt`).
Output: exit 0 after 299 s; three launches;
`comment-selection: median 13.65 ms, maximum 40 ms, ratio 0.34 (met) [42 samples]`;
`comment-create: median 447.4 ms, maximum 1170 ms, ratio 0.38 (met) [27 samples]`;
`ci-perf: passed (compared, maximums not enforced)`; `perf-kpi: done`. `kpi.json`: commit 1548932...,
`machine.os` `win32`, `launches` 3; the three launch manifests `status` passed, `dirty` false.
A score over its maximum does not fail the command: `node --test out/test/build/perfKpi.test.js`,
9 of 9 pass, among them "compare mode exits 0" with `OVER (CI maximum)` (`pytest.txt`).

### B3. The command leaves the other reports alone. PASS (1548932)

Command: SHA-256, size and write time of every entry of `out/reports/{e2e,acceptance,visual}` before
and after B2 (`reports-listing.txt`).
Output: `before=20 after=20 differences=0`; `visual` absent stays absent.

### B4. `npm run test:acceptance` passes. PASS (1548932; before carried from 73b1042)

Command: `npm run test:acceptance` (`acceptance.txt`, `base-acceptance.txt`).
Head: exit 0 after 76 s; `trust-security.acceptance`, `.restricted`, `.vsix` all `ACCEPTANCE passed`.
Before, carried from 73b1042 (the base of that time; not repeated, as asked): exit 1,
`STEP failed: trust-004-s1-local-image` and `trust-001-s1-restricted-edit`.

### B5. The reported scroll-sync assertion passes. PASS (1548932; before carried from 73b1042)

Command: `npm run test:integration` (`integration.txt`, `base-integration.txt`).
Before (carried from 73b1042): `the fixture must support inline edits`.
Head: exit 1 after 96 s, 10 `PASS scroll E2E`, then
`STEP failed: scroll-sync-suite (86833 ms): source editor targets the scroll fixture`
(`c:\...` against `C:\...`). The reported assertion is at line 434 of the compiled suite, before the
loop that printed the passes (line 561), so it ran and passed. Nothing after that failure ran. It is
outside the bar (answer 4).

### B6. The textMate worker error is gone. PASS (1548932; before carried from 73b1042)

Command: search for `dynamically imported` in the four head logs (acceptance, integration, perf-kpi,
launch timeout); `find` of the worker file.
Output: 0 lines. The worker path is 219 characters in `%LOCALAPPDATA%\studio-vscode-test`; the same
file under this checkout's `.vscode-test` would be 260.

### B7. A launch past its deadline is dumped and closed. PASS (1548932)

Command: `STUDIO_LAUNCH_TIMEOUT_MS=25000 node out/test/integration/run-tests.js --scroll-only`
(`launch-timeout.txt`).
Output: exit 1 after 28 s; `LAUNCH TIMEOUT: scroll-sync-suite.js exceeded its 25000 ms deadline`;
`HANG DUMP written`; `dump-errors.txt` `none`; `ps-vscode.txt` 10 `Code.exe` lines, `ps-forest.txt`
328 lines. Afterwards the CIM query finds 0 processes naming `studio-ba8ce300`, 0 of the 10 dumped
pids alive, 0 `Code.exe`. Also `EPERM` removing the user-data folder (in Known gaps).
Cause before the fix: Git for Windows' `ps -A -o pid=,ppid=,args=` answers `ps: unknown option -- A`.

### B8. Unit and justfile checks on Windows. PASS (1548932)

Commands: `node --test` of the `hangWatchdog`, `runnerArgs` and `runIsolation` tests (`unit.txt`);
`uv run --no-sync python -m pytest test/build/test_perf_workflows.py test/build/test_workflows.py
-k "perf_kpi or preflight"` (`pytest.txt`).
Output: 44 tests, 44 pass, 0 skipped; 15 passed, 133 deselected.

### B9. No `/tmp` literal left where the specification names it. PASS (1548932)

Command: `git grep -nE "[\"'\`]/tmp" -- test/integration test/shared`.
Output: no hit in `run-tests.ts`, `scroll-sync-suite.ts`, `previewEditing.test.ts`. Left:
`reload-suite.ts:123`, `shortTemporaryRoot()` itself, and two comments.

### B10. CI at the pushed head (read on the forge). PASS (1548932)

Commands: `gh pr checks 630`; `gh run view` of 47762556017 and 47762566233; `gh api
.../runs/47762556017/attempts/{1,2,3}/jobs`; the logs of the two failed jobs.
Output: PR head 1548932, mergeable, draft; every check that ran passes, heavy-only jobs skipped.
Run 47762556017: attempts 1 and 2 `failure` (`visual`: 25 of 26 pass, the one failure is "a key
scroll made after a height change and before its settling pass is kept and reported"), attempt 3
`success`. Run 47762566233: `workflow_dispatch`, `headSha` 1548932..., `success`;
`integration (1)`, `(2)`, `(3)`, `acceptance (trust-security)`, `stress (1)`, `(2)`, `perf`,
`static`, `static-windows`, the four `visual` jobs, `security`, `report`, `gallery`, `checks`.
`git diff --name-only a6209bf..HEAD` names no `readerScroll` file.
Read again in the third pass (`gh pr checks 630`): `static`, `static-windows`, `security`, `report`,
`viewer-graph`, `visual`, `visual-2`, `visual-3`, `visual-4`, `visual-scope`, `checks` pass, the
others `skipping`, none failed.

### B11. Gate. PASS (1548932)

`work/gates/preflight-15489320-run2.log`, first line 15489320e9b06f61cd529a35a01591228d289d65:
`check: passed`, `ci-static: passed`, `security-scan: passed for commit 15489320...`, last line
203 the new Windows skip line. `$CHANTIER log CR-558`: "before first push at 15489320: just
preflight: pass". `out/reports/check/unit.log`: 6037 tests, 6033 pass, 0 fail, 4 skipped;
`release-tests.log`: 622 passed (both read before the runs above; not run again). The first log,
`preflight-15489320.log`, is `check: FAILED`: 4 unit tests (`hangWatchdog.test.ts` 2,
`integrationRunEnd.test.ts` 2) and 6 `test_check_runner.py` tests. Those three files run alone here
(`watchdog-alone.txt`): `hangWatchdog` and `integrationRunEnd` 23 of 23 pass;
`test_check_runner.py` 18 passed. `$CHANTIER handoff CR-558` still names the 253ce71 log as the last
gate log: the project has no named gate.

### B12. Scope. PASS (1548932)

Command: `git diff --name-only a6209bf..HEAD`.
Output: 18 files (tests, `justfile`, three documents); 0 under `src`, `requirements`,
`CHANGELOG.md`, `package.json`. Both commits end with `Assisted-by:`. `git status` clean.

## PR description (posted text, updated 2026-12-07T06:58:38Z)

Command for D1 to D3: `gh pr view 630 --json title,body,headRefOid,updatedAt`
(`headRefOid` 15489320e9b06f61cd529a35a01591228d289d65).

### D1. The Windows proofs name the head. PASS (1548932)

Output: "On Windows at 1548932 it ran its three launches and ended with:" above the table
`comment-selection | 13.65 ms | 40 ms`, `comment-create | 447.4 ms | 1170 ms` (the figures of B2);
"Windows runs at 1548932, one VS Code window at a time (the "before" result is from the earlier base
73b1042)". No `253ce71` and no `cf61084` left in the body. The five lines under it match B4 (3 of 3
files, two trust steps before), B5, B2 and B3, B7, B9 and B8.

### D2. Every `UNVERIFIED` claim has a Known gaps bullet. PASS (1548932)

Output: four `UNVERIFIED` marks: one under Autonomous decisions (the whole temporary folder, host
reported unresponsive) and three bullets of Known gaps (real input suite; drive-letter checks; the
whole temporary folder as workspace folder, "hence `%TEMP%\studio-fixtures`"). The Autonomous
decisions claim now has its bullet.

### D3. The preflight statements. PASS (1548932)

Output: "failed 4 unit tests of the hang watchdog and the integration run end, and 6 check-runner
tests. The three test files passed alone, and the next `just preflight` passed." Matches B11 (three
files, both logs). "heavily loaded" rests on the log's note at 06:04:16Z ("failed under heavy
machine load"). Test plan "`just preflight` passed at 1548932" and the unit and release counts: B11.

### D4. The rest of the body. PASS (1548932)

- Review line "Review of the rebase and its resolved `AGENTS.md` conflict at 1548932":
  `$CHANTIER log CR-558` has "move 253ce71..1548932 (conflict) inspector approved at
  15489320e9b06f61cd529a35a01591228d289d65".
- CI and Linux boxes: B10.
- Deliverables, cause table: B2, B4 to B7. Changes, Impacts, Summary: match the diff at 1548932
  (B4, B5, B12), as judged in the second pass on the same head; "Windows refused to remove it":
  `ENOTEMPTY` in the CR's `evidence/r2-windows-evidence.txt`, line 52.
- Autonomous decisions: `studio-fixtures` and the cache path are in the diff; `du -sh` 1.1G; `clean`
  removes only the checkout's `.vscode-test`; 20 s against `DUMP_STEP_TIMEOUT_MS` 5 000.
- "They fail on the previous code": at a6209bf `git grep` finds no `parseWindowsProcessList`,
  `fixtureRoot`, `trustedWorkspaceDefinition`, `vscodeCachePath` or `acceptanceModulePath` under
  `test`, and the base has no `perf-kpi` recipe (base tests not run). Requirements, Changelog: B12.
- Other Known gaps: drive-letter stop (B5), `EPERM` (B7), reload suite `/tmp` (B9).
- Sections and tables render; no image; no `STALE` mark; no internal id or role name; sections of
  the project's template present.

## Not part of the verdict, for the Driver

- The 2 `integrationRunEnd` tests came with the new base. With this change the Windows hang dump runs
  PowerShell process queries, which are slow on a loaded machine; the 4 watchdog failures of the
  first preflight may come from that (not proved). Alone they take 1 to 3 s, and `static-windows`
  passed at 1548932.
- Left in `%TEMP%` by the second pass (B7, `EPERM`): `studio-ba8ce300-{d,w,x}-*`. Older ones from
  earlier runs are still there. `C:\tmp` was not removed or renamed.
- The third pass started no window, process or background task and created no worktree.

VERIFIED
