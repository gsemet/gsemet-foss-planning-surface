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
- [ ] Local gates at `37f6922`: None: the PR's CI is the pre-push gate. Before the commit and the rebase, on the same patch: `just check-changed` passed, and `run_scenario.py --unit surface-board` passed 401/401, the `welcome` check among them.
- [ ] Evidence: no before and after image, the change is not visible; the proof is the scenario unit above
- [x] Review: approved at `37f6922` (carried from `acba73e`)
- [ ] Verified at `37f6922`
- [ ] CI green at `37f6922`

</details>

## Internal references

CR-608 (welcome-ops).
