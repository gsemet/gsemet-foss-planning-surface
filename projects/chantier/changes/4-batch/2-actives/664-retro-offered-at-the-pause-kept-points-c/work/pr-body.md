## Summary

Today a retrospective is written and criticised at every batch pause without being asked for, and at every release. After this change the user is asked at the pause whether they want one. Nothing is drafted before their yes, and only the points they pick are filed.

## Deliverables

- At the pause, the Chief of Staff gives the completion report and offers the retro (yes or no). On a yes it is written and judged as before, then the kept points are shown with ideas of what could be done with each, none recommended. Only the picked points are filed.
- Factory batches get the same offer at each pause; the close still waits for the user's word.
- The release agent no longer writes a retro file. It records problems as plain notes, which the steering session drafts from on a yes.
- The line the CLI prints at the pause says the retro is offered. No new command, flag or record key.
- Cards, user docs, diagrams and eval runbooks say the same.

## Blast radius

Mostly agent instructions and documentation; the CLI change is printed text only. It changes how every batch ends. A plain `git revert` restores the previous behaviour.

Grade: 2

## Autonomous decisions

- The release retro's problems are kept as notes on the release item, so that what only the release agent saw is not lost.
- In cost evals the operator answers yes to the retro offer, so that runs stay comparable with the earlier ones.
- In a factory batch, a yes that comes after new work has started waits for the next pause and covers both periods.
- The automatic retro over the whole factory batch at close is removed; the user can still ask for one.

## Known gaps

- **UNVERIFIED:** that a live Chief of Staff really asks and waits. No test proves it; the first pause after the merge shows it.
- Cards load live from the main checkout: a Foreman or Chief of Staff already running keeps the old rules until it reloads.

<details>
<summary>Details</summary>

## Changes

- Steering and Chief of Staff cards, the retro, factory, release and completion-report topics.
- `commands/endpause.py`, `commands/retro.py`, `declare/retro.py`: printed text.
- A new row in `docs/protective-rules.md`; `README.md`, tutorial, use cases, diagrams and eval runbooks.
- Tests: the pause's `next:` line writes no retro file; the shipped cards tie the retro to the user's yes. Byte figures raised in `test_help_topics.py`.

## Human decisions

- The owner asked for the default on every open point. The defaults, decided by the Chief of Staff and **not the owner's own answers**, are to be reviewed here: the retro is offered at the pause (factory batches included), nobody writes it before a yes, kept points are presented with proposals, only the picks are filed, and a release retro follows the same rule.
- The four open questions of the specification were each answered with the proposed default (yes), also by the Chief of Staff. They are the four bullets under Autonomous decisions.

## Impacts

A retro now costs nothing unless the user asks for it, and the offer says it adds to the batch's cost.

## Test plan

- [ ] New or changed tests: the pause prints the new `next:` line and writes no retro file; the shipped cards tie the retro to the user's yes
- [x] Local gates at `d8243f0`: None: the PR's CI is the pre-push gate
- [ ] Evidence: diagrams before at `19ec4d0`, after at `d8243f0`
- [x] Review: approved at `d8243f0` (carried from `40216bd`)
- [ ] Verified at `d8243f0`
- [ ] CI green at `d8243f0`

</details>

## Internal references

CR-664 "Retro offered at the pause; the user picks what is filed", batch-37.
