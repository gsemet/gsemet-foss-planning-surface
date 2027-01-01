## Summary

A batch kept the host it was opened on. Resumed from the other host (Claude Code or T3 Code), it gave the old host's rows and briefs, its watcher did not match the recorded Foreman, and the new Drivers' spend was not counted. A batch now follows the host of the Foreman that claims it.

## Deliverables

- `foreman set` from the other host moves the batch: host, timing and team are read again, one event is logged and one line says so. It warns, and never refuses, when no user file sets a model for the new host or the configuration cannot be read. From Copilot, to Copilot, or for the Chief of Staff's own session, the batch stays and one line says why.
- Before the claim, `brief foreman` and `host start-foreman` answer for the calling session's host, so the Foreman can be started the new host's way. Neither changes the batch's record; a direct batch keeps its own host.
- On T3 Code, `foreman transcript` records the session's own thread id, so the watcher and the record agree.
- The cost prices each Foreman stint with the reader of the host it ran on.

The same commands before and after, on a made-up Claude Code batch resumed from a T3 Code thread:

| From the T3 Code thread | Before, at `27bee4c` | After, at `8a783c2` |
| --- | --- | --- |
| `host start-foreman` | the Claude Code row | the T3 Code row |
| `foreman set` | the record stays on Claude Code | the batch moves to T3 Code |
| `foreman transcript` | records the typed id | records the thread id |
| `status` | takes the session for the Chief of Staff's | takes it for the Foreman's |

No screenshot: the new lines are plain uncoloured text.

## Blast radius

Shared code: the claim commands, the Foreman's brief and the cost reading. A batch that stays on one host keeps its figures and text. A revert restores the previous behaviour; a batch already moved keeps its new `host` and claim fields in its record.

Grade: 2

## Autonomous decisions

- After a move away from T3 Code, `close` leaves out the old T3 Code Foreman threads: they have no Claude transcript, so they would be listed as unreadable, and those messages can show a home folder path.
- The tutorial and use-case pages that said a running batch keeps its agents now add "until it moves to another host".
- These three were not put to the user, who asks for impactful questions only; they were settled with an advisor:
  - a batch's host moves at the Foreman's claim, with no new command;
  - a move goes between Claude Code and T3 Code in both directions, and Copilot is neither a source nor a target;
  - running Drivers of the old host, a Chief of Staff changing host in direct mode, and copying model lists are out of scope.

## Known gaps

- **UNVERIFIED:** a real batch moved from Claude Desktop to T3 Code. The tests use made-up transcripts and a made-up T3 Code store.
- The Chief of Staff's own cost, outside the budget, is still read with the batch's host: after a move, a session of the old host shows as not read, with its cause.
- When the configuration is not valid at the move, the batch keeps the new host's shipped team and timing until its next move.
- Drivers still running on the old host are restarted by the new Foreman; nothing moves them.

<details>
<summary>Details</summary>

## Changes

- `commands/host_move.py`: which hosts a batch moves between, and what is read again at the move.
- `core/stints.py`: the host of each claim; `ClaimRecord` gains `host`.
- `commands/cost/`: each steering transcript is read by its claim's host; T3 Code's store is searched only for agents of a T3 Code stint; a Claude transcript named by two stints is priced once.
- `CONSTITUTION.md` and `docs/`: the host that `host`, `brief` and a running batch use.

## Human decisions

The user added this change to the running work and left the questions of scope to an advisor.

## Impacts

- A Foreman started from the other host gets that host's rows, watcher and cost with no setup.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `8a783c2`: the long gate `just scenario` passed, on Windows
- [x] Evidence: before at `27bee4c`, after at `8a783c2`
- [x] Review: approved at `8a783c2`
- [x] Verified at `8a783c2`
- [x] CI green at `8a783c2`

</details>

## Internal references

CR-703 "Resume a batch on another host", batch-38.
