## Summary

The real VS Code window tests did not work on a Windows development machine: an acceptance run
and the first integration part failed with no product fault, and a launch past its deadline left
its VS Code open. This fixes the reported failures in the test harness.

## Deliverables

Cause of each reported failure, reproduced on Windows 11 with VS Code 1.149.0 before the fix:

| Failure | Cause |
| --- | --- |
| Scroll-sync: "the fixture must support inline edits" | The fixture path under `/tmp` had no drive letter, so no workspace folder held it |
| Two trust acceptance timeouts | Two spellings of the drive letter loaded a second copy of the extension bundle |
| `textMateTokenizationWorker` import error | The worker path under the checkout reached the Windows 260 character limit |
| Hung launch left open | Git for Windows' `ps` cannot list the processes |

## Changes

- Test fixtures and the second workspace folder no longer use the literal `/tmp`; on Windows they
  go to `%TEMP%\studio-fixtures` (the whole temporary folder made the extension host
  unresponsive), elsewhere they stay in `/tmp`.
- The acceptance module is loaded with the suite's own spelling of the drive.
- On Windows, a checkout with a long path downloads VS Code to
  `%LOCALAPPDATA%\studio-vscode-test` (about 1 GB, shared, not removed by `just clean`).
- On Windows, the hang watchdog lists processes with a PowerShell CIM query.

## Impacts

No visual change; no product code changes. Developers on Windows can run the acceptance tests.
`npm run test:integration` still fails on Windows, on other failures than the reported ones.

## Blast radius

Test tooling only, shared by every real-window job; a plain `git revert` restores it.

Grade: 2

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: No behaviour change
- [x] Changelog: No user-facing change
- [ ] Local gates: `just check` passed (unit: 6022 tests, 0 fail, 4 skipped)
- [ ] Review
- [ ] CI green

Windows runs, one VS Code window at a time:

- `npm run test:acceptance`: failed before (the two trust steps), passes after.
- `npm run test:integration`: still fails: `STEP failed: scroll-sync-suite: source editor targets
  the scroll fixture`. The reported assertion before it now passes.
- A forced launch timeout leaves a hang dump with a process list and no VS Code process behind.
- A machine without `C:\tmp` was not tried; unit tests of the paths stand for it.

## Known gaps

Windows failures found on the way, not fixed here:

- Scroll-sync: drive-letter case, then a block navigation assertion.
- Real input: "Timed out waiting for the first block to reach the buffer" (also before).
- Standalone export and one outside-root link check compare drive letters by case, so the "must
  remain blocked" checks prove nothing on Windows.
- Intermittent `ENOTEMPTY` or `EPERM` when removing temporary folders.
- The reload suite still uses `/tmp`.
