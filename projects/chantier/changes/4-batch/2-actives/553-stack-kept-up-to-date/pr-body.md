## Summary

In a stack batch, a pull request that turns ready while a stack already stands was easy to miss: the "take the stack" reminder stayed silent unless two PRs were waiting, a running stack driver was told nothing about a newly ready PR, and nothing showed that a stack had been overdue for a while or that its mergeable part had grown. This change makes the stack follow the deliveries: one ready PR beside a standing stack is now due, the steering session is told what to do at the moment the PR turns ready (and only when there is something to do), `status` shows the stack's state and an overdue stack, and a stack whose mergeable part grows gets its ask again.

## Deliverables

The rule, before and after (a stack batch, ready PRs with no stack driver recorded):

| Situation | Before | After |
|---|---|---|
| no stack stands, 1 ready PR | nothing due | nothing due |
| no stack stands, 2 ready PRs | `take stack` due | `take stack` due |
| a stack stands, 1 ready PR not stacked | nothing due (the shape line said "take stack": the two disagreed) | `take stack` due |
| a stack driver runs, a PR turns ready after its start | nothing | a note to the driver is due (`ready: <cr>`) |
| a stack due for 30 minutes | nothing | `stack overdue: <crs> (<PRs>) ready since <HH:MM>` in `status` |
| the mergeable part of the stack grew since the last stack ask | nothing | a `judge` item and the stack's ask again |

```mermaid
flowchart LR
    stacks["stacks.py: standing, needed, stack_due"] --> upkeep["stack_upkeep.py: step_lines, unnoted, overdue, state_line, grown"]
    stacks --> shape["stack_shape.py: next_step"]
    upkeep --> due["status/due.py: take, grown judge item"]
    upkeep --> judge["commands/judge.py: next: line"]
    upkeep --> status["commands/batch_status.py: stack lines"]
```

Impactful choices:
- one stack at a time per batch; a ready PR joins the top of the standing stack, in readiness order;
- a running stack driver is never doubled: a PR that turns ready is a note to it;
- the 30-minute delay is a constant, not a configuration key;
- the mergeable part's growth is read as a set (a PR the last stack ask did not name), so a restack, a shrink or the owner merging the top send no ask.

## Blast radius

Grade: 1

The change is advice and printed lines read from the record and the journal, plus topic text. Nothing it adds writes a record; a plain `git revert` restores the previous lines. The one other visible behaviour change is in a paused stack batch: the shape line no longer says `take stack`; it says `parallel until 2 ready with a PR` with no stack standing, and `take stack at the next ready CR or merge` beside a standing stack.

## Autonomous decisions

- `standing(d)` and the threshold stay in `stacks.py` instead of the new `stack_upkeep.py`: the other way makes an import cycle that the project's structure test refuses.
- The PRs in the take line are each CR's shown PR link, joined with `, `, the same link the stack's ask uses.

## Known gaps

- The Chief of Staff's wake for an overdue stack is not in this change (a separate change follows): until then the overdue line is seen at the next `status` or report.
- The stack line is the record's view, not the forge's; `forge-stack show` stays the check before an ask.
- A real Foreman acting on the new lines is behavioural and is not proven here.

<details>
<summary>Details</summary>

## Changes

- `stacks.py`: `standing`, `needed`, and the threshold in `stack_due` (1 beside a standing stack, 2 otherwise); the old take line and `stack_line` moved out.
- `stack_upkeep.py` (new): `unnoted`, `step_lines`, `overdue`, `mergeable`, `state_line`, `grown`, `status_lines`.
- `stack_shape.py`: `next_step` reads `stack_due` instead of its own copy.
- `status/due.py`: the stack's step as a `take` item, one `judge` item when the mergeable part grew.
- `commands/judge.py`: a hand-back in a stack ends with `next:` and the step.
- `commands/batch_status.py`: `status` prints the step line, the overdue line and the state line.
- Topics `stack`, `stack-grows`, `stack-joins`, `stack-asks`, `merge-stack-ready`.
- Tests and the scenario's stack section.

## Human decisions

- The rule: two ready PRs make a stack, a third is added to it with the existing tools, a new stack starts when the old one is merged and two more are ready.
- A PR that turns ready while a stack driver runs is passed to it as a note: no second driver, no extra restack.
- The steering session is told only when there is something to do, naming the PRs.
- A stack overdue after 30 minutes shows in `status` and the report, in local time, with no ask to the owner.
- The owner learns the stack's state from `status` and the mini status; the Chief of Staff is woken by the stack's ask when the mergeable part grows.
- The overdue wake is a separate change after this one.

## Impacts

`status`, `next --epoch` and `judge` print new lines in a stack batch; nothing else is visible. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_stack_due.py`, the new `test_next_stack_upkeep.py`, `test_stack_shape.py`, `test_judge.py`, `test_next_advice.py` (two constants), and the scenario's stack unit
- [x] Local gates at `8a74b97`: `just check` pass (3498 passed, 39 skipped); `just eval-dry-run` pass (31 of 31)
- [x] Evidence: before at `022626f`, after at `8a74b97`: `status`, `next --epoch` and `judge` run on prepared stack records at both heads; the base prints none of the new lines (take line beside a standing stack, note to the running driver, `stack overdue:` at 31 minutes and none at 29, the mergeable-part line and its `judge` item, `judge`'s `next:` line)
- [x] Review: approved at `022626f` (the round's worktree, committed as `8a74b97`)
- [x] Verified at `8a74b97`; the local long gate `scenario` passed at `8a74b97` on Windows
- [x] CI green at `8a74b97`: `just check` on ubuntu, macOS and Windows, `just eval-dry-run` and `just scenario` on ubuntu

## Internal references

CR-553 stack-upkeep.

</details>
