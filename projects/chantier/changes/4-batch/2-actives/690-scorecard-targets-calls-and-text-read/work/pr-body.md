## Summary

The cost scorecard of an eval run aimed at the wrong things. Its target "fewer than 25 chantier commands per CR Driver" pushes toward fewer commands, but commands share model calls, so meeting it would not lower the cost. And no target limited the text an agent reads: for a role, the byte tests cap only its brief (the others cap shipped files, not what an agent reads), so text moved from a brief to a help topic left that cap.

## Deliverables

- The Driver-commands target is gone. The existing target on model calls per CR Driver (at most 45, the highest Driver) replaces it, unchanged.
- The scorecard shows the text each agent read (briefs, help and cards, in characters): the highest agent of each role and of the run, and a column per Driver.
- Three targets limit it to cost eval run 13's measure: CR Driver 52,321, stack driver 40,943, Foreman 46,183.
- The printed block says that the eval's cost per CR is not a real change's cost.

A missed target still fails nothing; exit codes do not change.

## Blast radius

The change is in the eval kit and its README only; no shipped CLI, card or agent changes. The result JSON keeps schema 1 and only gains keys. A plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- Text read counts cards read directly as well as briefs and help, so that text moved back into the cards is still counted. These agents read no card directly in runs 12 and 13, so the three limits are unchanged.
- The model-call target keeps its limit of 45: taking run 13's measure (51) would loosen an existing target.

## Known gaps

- On run 13, wall-clock minutes and the record-based quality figures now read `unknown` where the saved run file holds values: its batch was closed after that file was saved. The figures computed from transcripts are equal.

<details>
<summary>Details</summary>

## Changes

- `evals/kit/cost-targets.json`: `driver-commands` removed; `driver-text-read`, `stack-driver-text-read` and `foreman-text-read` added.
- `evals/kit/cost_scorecard.py`: `text_read_highest` per role and for the run, `text_read` per Driver line, the fixed note on the eval's cost before the figures.
- `evals/README.md`: the report keeps the note on the eval's cost; the kit table names the new figure.

## Human decisions

- The owner asked for these advisor recommendations to be applied for the batch as a whole (this change was not restated to the owner for approval): a target only, no failing test; CR Driver, stack driver and Foreman; run 13's measure as "no higher than"; calls per Driver replaces the Driver-commands target.

## Impacts

A run compared `--against` a result saved before this change shows the new figure as `unknown` in that column.

## Test plan

- [x] No new test or dry-run case: the existing `cost-scorecard` case still passes, and asserts nothing about the new figure, column, targets or note; they are proved on runs 12 and 13.
- [x] Local gates at `f3b8c68`: `just scenario` passes on Windows; otherwise the PR's CI is the pre-push gate
- [x] Evidence on runs 12 and 13 at `f3b8c68` (carried from `6d443cd`): before and after compared at `6d443cd`
- [x] Review: approved at `f3b8c68` (carried from `6d443cd`)
- [x] Verified at `f3b8c68` (carried from `6d443cd`)
- [x] CI green at `f3b8c68`

</details>

## Internal references

CR-690 `targets` (scorecard targets: calls per Driver and text read per agent), batch-37.
