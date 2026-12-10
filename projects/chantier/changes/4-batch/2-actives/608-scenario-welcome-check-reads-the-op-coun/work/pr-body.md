## Summary

The end-to-end scenario's check of the board server's `welcome` frame hard-coded the number of server ops (28) and topics (8), so each change that added an op broke the scenario. The check now reads both counts from the protocol module of the code under test.

## Deliverables

- `scenario/run_scenario.py`: the `welcome` check compares against `len(protocol.OPS)` and `len(protocol.TOPICS)`; its text names no number.
- `scenario/README.md`: the matching paragraph no longer states figures.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1, a test-only change and its documentation.

## Known gaps

- The scenario's `surface-board` unit ran 1061.3 s locally against its 780 s budget, which it reports as a warning, not a failure. This change adds no step to the unit.
- The long gate, the whole scenario, ran in CI on Linux only; Windows and macOS are covered by CI's checks alone.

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
- [x] Local gates at `37f6922`: `just check-changed` passed (232 tests). The PR's CI is the pre-push gate.
- [x] Evidence: no before and after image, the change is not visible. The `just scenario (ubuntu-latest)` job at `37f6922` passed `surface-board` 401/401, the `welcome` check among them.
- [x] Review: approved at `37f6922` (carried from `acba73e`)
- [x] Verified at `37f6922`
- [x] CI green at `37f6922`

</details>

## Internal references

CR-608 (welcome-ops).
