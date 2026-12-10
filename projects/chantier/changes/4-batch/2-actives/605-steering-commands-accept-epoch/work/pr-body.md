## Summary

The steering session (the Foreman, or the Chief of Staff in direct mode) passes `--epoch <n>` on its commands. `note`, `log`, `handoff` and `asks` refused it with a usage error (exit 2), which lost calls and left a note unrecorded until it was run again. The four now accept it.

## Deliverables

- `note`, `log`, `handoff` and `asks` take the same optional `--epoch` as the other steering commands, also accepted before the command name.
- A stale number is refused (exit 3, `stale Foreman`): `note` and `asks` record nothing; `log` and `handoff` print nothing.
- Without `--epoch`, and with the right number, the four behave as before.

No screenshot: the change is which options the parser accepts.

## Blast radius

Four commands gain an optional option; no existing call changes. A plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- `log`'s handler moved next to `handoff`'s, unchanged but for the number check: its former file was at the source size limit.
- A stale number also blocks the two read-only commands (`log`, `handoff`), the shared option's contract.

<details>
<summary>Details</summary>

## Changes

- The four commands are declared with the batch-and-epoch scope, and listed among the commands whose leading `--epoch` is moved after the name.
- `note` and `asks` check the number before writing; `log` and `handoff` check it before printing.
- Two help topics no longer say `note` takes no `--epoch`.

## Human decisions

- Every command a steering session runs accepts `--epoch`.

## Impacts

A steering session may pass `--epoch` on these four. Nothing new is required of anyone.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates at `<sha7>`:
- [ ] Evidence: tests only; no before and after capture
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-605 "note, log, handoff and asks accept --epoch".
