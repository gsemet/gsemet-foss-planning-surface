## Summary

Cancelling a change while its long gate runs moves its folder, log included. If the move landed between the gate's "does the log exist?" check and its write, `chantier gate` crashed with a `FileNotFoundError`. It now ends with its usual lines and exit code; the moved log only lacks the lines that could not be written.

## Deliverables

- `chantier gate` no longer crashes when its log is moved before the last note or the log tail is read.
- A test for both ways a run ends: with its result, and stopped. Both cases fail with the previous code at `511b6e3` and pass at `b39805a`.

## Blast radius

The change is local to one command's log handling; a plain `git revert` restores the previous behaviour. Only a missing file is tolerated: any other error on the log still raises.

Grade: 1

## Known gaps

- The run's other writes to its log (the command line written before each command, the lock's waiting note) are unchanged: they run before a command starts, or only after one succeeded.
- The `log <path>` line still names the path where the run started, not where the log moved.
- The end-to-end scenario ran on Linux only (CI); the repository checks ran on Linux, macOS and Windows, the eval dry run on Linux and Windows.

<details>
<summary>Details</summary>

## Changes

All in `commands/gate.py`:

- The log writer ignores `FileNotFoundError` only.
- Both ends of a run write their note with no prior existence check.
- The log tail printed after a failed run is empty when the log is gone, with no prior existence check.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `b39805a`: None: the PR's CI is the pre-push gate
- [x] Evidence: before at `511b6e3` (the new test fails, both cases), after at `b39805a` (it passes; ordinary pass and fail runs unchanged)
- [x] Review: approved at `b39805a`
- [x] Verified at `b39805a`
- [x] CI green at `b39805a`

</details>

## Internal references

CR-602, `gate-finish`. The test moves the log's folder after the commands end rather than from the gate's command: Windows refuses to rename a folder holding the open log.
