## Summary

A study or pruning CR with a PR that the stack driver placed with `stack <cr>…` was silently left out of the chain: `stack` marked it and printed it, but the recorded order skipped it, so `push --unit stack` refused it, the CR above was planned on the wrong base and the forge stack could not be made with every PR. The "stack overdue" reminder then kept repeating although a stack driver had already tried.

## Deliverables

- A study or pruning CR that is placed in a stack and has a PR now stands in the chain: its base, `push --unit stack`, `forge-stack`, the readiness word and the release checks follow.
- `stack` prints the chain's recorded order and says why a named CR takes no place (`not in the chain: <cr> (<why>)`). `stack` with no CR and `take stack` list the open study and pruning CRs with a PR that are not placed (not one held or parked, or waiting for such a CR).
- When a CR joins below a PR that is already out of draft, the refusal of `ship` gives the stack's way out (back to draft, `stack --draft`, ship, `forge-stack rebuild`) and does not offer to rebase without the other CR's commits.
- After a stack driver ends without placing the due CRs, the watcher does not say `stack overdue` again; `status` says `stack not formed: …` until one of those CRs has something new or another CR joins the due ones.

## Blast radius

The chain's membership rule changes, and it is read by the stack commands, `ship`, `push` and the board. Series and parallel batches keep the previous behaviour, and so does a study or pruning CR that is not placed. A plain `git revert` restores the previous behaviour.

Grade: 2

## Autonomous decisions

The owner asked for the defaults to be taken on every open point. To check:

- The `take stack` event now records the CRs that were due at that moment, in its existing `crs` field. The specification asked that nothing new be recorded; earlier events cannot tell exactly which CRs were due then, so without it a CR that joined later could stay silent for good. A take recorded before this change has none, and the plain overdue rule applies to it.
- A study or pruning CR may stand in a stack when the stack driver places it. This reverses the earlier rule that such a CR is always merged apart.
- A stack driver that crashed cannot be told from one that found the stack impossible: in both cases `status` and the `take stack now` step remain, with no new watcher wake.
- The reproduction is done first in the scenario, then the fix; the overdue reminder does not repeat when the stack cannot form.

## Known gaps

- A restarted watcher may still tell once more that a stack nobody has tried to make is overdue.
- `forge-stack create` still calls GitHub for a one-PR stack, which GitHub refuses.
- **UNVERIFIED:** the state that made the reminder repeat in the reported run (its event log was not kept), and the real GitHub refusal: a fake forge and tests stand for them.
- When a CR that was already ready before a stack driver's take joins the due ones after it, the 30 minutes count from the latest event on it or on a CR it waits for, so a later note restarts them and moves the `ready since` time shown.
- The scenario's `stack` unit took 693.8 s against its 750 s budget on the last run, and 594.6 s to 718.9 s on earlier runs of this change (863.5 s, over budget, on the unfixed code): the margin depends on the machine's load.
- No macOS run is among this PR's checks: the branches below moved the macOS jobs to their own workflow.
- The whole scenario was not run on Windows for this change, only its `stack` unit: the CI's Ubuntu scenario job is the long gate here, and the Windows run is owed by the PR on top of the stack.

<details>
<summary>Details</summary>

## Changes

- `core/no_pr.py` `in_no_chain`: false for a study or pruning CR that is stacked and has a PR.
- `commands/driver_checks.py`: the release checks treat a placed study as any CR of the chain.
- `commands/delivery.py`, `commands/stack_rows.py`: what `stack` marks and prints.
- `commands/foreign_head.py`: the `ship` refusal of a head that carries another CR's commits, with the stack's way out; moved out of `commands/delivery.py`.
- `stack_upkeep.py`: a stack left unplaced, read from the events; `commands/driver.py` records on the `take stack` event the CRs then due.
- Cards, `CONSTITUTION.md`, `scenario/README.md`; card size limits raised by the measured growth (`TOPICS_TOTAL`, `REFERENCES_TOTAL`, the pruning driver's brief).
- `docs/cr-lifecycle-texts.md` and the description text of `docs/cr-lifecycle.svg` say the stack driver exception; nothing visible changes.
- `scenario/fake_gh.py` refuses a stack of fewer than two PRs; a new scenario case covers the study in a stack.

## Impacts

A stack driver sees which study or pruning PRs it has not placed and must name them in `stack <cr>…` to place them.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates: none is asked before the push at `1e52a7c`, the PR's CI is the pre-push gate
- [x] Evidence: before on the unfixed code, after on the code now committed as `46a4422` (`stack` unit 331/337, then 337/337)
- [x] Review: approved, committed as `46a4422`; the later move of the refusal to its own module approved, committed as `1e52a7c`
- [x] Verified at `1e52a7c`: the chain, push, forge stack and `ship` refusal by the scenario's `stack` unit (337/337); the overdue reminder by the real CLI on hand-written PR and hand-back records, carried from the pass before the restack, the later commits leaving the reminder's own code unchanged
- [x] CI green at `1e52a7c` (every check listed on the PR passed)

</details>

## Internal references

CR-671, batch-37.
