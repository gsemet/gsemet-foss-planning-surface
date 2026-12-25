## Summary

When a Driver is blocked, or goes round after round without converging, the user had no way to take the work in hand: `order hold` stops the Driver, takes the change out of the stack and records nothing of what a human does meanwhile. This adds a handover: `order handover` gives the hand to the user, `order return` gives it back, and a new Driver proves the result again without undoing what the user chose.

## Deliverables

- `order handover <cr> [--note] [--unreachable]`: the Driver is paused and kept alive, its lease reads `suspended`, its write commands are refused, its slot is freed, and the command prints the block the user pastes in their own session.
- `order return <cr> [--note]`: checks the worktree and the pushed head, records what changed, ends the suspended lease and makes the change takeable. No earlier long gate pass, verdict, review or gate waiver carries over.
- The state `handover` in `status`, the status files, the Board, Chantier Web (English and French) and `live`.
- Two topics (`cr-handover` for the user's session, `cr-handover-driver` for the paused Driver), a `message-paused-driver` host row, rules and docs.

Screenshots on made-up demo data, before `ed0efd8` and after `44914f4`:

| View | Before | After |
| --- | --- | --- |
| Project page: waiting for you 2 to 1 | ![before, Project page: waiting for you 2 to 1](https://github.com/user-attachments/assets/f815c462-f2fe-47a0-8f36-8e93fe1e9320) | ![after, Project page: waiting for you 2 to 1](https://github.com/user-attachments/assets/79bb35c3-fc2b-4f5e-84bf-5e7aae3f2d41) |
| Project page, French | ![before, Project page, French](https://github.com/user-attachments/assets/b47390d0-2115-4456-8f08-cc40fbda9009) | ![after, Project page, French](https://github.com/user-attachments/assets/43f3fd16-ff7c-429a-b0bf-ffe7d1ec2a05) |
| Batch graph | ![before, Batch graph](https://github.com/user-attachments/assets/bee97c35-1fa6-418a-a8da-c5c4d2eb02a2) | ![after, Batch graph](https://github.com/user-attachments/assets/bd7a4382-5abe-4d37-a6eb-f3225c5a7951) |
| Batch graph, French | ![before, Batch graph, French](https://github.com/user-attachments/assets/8952f675-99fa-439d-a5f3-e627aec34866) | ![after, Batch graph, French](https://github.com/user-attachments/assets/088aee07-23f8-4ae3-a64f-bb1b5446058c) |
| Triage, the approval wait is the only open wait | ![before, Triage, the approval wait is the only open wait](https://github.com/user-attachments/assets/c0c98149-2c60-4c18-8b72-baff693a1f42) | ![after, Triage, the approval wait is the only open wait](https://github.com/user-attachments/assets/1d74b192-15ba-4eed-92dd-29fb4f17342f) |
| Triage, only wait, French | ![before, Triage, only wait, French](https://github.com/user-attachments/assets/5aaf2cad-017c-4486-ae9e-d937c7fce194) | ![after, Triage, only wait, French](https://github.com/user-attachments/assets/9c46baa7-8c32-4077-b7b2-31441b46d55c) |
| Kanban card, only wait | ![before, Kanban card, only wait](https://github.com/user-attachments/assets/995145f9-ebd3-4785-be6e-2836969007b7) | ![after, Kanban card, only wait](https://github.com/user-attachments/assets/9bba36c8-dbcf-4bfa-88ea-e438b5157f82) |
| Kanban card, only wait, French | ![before, Kanban card, only wait, French](https://github.com/user-attachments/assets/ce390038-d145-4247-b050-574f3d8ea70d) | ![after, Kanban card, only wait, French](https://github.com/user-attachments/assets/c7e2dc31-19fe-4575-b5aa-8f141e14d9bb) |
| Inbox | ![before, Inbox](https://github.com/user-attachments/assets/a34674e7-0b59-4144-a3e3-6dfd4a6b5195) | ![after, Inbox](https://github.com/user-attachments/assets/7a860795-a7a9-4835-98eb-9b26a13d59de) |
| Paused batch banner | ![before, Paused batch banner](https://github.com/user-attachments/assets/07bfa0eb-bc4a-463a-a5ad-b38e8b3486a8) | ![after, Paused batch banner](https://github.com/user-attachments/assets/88440f30-b36c-4d4b-ae1d-b9d4a9c5e70f) |

No screenshot of the `live` terminal client: its Tasks box was checked as a plain-text render.

## Blast radius

The handover changes shared paths (leases, takeable order, slot counting, proofs, status views) but writes no git history; a revert restores the previous behaviour, after any open handover is ended.

Grade: 2

## Autonomous decisions

- A long gate waiver given before the handover does not survive the return: the gate is owed on the user's changes unless they waive it again.
- A handed-over change's open pipeline and merge waits still show in Chantier Web, since they ask the user nothing; its answer and approval waits are not shown.
- The record keeps the change `blocked` with a handover object; only the published state reads `handover`, so no new record status is needed.

## Known gaps

- **UNVERIFIED:** talking to the paused Driver from another session on T3 Code (same or linked environment): it needs a session opened by hand by the user. The host rows stay marked untested.
- **UNVERIFIED:** direct messages on Claude Code and Copilot; those hosts use the unreachable path.
- If the forge sees a handed-over change's open wait met, `status` still prints the line that tells the steering session to take it back; clearing that wait is refused until the return, which clears it.
- Chantier Pane, the in-session board, does not read waits: a returned change given a new question before it is taken is not listed under "Waiting for you" there; status, Chantier Web and notifications count it.
- The `cr-handover` page does not say that `order return` clears every open wait of the change, including pipeline and merge ones.
- A timing race in the long gate's `gates` unit (two waiters for a gate slot) also happens on the base branch; its check failed once here with the order this race gives (cause inferred, that run's workspace is gone) and passed on the next run.
- At this head the long gate is CI's Ubuntu `scenario` job; the local Windows run passed only on an earlier state of the change, and macOS is not run before the merge.
- `order handover` accepts a study recorded by an earlier version, which no Driver can take back after `order return`; dropping it is the way out.
- That no agent runs the two orders without the user's word is enforced by the cards, not by the CLI.

<details>
<summary>Details</summary>

## Changes

- `core/handover.py` and `core/handover_record.py`: the record and the one refusal text; the proof cut at a return is in `core/heads.py` and `commands/crs.py`.
- `commands/orders_handover.py`: the two orders.
- Chantier Web: a handed-over change's answer and approval waits are left out of the "waiting for you" count and of its card.
- Leases gain `suspended`; takeable, restack and due logic hold the change and those stacked above it.

## Human decisions

- Only the user triggers a handover; chantier may propose one.
- The Driver stays alive and paused, and answers the user's session; it writes nothing.
- The user works in an agent session on the same worktree and branch, pushes it, writes a dated note and amends the specification before giving the change back.
- The new Driver checks everything again at the pushed head; additions are proved and marked as the user's.
- A handed-over change frees its slot; at the return it takes the first free slot before queued ones, and keeps its place in the stack.
- Only a working or blocked change is handed over; a release never is. The round count is never restored.

## Impacts

A new order pair, a new published state, and a new suspended lease state. The skill references grow from 730,953 to 739,127 bytes; the CR Driver's brief budget goes from 8,200 to 8,300 bytes and the Pruning Driver's from 11,100 to 11,300.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_order_handover.py`, `test_order_handover_records.py`, `test_web_triage.py`, the handover case of the scenario
- [x] Local gates at `44914f4`: `just mod` pass (137/137)
- [x] Evidence
- [x] Review: approved at `44914f4`
- [x] Verified at `44914f4`
- [x] CI green at `44914f4`

</details>

## Internal references

CR-678, batch-37.
