## Summary

Cancelling a change while its long gate runs moves its folder, log included. If the move landed between the gate's "does the log exist?" check and its write, `chantier gate` crashed with a `FileNotFoundError`. It now ends with its usual lines and exit code; the moved log only lacks the lines that could not be written.

## Deliverables

- `chantier gate` no longer crashes when its log is moved before the last note or the log tail is read.
- A test for both ways a run ends: with its result, and stopped.

## Blast radius

The change is local to one command's log handling; a plain `git revert` restores the previous behaviour. Only a missing file is tolerated: any other error on the log still raises.

Grade: 1

## Known gaps

- Other writes to the gate log (the first note, the command line written before each command, the lock's waiting note) are unchanged: they run before a command starts, or only after one succeeded.
- The `log <path>` line still names the path where the run started, not where the log moved.

<details>
<summary>Details</summary>

## Changes

All in `commands/gate.py`:

- The log writer ignores `FileNotFoundError` only.
- Both ends of a run write their note with no prior existence check.
- The log tail printed after a failed run is empty when the log is gone, with no prior existence check.

## Impacts

None on output, exit codes or recorded events.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates at `<sha7>`:
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-602, `gate-finish`. The test moves the log's folder after the commands end rather than from the gate's command: Windows refuses to rename a folder holding the open log.
