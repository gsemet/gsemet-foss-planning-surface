## Summary

When a change request leaves a batch, the change requests stacked on it can keep its unmerged
commits. Until now chantier guarded that case only for a release that left or was abandoned: for any
other change request, a request above it could read "ready to merge" while still carrying changes
that had been dropped. This extends the guard to every change request that leaves.

## Deliverables

What a user now sees when a change request leaves a batch (a drop, in a stack, a series or a
parallel batch):

| | Before | After |
| --- | --- | --- |
| Marked requests above | none, unless a release left | every started request above it, or whose `after` names it, or that waited with it when it was held or parked |
| Their reading | "ready to merge" | `PR in draft` and `do not merge: carries <cr>'s changes` |
| `order drop` output | no route | `<crs> carry <cr>'s changes: do not merge them until it is out`, then the notes that take the changes out |
| `ship` of such a head | accepted | refused while the head still holds a commit (or a copy of the patch) of the dropped request; cleared on a clean head |

```mermaid
flowchart LR
  drop["order drop (any CR)"] --> mark["carries.mark (3 rules)"]
  mark --> rec["Carry on each CR above"]
  mark --> route["carries.route (printed)"]
  rec --> status["status / judge / board: do not merge"]
  rec --> ship["ship: cleared_marks"]
  ship -->|head holds its commits| refuse["refused"]
  ship -->|clean head| clear["mark cleared"]
```

Choices:

- The mark, its words and its rail are the release's, unchanged: one function marks, whatever the kind of request.
- The mark is read from the record alone, so no git read can block a drop.
- A request that carries two marks (a release's and another's) reads, checks and clears each on its own.
- No automatic restack: the route is printed and the steering session runs it.

## Blast radius

Grade: **2**. The mark and the `ship` rail are shared by every drop in every batch mode; a request
wrongly marked reads "do not merge" until its next clean `ship`. A plain revert restores the previous
behaviour; the record's key (`release`) is unchanged, so nothing needs migrating.

## Autonomous decisions

- A started request that waited with a held or parked dropped request is marked even if it is itself held or parked: it gets no step in the route, and `ship` refuses it once it is back until its head is clean. This is the specification's rule 3 applied literally.
- In a stack or a series, dropping a held or parked request marks every started request above it in the order, though some no longer stand on its branch; the next clean `ship` clears them with no rebase.
- When one request carries two marks and a release stands on a dropped request below it, the commits of the lower mark count only under that mark (`_marks_under`), otherwise the release's check refused the lower request's commits in its own name. Found by the two-mark `ship` test.

## Known gaps

- `just test` runs above its 30 s allowance. It took 299 s on a machine shared with other sessions and 143 s at the rebased head; the focused files run in about 8 to 41 s, the two new git-heavy `ship` tests about 10 s each, to measure again on a quiet machine.
- The working-request test is parametrized over the kind of request only. Mode and destination are covered by the first test.
- The five card sentences were edited against a base that lacks the batch's other card changes. They are re-read at the head those changes land on.
- The local long gate is waived for this request. The pipeline's `just scenario (ubuntu-latest)` passed at the pushed head, and the scenario drops requests in about ten places, where a drop of a shipped request with a started request above it now adds lines.
- A commit rewritten while a conflict was resolved is another patch and is not detected. This is out of scope, as for a release.

<details>
<summary>Details</summary>

## Changes

- `commands/orders_drop.py`: every dropped request is marked; the dependents of a held or parked request are read before it is unheld and passed to `mark` and to the held request's line, which drops its tail when the mark names a dependent.
- `commands/carries.py`: `mark` applies the three rules (above it in a stack or series; its `after` in every mode; a held or parked request's dependents); `route` words it for a request, and a parallel batch gets the series notes without the "series, bottom up" prefix.
- `commands/orders_abandon.py`: passes the dependents of an apart release to `mark`.
- `commands/release_rail.py`: `cleared_marks` reads each mark on its own, with a parallel-batch reading of "under" (the marked request's other open `after` requests and the leaving request's own `after` requests that do not carry the mark).
- Docstrings and messages say "change request" for a mark; the card sentences that said "release" alone (`stack-drop`, `retake-notes`, `drop`, `order-drop`) and row R2 of `docs/protective-rules.md`.
- Tests: `test_release_carries.py`, `test_release_rail.py`, `test_hold_live.py`, `test_park_back.py`, `test_order_drop_to.py`.

## Human decisions

- The release rail extends to any change request that leaves a batch: the requests stacked on it read `do not merge: carries <cr>'s changes`, nothing starts on it, `order drop` prints the route.
- The dependents of a dropped held or parked request are marked, and the mark replaces the held request's tail so the instruction is printed once.
- Requests whose `after` names the dropped one and that started on its branch are marked in every mode, with no change to what `start_on` records.
- Reuse the release's mark and wording; no automatic restack; the mark clears as for a release.

## Impacts

Users see `do not merge: carries <cr>'s changes` and a route after dropping an ordinary or fix request. No visual change.

## Test plan

- [x] New or changed tests (the dropped-request cases fail on the previous code): `test_release_carries.py`, `test_release_rail.py`, `test_hold_live.py`, `test_park_back.py`, `test_order_drop_to.py`
- [x] Local gates at `72e905f` (carried from `a85f463`, same tree): `just check` (3019 passed, 19 skipped), `just eval-dry-run` (26 of 26 cases as expected)
- [x] Evidence: before at `e3a7f3a`, after at `72e905f` (carried from `a85f463`): a 15-case probe drives the CLI on prepared batches (drop in a stack, a series and a parallel batch; middle of three; held and parked; two marks; `cancel`), and the seven focused test files pass (130 tests)
- [x] Review: approved at `72e905f` (carried from `a85f463`, itself carried from `2b67758`: the same diff, rebased clean)
- [x] Verified at `72e905f` (carried from `a85f463`: clean rebase, identical tree)
- [x] CI green at `72e905f`: `gh pr checks 503`: `just check` (macos, ubuntu, windows), `just eval-dry-run` and `just scenario` (ubuntu) pass

## Internal references

CR-530 any-cr-that-leaves-a-batch-leaves-nothing-behind-in-the-stack (batch-33; the long gate is waived, validated by a later request of the batch).

</details>
