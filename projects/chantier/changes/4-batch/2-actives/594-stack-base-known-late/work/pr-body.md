## Summary

In a stack batch, a worker whose branch is not based on the change below it in the chain only learned it when `ship` refused, after the checks, CI and the long gate had already run (and a rebase then voided a passing long gate). This change prints that fact early, as a line at the commands a worker already runs, and tells it which base to rebase onto. Nothing new is refused.

## Deliverables

An `off chain:` line now appears wherever the head is read against the chain, using the same rule as `ship`'s refusal:

```mermaid
flowchart LR
  chain_check["chain_check: off_chain_case (one rule)"] --> ship[ship refusal, texts unchanged]
  chain_check --> gate[gate: start and end, and its log]
  chain_check --> push[push: after "pushed"]
  chain_check --> notes[round, note, phase]
  chain_check --> nxt[next: rebase step before gate]
  chain_check --> stack[stack: ready-made rebase note]
```

- `phase <cr> rebase` prints `chain base: <ref>` for a placed change or a live start branch, else `not placed yet: the base may change`.
- `next` advises "rebase onto …", "wait for …'s ship" or "fetch" before the long gate.
- `stack <crs>` prints the `[foreman→driver <cr>] note rebase: stacked on <below>` line to pass on.
- Choices: lines only (guide, do not constrain); `gate` runs as asked and says so; stack batches only.

## Blast radius

Grade: **1**. Printed lines and advice in stack batches; `ship`'s refusals are untouched. A plain `git revert` restores the previous behaviour.

## Autonomous decisions

- The ready-made rebase message of `stack` lives in `chain_check.py`, because `delivery.py` is at its line cap.
- An unplaced release change prints `not placed yet` at `phase rebase`, as the specification reads.

## Known gaps

- No screenshot is needed: no board pane or web client is touched.
- Unproven at the pushed head until the Verifier's pass: **UNVERIFIED:** all claims above.

<details>
<summary>Details</summary>

## Changes

- `chain_check.py`: `off_chain_case` (the shared rule), `off_chain`, `off_chain_lines`, `chain_base_lines`, `rebase_messages`; `refuse_off_chain` reads through it.
- `gate.py`, `push.py`, `driver.py`, `driver_notes.py`, `delivery.py`: print the lines.
- `core/driver_steps.py`, `status/advice.py`: the `chain` step of `next`.
- Cards `cr-ship`, `retake-stack`, `stack-restack`, `topics.json`; size figures in `test_help_topics.py`.
- `tests/test_chain_lines.py`.

## Human decisions

- `gate` off the chain says so and runs.
- Stack batches only.
- `stack <crs>` prints the ready-made message.
- A change `stack` has not placed is told "not placed yet".
- The rebase is done at the worker's rebase step, once the round is committed.

## Impacts

One more printed line in a stack batch when the head is off the chain; none otherwise. No visual change.

## Test plan

- [x] New or changed tests: `tests/test_chain_lines.py`
- [x] Local gates at `a4b3388` (carried from `c839cba`): fast gate (`just check-changed`) passes after the rebase; `just check` and `just eval-dry-run` passed before the first push; long gate `scenario` and CI below
- [x] Evidence: after at `a4b3388` (carried from `c839cba`) (tests, CI)
- [x] Review: approved at `a4b3388` (carried from `c839cba`) (round at `65d4fb7`, conflict move inspected)
- [ ] Verified at `<sha7>`
- [x] CI green at `a4b3388`

## Internal references

CR-594 stack-base-known-late

</details>
