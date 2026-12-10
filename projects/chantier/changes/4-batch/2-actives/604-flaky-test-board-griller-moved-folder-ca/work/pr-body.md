## Summary

The board Griller test for a folder moved by another session depended on timing: it failed once on windows-latest (CI run 48160927054, attempt 1) and passed on re-run. The stand-in host has about one move-check interval to finish its writes after the folder is renamed; on a slow runner the engine stopped it first, so the test's first assertion (the `confirm` file) failed. The engine behaves as specified; the defect is the test's race. The cause is read from the code and the CI log; no local run reproduced it without an added delay.

## Deliverables

The moved-folder test now lets the engine judge the move only once the stand-in has written its last file, whatever the runner's speed. The real check, the stop, the message and the cleanup are still what the test proves, and its assertions are unchanged.

## Blast radius

One test; no product code.

Grade: 1

## Known gaps

- **UNVERIFIED:** a local `just scenario` run on Windows, before the last rebase, did not end (stopped after 30 minutes); two of the scenarios it had finished reported one failed check each (`surface-board` 400/401, `parallel` 324/325), both read as timing races under load that this change cannot cause. The scenario does not run the unit tests, the only thing this PR changes.

<details>
<summary>Details</summary>

## Changes

`skills/chantier/scripts/cli/tests/test_board_griller.py`: the test wraps `griller_files.has_moved` with `monkeypatch` so that it returns `False` until the stand-in's `confirm` file exists, then calls the real function.

## Human decisions

Find the cause of the flaky case on windows-latest and fix it.

## Impacts

None for users; developers lose one source of CI re-runs.

## Test plan

- [x] New or changed tests (they fail on the previous code): with a temporary `time.sleep(1.0)` in the stand-in's move, the case failed before the change and passed after it, 20 times in a row on Windows.
- [x] Local gates at `811bcb6` (carried from `055f277`: clean rebases, same patch): `just check-changed origin/main` (run on the diff before its commit): lint clean, 257 passed in 21 of 222 test files, release notes ok. A local `just scenario` run on Windows was stopped by a time limit before it ended
- [x] Evidence: before at `511b6e3`, after at `811bcb6` (carried from `055f277`: clean rebases, same patch)
- [x] Review: approved at `811bcb6` (carried from `055f277`: clean rebases, same patch)
- [x] Verified at `811bcb6` (carried from `508a751`)
- [x] CI green at `811bcb6`

</details>

## Internal references

CR-604 (batch-35).
