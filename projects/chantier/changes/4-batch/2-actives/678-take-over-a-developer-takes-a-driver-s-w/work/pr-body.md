## Summary

When a Driver is blocked, or goes round after round without converging, the user had no way to take the work in hand: `order hold` stops the Driver, takes the change out of the stack and records nothing of what a human does meanwhile. This adds a handover: `order handover` gives the hand to the user, `order return` gives it back, and a new Driver proves the result again without undoing what the user chose.

## Deliverables

- `order handover <cr> [--note] [--unreachable]`: the Driver is paused and kept alive, its lease reads `suspended`, its write commands are refused, its slot is freed, and the command prints the block the user pastes in their own session.
- `order return <cr> [--note]`: checks the worktree and the pushed head, records what changed, ends the suspended lease and makes the change takeable. No earlier long gate pass, verdict, review or gate waiver carries over.
- The state `handover` in `status`, the status files, the Board, Chantier Web (English and French) and `live`.
- Two topics (`cr-handover` for the user's session, `cr-handover-driver` for the paused Driver), a `message-paused-driver` host row, rules and docs.

## Blast radius

The handover changes shared paths (leases, takeable order, slot counting, proofs, status views) but writes no git history; a revert restores the previous behaviour, after any open handover is ended.

Grade: 2

## Autonomous decisions

- A long gate waiver given before the handover does not survive the return: the gate is owed on the user's changes unless they waive it again.
- The record keeps the change `blocked` with a handover object; only the published state reads `handover`, so no new record status is needed.

## Known gaps

- **Open defect:** in Chantier Web a handed-over change that still has an open answer or approval wait is counted as "waiting for you", and its card keeps the waits chip. It must be fixed before merge.
- **UNVERIFIED:** no screenshots are attached yet; they are retaken once the defect above is fixed.
- **UNVERIFIED:** talking to the paused Driver from another session on T3 Code (same or linked environment): it needs a session opened by hand by the user. The host rows stay marked untested.
- **UNVERIFIED:** direct messages on Claude Code and Copilot; those hosts use the unreachable path.
- The pane does not read waits: a returned change given a new question before it is taken is not listed under "Waiting for you" there; status, Chantier Web and notifications count it.
- The `cr-handover` page does not say that `order return` clears every open wait of the change, including pipeline and merge ones.
- A timing race in the long gate's `gates` unit (two waiters for a gate slot) also happens on the base branch; it failed once here and passed on the next run.
- The long gate ran on Windows here and on Ubuntu in CI; macOS is not run before the merge.
- That no agent runs the two orders without the user's word is enforced by the cards, not by the CLI.

<details>
<summary>Details</summary>

## Changes

- `core/handover.py` and `core/handover_record.py`: the record and the one refusal text; the proof cut at a return is in `core/heads.py` and `commands/crs.py`.
- `commands/orders_handover.py`: the two orders.
- Leases gain `suspended`; takeable, restack and due logic hold the change and those stacked above it.

## Human decisions

- Only the user triggers a handover; chantier may propose one.
- The Driver stays alive and paused, and answers the user's session; it writes nothing.
- The user works in an agent session on the same worktree and branch, pushes it, writes a dated note and amends the specification before giving the change back.
- The new Driver checks everything again at the pushed head; additions are proved and marked as the user's.
- A handed-over change frees its slot; at the return it takes the first free slot before queued ones, and keeps its place in the stack.
- Only a working or blocked change is handed over; a release never is. The round count is never restored.

## Impacts

A new order pair, a new published state, and a new suspended lease state. The skill references grow from 731,336 to 739,510 bytes; the CR Driver's brief budget goes from 8,200 to 8,300 bytes and the Pruning Driver's from 11,100 to 11,300.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_order_handover.py`, `test_order_handover_records.py`, the handover case of the scenario
- [x] Local gates at `d6ad733`: `just mod` pass (135/135), local long gate `just scenario` (Windows) pass
- [ ] Evidence
- [x] Review: approved at `d6ad733`
- [ ] Verified (at `d6ad733`: not verified, see the open defect)
- [x] CI green at `d6ad733`

</details>

## Internal references

CR-678, batch-37.
