## Summary

Every Driver ran on the machine that runs the Chantier Board, so one machine carried all the load, and work tied to another platform could not run where its tools are. A Driver for a change can now run on another of the user's machines, from its brief to a ready hand-back. Its session, worktree, workers and tests are there; the Board and the planning surface stay on the main machine. With no Driver elsewhere, chantier behaves as before.

## Deliverables

```mermaid
sequenceDiagram
    participant M as Main machine (Board)
    participant E as Other machine
    E->>M: login --environment <name>
    M->>M: take --environment <name>
    E->>M: brief (files and paths of that machine)
    E->>M: round, gate, push, verdict, ship, hand-back, each with what that machine observes
    M->>M: records the events
```

- A machine logs in under a name, and `take --environment` records that the change is held there.
- The Driver fetches its brief and the change's files whole, with no hand copy, and the write guard reads folders that exist on its machine.
- `gate`, `push`, `verdict`, `ship` and the ready hand-back work from there: the Driver's machine observes (head, clean, pushed, gate result) and the Board records.
- Refusals are the same as on the main machine, and reads that skipped silently when the worktree was missing now answer from the observation or say they have not seen it yet.
- A new help topic, a host row (`start-driver-elsewhere`), and the rules and docs that change with it.

## Blast radius

The change touches the shared lifecycle commands, the Board's API and the profile format. A revert is possible; a profile written with a machine name is not readable by an older build.

Grade: 2

## Autonomous decisions

- For a change held elsewhere, `verdict`, `ship` and `handback ready` run on the main machine are refused; the text is `held on <env>: run it there`, except that `ship` while the Driver's lease is live names the lease or the Driver's machine.
- Carried files are saved on the main machine before the command's own checks, so a later refusal records no event but leaves the files.
- `note --draft` from outside the files folder is saved as `work/<name>`.
- `gate --first` is refused on a named machine.
- `order handover` takes a change held elsewhere once its Driver's lease has ended.
- The files the surface's instructions link are carried with the brief.

## Known gaps

- **UNVERIFIED:** the real run between two machines (a Linux machine driven from a Windows one) was not done: the T3 Code host row stays `untested`. The change goes ahead without it, by the user's decision.
- The line a move prints comes from the last observation the Board kept, so it can be stale: a commit or an edit followed by no command that claims the lease is not in it, and `lease renew` sends none.
- A change of the reviewed copies is not seen for a change held elsewhere: the copies are on its machine.
- A user's edit of a carried draft on the main machine does not go back to the Driver's copy.
- The new help topic says to run the command the prompt "starts with", but it is the prompt's last line.
- The new help topic sends the Driver to a host row whose roles leave the CR Driver out, and names no way to find the Foreman's thread from another machine.
- For the read-only key, the Board now reads a whole file into memory before cutting its text at 1 MB.

<details>
<summary>Details</summary>

## Changes

- Machine registry on the Board (`core/environments.py`, op `environments.register`, private key only); the profile keeps the name and the clone's path.
- The change's record gains `environment` and `places`; no other machine's path is published or shown to the read-only key.
- An observation of the worktree travels with each command (`core/observation.py`, `commands/place.py`), with the carried files (`verify.md`, `pr-body.md`, `evidence/`, `delivery.md`), at most 4 MB a request.
- One new git exception: `verdict`, `ship` and `handback` fetch the change's own branch when the main clone lacks the head.
- One long gate at a time per other machine, with a 90 minute lease hold; `gate --stop` is refused there.
- A scenario unit with a second machine, and tests in `test_remote_driver.py`, `test_remote_brief.py`, `test_remote_steps.py` and `test_remote_delivery.py`.

## Human decisions

- The whole Driver moves, not only its heavy commands; only the code travels through git, and the change's files and the batch's state go through the Board.
- One Driver at a time holds a change, which may move to another machine.
- The connection to the Board is accepted as it is on a trusted network; elsewhere the user sets up a VPN or a tunnel.
- In a stack, a Driver goes elsewhere only when the main machine can build and test the project.
- The change goes ahead without the real run between two machines.

## Impacts

- `login` takes `--environment <name>`, and `take` takes `--environment <name>` for a change or a fix.
- A login with no machine name keeps today's refusal of `gate` and `push`, with one more way out.
- `status` and `next` show `on <name>`.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `313e908`: None: the PR's CI is the pre-push gate (the local long gate is owed by the top of the stack, not by this PR)
- [x] Evidence: no before capture (the base has no `--environment`); after at `313e908` (carried from `96330d3`), the two-machine tests and scenario unit
- [x] Review: approved at `313e908` (carried from `96330d3`)
- [x] Verified at `313e908` (carried from `96330d3`), except the real run between two machines (see Known gaps)
- [x] CI green at `313e908`

</details>

## Internal references

CR-681 `run-drivers-on-other-t3-code-environment`, batch 37, at the bottom of a stack. Specification criteria C1 to C15; C14 is UNVERIFIED.
