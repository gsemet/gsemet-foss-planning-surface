## Summary

In a stack batch, `status` and `next` tell the steering session `take stack now` when enough changes are ready with a PR. Until now they said it for the batch's first stack only: once any change had been stacked, even one since merged, the reminder stayed silent for good. After a partial merge, or when later changes became ready with the stack driver gone, the mergeable part the user expects as soon as it exists waited for someone to remember the step. The reminder now comes back each time a stack is due.

## Deliverables

A stack is due again whenever two or more changes are ready with a PR and not stacked yet, no stack driver is recorded, and the batch is a running stack batch. Before and after, by case:

| Case | Before | After |
| --- | --- | --- |
| first stack: two ready, none stacked | due | due |
| a stack exists and a stack driver holds it | silent | silent |
| stack driver gone, every ready change stacked | silent | silent |
| partial merge, then two later changes ready, not stacked | silent | due, naming those two |
| one change ready, not stacked, beside a stack | silent | silent (two are needed) |

The new words, written once and used by both `status` and `next`:

```
status: stack: take stack now: CR-2, CR-3 ready with a PR, not stacked yet (`take stack --epoch <n>`)
next:   take stack now: CR-2, CR-3 ready with a PR, not stacked yet (`take stack --epoch <n>`)
```

```mermaid
flowchart LR
    forming["forming: ready with a PR, open dependencies ready"] --> due["stack_due: not stacked, two or more"]
    due --> words["take_stack_words (one copy)"]
    words --> status["status: stack_line"]
    words --> next["next: _takes"]
```

Grep proof, at `15b8453`: no `no stack made yet` and no "batch's first stack" is left in `src/`, `tests/`, `scenario/` or `references/`. The only "first `take stack`" left is in `mode-switch-p1.md`, which speaks of the first stack itself and stays true; the v0.12.0 release notes and claims are history.

## Blast radius

Grade: 1. Local to the reminder line that `status` and `next` print; no record, command or event changes. A plain `git revert` restores the old behaviour.

## Autonomous decisions

- The threshold stays two (`FORMING`) once a stack exists: one change ready beside a standing stack does not raise the reminder, as for the first stack. The separate `shape stack:` line of `status --refresh` is untouched.
- No reminder while a stack driver is recorded: its own notes carry what happens.
- The scenario adds no fixture for a later stack; the unit rows prove it. The scenario check after the first merge keeps its assertion (line absent) with its text corrected, since every ready change is stacked there.

## Known gaps

- The long gate is waived for this change in a stack batch and validated by another change in the batch; it was not run here.
- The docstring of `due` in `status/due.py` still says "a free slot to take (and the first stack)"; it is cosmetic and was not in the change's list of docstrings.
- Ready changes that sit in draft with no ask to the user are a separate gap and are not touched here.

<details>
<summary>Details</summary>

## Changes

- `stacks.py`: `stack_due` drops the test that silenced every stack once any change had `stacked` set, and names the `forming` changes that are not stacked, when two or more. New `take_stack_words` holds the words once; `stack_line` uses it. Docstrings and the `FORMING` comment drop "first".
- `status/due.py`: `_takes` builds the `next` line from `take_stack_words` instead of its own copy.
- `references/topics/stack-grows.md`: the clause "only for the batch's first stack" goes; the bullet says `status` and `next` name the take each time a stack is due, after a partial merge too.
- `scenario/README.md` and `scenario/run_scenario.py`: the rule and the expected line take the new words.
- `tests/test_stack_due.py`: `test_the_first_stack_is_due` becomes `test_a_stack_is_due`, with the rows of the table above. `tests/test_next_advice.py`: the new words, and a row for the partial merge that proves `next` names the two changes with no `restack owed` line beside them.

## Human decisions

- `status` and `next` say `take stack` every time a stack is due (ready changes, no stack driver holding it, or the stack left behind them), after a partial merge too, not only the first time.
- The gap of ready changes with no ask stays a separate change.

## Impacts

The steering session is reminded of a due stack each time, after a partial merge too. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_stack_due.py` and `test_next_advice.py`
- [x] Local gates at `15b8453`: `just check` pass (3025 passed, 19 skipped); `just eval-dry-run` pass (26 of 26 cases)
- [x] Evidence: grep proof above, at `15b8453`
- [x] Review: approved at `72e905f` (the round's diff against its base, committed as `15b8453`); the description re-inspected at `15b8453`
- [x] Verified at `15b8453`: real `status` and `next` runs on a scratch stack batch, first stack, partial merge, stack driver, all stacked, one unstacked
- [x] CI green at `15b8453`: just check on ubuntu, macos and windows, just scenario, just eval-dry-run

## Internal references

CR-534 take-stack-reminder-every-time. Work files: `work/coder/r1.md`, `evidence/grep-proof.md`.

</details>
