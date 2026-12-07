## Summary

The performance KPIs that CI enforces could not be compared on a Windows development machine, and
the real VS Code window tests did not work there: an acceptance run and the first integration part
failed with no product fault, and a launch past its deadline left its VS Code open. This adds
`just perf-kpi` and fixes the reported failures in the test harness.

## Deliverables

`just perf-kpi` runs the CI performance campaign on this machine and shows each score next to its
CI maximum. A score over its maximum never fails it. On Windows it ran its three launches and
ended with:

| KPI | This machine | CI maximum |
| --- | --- | --- |
| comment-selection | 10.45 ms | 40 ms |
| comment-create | 451.1 ms | 1170 ms |

Cause of each reported failure, reproduced on Windows 11 with VS Code 1.149.0 before the fix:

| Failure | Cause |
| --- | --- |
| Scroll-sync: "the fixture must support inline edits" | The fixture path under `/tmp` had no drive letter, so no workspace folder held it |
| Two trust acceptance timeouts | Two spellings of the drive letter loaded a second copy of the extension bundle |
| `textMateTokenizationWorker` import error | The worker path under the checkout reached the Windows 260 character limit |
| Hung launch left open | Git for Windows' `ps` cannot list the processes |

## Changes

- New `just perf-kpi` (`just ci-perf compare` behind the locked-screen guard); the Windows skip
  line of `just preflight` points to it.
- Test fixtures and the second workspace folder no longer use the literal `/tmp`.
- The acceptance module is loaded with the suite's own spelling of the drive.
- On Windows, the hang watchdog lists processes with a PowerShell CIM query, and never takes a
  process older than its supposed parent for its child.
- The performance fixture is removed with retries (Windows refused to remove it).
- `CONTRIBUTING.md`, `docs/how-we-test.md` and `AGENTS.md` describe the command and the Windows runs.

## Impacts

No visual change; no product code changes. Developers on Windows can run the acceptance tests and
`just perf-kpi`. `npm run test:integration` still fails on Windows, on other failures than the
reported ones.

## Blast radius

Test tooling and local recipes, the harness shared by every real-window job; a plain `git revert`
restores it.

Grade: 2

## Autonomous decisions

- On Windows, fixtures and the second workspace folder go to `%TEMP%\studio-fixtures`, not
  `%TEMP%` itself: with the whole temporary folder the extension host became unresponsive.
- On Windows, a checkout with a long path downloads VS Code to
  `%LOCALAPPDATA%\studio-vscode-test` (about 1 GB, shared, not removed by `just clean`).
- On Windows the process list of a hang dump has 20 s instead of 5 s.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: No behaviour change
- [x] Changelog: No user-facing change
- [x] Local gates: `just check` passed (unit: 6025 tests, 0 fail, 4 skipped; release tests: 583
      passed); `just preflight` passed at 253ce71 (static and security stages on Windows)
- [x] Review at cf61084 plus the changes committed as 253ce71
- [x] CI green at 253ce71 (the pull request's checks)
- [x] Linux real-window jobs: on-demand run 47719148970 of `ci.yml` with `heavy=true` at 253ce71,
      success (integration, acceptance, stress, perf)

Windows runs, one VS Code window at a time:

- `npm run test:acceptance`: failed before (the two trust steps), passes after (3 of 3 files).
- `npm run test:integration`: still fails: `STEP failed: scroll-sync-suite: source editor targets
  the scroll fixture`. The reported assertion before it now passes.
- `just perf-kpi`: `perf-kpi: done`, `machine.os` `win32`, both KPIs met; the end-to-end reports
  are unchanged by it.
- A forced launch timeout leaves a hang dump with a process list and no VS Code process behind.
- A machine without `C:\tmp` was not tried: a search finds no `"/tmp"` literal left in the
  launcher, the scroll-sync suite and `previewEditing.test.ts`, and a unit test checks the launcher.

## Known gaps

Windows failures found on the way, not fixed here:

- Scroll-sync: drive-letter case, then a block navigation assertion.
- Real input suite: "Timed out waiting for the first block to reach the buffer" (also before).
- Standalone export and one outside-root link check compare drive letters by case, so the "must
  remain blocked" checks prove nothing on Windows.
- Intermittent `ENOTEMPTY` or `EPERM` when removing temporary folders.
- The reload suite still uses `/tmp`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
