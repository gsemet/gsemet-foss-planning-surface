## Summary

The end-to-end scenario's check of the board server's `welcome` frame hard-coded the number of server ops (28) and topics (8), so each change that added an op broke the scenario. The check now reads both counts from the protocol module of the code under test.

## Deliverables

- `scenario/run_scenario.py`: the `welcome` check compares against `len(protocol.OPS)` and `len(protocol.TOPICS)`; its text names no number.
- `scenario/README.md`: the matching paragraph no longer states figures.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1, a test-only change and its documentation.

## Known gaps

- Several units of the scenario, `surface-board` among them, ran over their time budgets on the local Windows run (`surface-board`: 1123.4 s against 780 s), which is reported as a warning, not a failure. This change adds no step to them.
- The whole scenario ran on Linux (CI) and Windows (local); macOS is covered by CI's checks alone.

<details>
<summary>Details</summary>

## Changes

`board_api` in `scenario/run_scenario.py` imports `chantier.board.api.protocol` from the checkout under test. The other conditions of the check are unchanged: protocol 1, `board.get` among the ops, and the server's PID.

## Human decisions

- The change fixes the test only. The request's second part, a rule that the scenario unit is run before a push, is dropped.

## Impacts

Adding a server op or topic no longer requires editing a figure in the scenario.

## Test plan

- [x] No behaviour change in the product: only the scenario's own check and its documentation change
- [x] Local gates at `fa5639d`: the long gate (`just scenario`, the whole scenario) passed on Windows. `just check-changed` passed (232 tests) at `fa5639d` (carried from `37f6922`).
- [x] Evidence: no before and after image, the change is not visible. The local scenario run at `fa5639d` passed `surface-board` 401/401, the `welcome` check among them.
- [x] Review: approved at `fa5639d` (carried from `acba73e`)
- [x] Verified at `fa5639d` (carried from `37f6922`)
- [x] CI green at `fa5639d`

</details>

## Internal references

CR-608 (welcome-ops).
