## Summary

In a stack batch, a ready PR sitting on the default branch behind other changes' draft PRs got no merge ask until a second change turned ready, and `status` printed `alone asks: refused` while nothing told the steering session an ask was owed. Ready work then waited, with no line saying so. This change asks the user to merge the first ready PR at once, as a one-PR stack ask, and the batch goes on with the rest.

## Deliverables

- `next` lists the owed ask: `<cr> ready to merge, no stack yet, no ask yet` with the exact `asks "stack-ready-to-merge <cr> <pr>"` command, or the lone `ready-to-merge` ask when that PR is the only one of the chain. One item, never two.
- `status` flags every ready part of the stack that has no ask yet, with a `stack: …` line, from the same predicate as `next`, so the two never disagree. The line goes once the ask is sent.
- `judge <cr>` words the one-PR ask for that change (its link, its gaps and, under a local-run rule, its local-gate clause) instead of sending the reader to `forge-stack show`.
- A change counts as asked when an ask holds its `<cr>=<link>` pair, the short form `stack-ready-to-merge <cr> <pr>`, or its own `ready-to-merge`. The short form also stops a standing stack's last PR being listed again.
- The shape line reads `alone asks: through the stack's ask` where it read `refused`.
- Six help topics (`stack`, `stack-outside`, `stack-asks`, `merge-stack-ready`, `merge-series-stack`, `stack-checks`) say the same, briefly.

## Blast radius

Grade: 1. It only changes what `next`, `status` and `judge` print and which asks are counted as sent; nothing is merged, recorded or pushed differently, and the refusal of a plain `ready-to-merge` for a change that is not alone is untouched. A `git revert` restores the previous behaviour.

## Autonomous decisions

- The `status` line is printed from `commands/batch_status.py` rather than `stack_upkeep.status_lines`, because `status/due.py` imports `stack_upkeep` and the reverse import would be circular.

## Known gaps

- **UNVERIFIED:** the check added to `scenario/run_scenario.py` (the `status` flag before and after the lone ask) has not run yet; the long gate is to run it.
- The `final` delivery (one merge ask at the end) is a separate change; here `continuous-stack` is the only delivery and records no word.
- A shrunk stack whose last change keeps its `stacked` mark, so that a plain `ready-to-merge` is refused, is left as it is; only its short-form ask now counts as named.

<details>
<summary>Details</summary>

## Changes

- `stack_upkeep.py`: `names` (the changes an ask names), `single` and `single_owed` (the predicate: stack batch, no stack standing, no stack driver, no `take stack` due, exactly one ready change on the default branch, not yet named by an ask), and `grown` reads the short form.
- `status/due.py`: `stack_judges` builds the one item; it replaces the complete-stack item when that names only this change.
- `commands/judge.py`, `status/judge_words.py`: the first-case wording and the pair of that change alone.
- `commands/batch_status.py`: the `stack:` line. `stack_shape.py`: the shape line wording.
- Cards and `scenario/README.md`, `scenario/run_scenario.py`: the same wording; topic size figures in `test_help_topics.py`.

## Human decisions

- "Tout de suite": the first ready change is asked as a one-PR stack ask once it is based on the default branch.
- `continuous-stack` is the default delivery of a stack batch and, in this change, the only one.
- This change holds the one-PR ask, the short form counting as named, the `status` flag, the `alone asks` wording and the cards; the opt-in `final` delivery is a second change.

## Impacts

The steering session is told, in `next` and `status`, when a ready PR is owed an ask, and the user is asked to merge it without waiting for a second ready change. The shape line's `alone asks` has a new word.

## Test plan

- [ ] New or changed tests (they fail on the previous code): `test_stack_first_ready.py` (17 cases of `next`, `status`, re-listing, names, the short form in `grown`, `judge`), `test_stack_shape.py`, `test_help_topics.py`
- [ ] Local gates at `d984309`: None: the PR's CI is the pre-push gate (the Coder ran the fast gate, `just check-changed`, on the round's files: pass)
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [x] Review: approved at `d984309` (carried from `4e31f65`)
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-596 (batch-34), the first of two; the second is `stack-delivery-final-one-merge-ask-at-th`. It closes the inbox item `ready-crs-sit-in-draft-with-no-ask-parti`.
