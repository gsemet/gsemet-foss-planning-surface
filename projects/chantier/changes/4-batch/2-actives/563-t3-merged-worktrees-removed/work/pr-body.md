## Summary

Telling chantier a second time that a pull request merged answered `already merged`, yet still added a numbered order, logged an event and printed a line to relay to the session that steers the batch. A repeated `order merged` now records nothing.

A real end-to-end evaluation run on T3 Code (`evals/results/real-foreman-2026-12-03-run7.md`) also ended with its merged worktrees and branches left in place. That is **not** a defect this PR fixes: the cleanup on `main` already handles that run's shape. This PR adds the test that holds it.

## Deliverables

A second `order merged <cr>` on a CR already merged:

```text
before                                         after
[chief-of-staff→foreman] order O-6: merged …   CR-101 already merged
CR-101 already merged                          (exit 0; no order, no event, batch.json unchanged)
```

```mermaid
flowchart LR
  A["order merged"] --> B{"CR already merged?"}
  B -- yes --> C["print 'already merged'; record nothing"]
  B -- no --> D["merge recorded, order added, batch may end"]
```

- It holds with and without `--epoch`, on a running and on a paused batch. The existing refusals (stale epoch, unknown, cancelled or abandoned CR) are unchanged, and so is a first `order merged`.
- A new test builds the shape of that run (a stack batch on T3 Code, every agent handed back, the stack's agent cleared, then the merges): every merged worktree and branch is gone and the batch pauses; the repeated merges then leave `batch.json` and `events.jsonl` byte for byte as they were.

**Why the evaluation run kept its worktrees.** The run did not execute the code under test: on that machine `uvx --from <checkout>` served a build cached from an older commit (`55ae4bb`), made before the change that clears a finished agent at merge existed. Its end-of-batch cleanup therefore found every agent still held and kept the worktrees, and the run's record lacks the event that clearing logs. With only that clearing removed from today's code, the new test fails because the merged CRs' agents stay held; it stops there, before its worktree assertions (run once, not committed):

```text
>       assert [cr(repo, c)["agent"] for c in merged] == [None] * count
E       AssertionError: assert ['thread:dele...mcp%3ACR-101'] == [None]
2 failed, 13 deselected
```

## Blast radius

Grade: 1

Local to `order merged` on a CR already merged; a plain `git revert` restores the previous behaviour.

## Autonomous decisions

- A repeated `order merged` exits 0 with its usual line and records nothing, rather than being refused: a repeat is harmless.
- A release change queued again after its release PR merged is left out, to be filed on its own.
- The cleanup keeps its rules unchanged (no `--force`, an unfinished or dirty worktree is kept and named); removing the clearing once, uncommitted, is taken as enough proof for the cleanup half.
- The order handler marks that it changed nothing, and the command then returns before recording, so no other order kind is affected.
- The test also covers a batch still running (only the first CR merged), besides the ended and paused one.
- The setup of one cost-report test was changed: it marked a CR merged by hand and then relied on the repeated `order merged` to log an event. The order now does the merge itself; its assertions are unchanged.

## Known gaps

- The stale cached build behind the evaluation run is not fixed here: until it is, another run from the same checkout can execute old code.
- A release change that is queued again after its release PR merged still records a second `order merged`.
- Orders already recorded by repeats are not repaired.
- On Windows with git 2.56, the scenario steps of the planning surface's writer fail intermittently (`git rebase --continue` exits 128), on the base commit too. This change does not touch the writer.
- The long scenario ran at this head on Linux in CI only. On Windows only the unit that holds the edited check was run, on the same changes before they were committed, with the failure above.

<details>
<summary>Details</summary>

## Changes

- `commands/orders_word.py`, `orders_apply.py`, `orders.py`: a repeated `order merged` returns its line and records nothing.
- The orders card line for `order merged`, and the scenario's check and its README line.
- Tests: `test_batch_end_routes.py` (new), `test_cost_reading.py` (setup only).

## Impacts

A repeated `order merged` prints no relay line, since there is no order to name. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code): the new test fails before the fix on the repeated-merge assertions, and passes with it
- [x] Local gates at `5f9ac1c`: `just check` (3592 passed, 39 skipped), `just eval-dry-run` (34 of 34 cases)
- [x] Evidence: before at `0abd626` (the new test, 2 failed), after at `5f9ac1c` (passes within `just check`)
- [x] Review: approved at `5f9ac1c`
- [x] Verified at `5f9ac1c`
- [x] CI green at `5f9ac1c`: `just check` (ubuntu, macos, windows), `just eval-dry-run (ubuntu-latest)`, `just scenario (ubuntu-latest)`

## Internal references

CR-563 563-t3-merged-worktrees-removed.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

</details>
