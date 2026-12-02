## Summary

A change request handed back as ready could reach the user's merge with no verified verdict at its head. After a restack, a second `ship --conflict` voided every earlier pass and verdict again, `ship` printed `off: …` with no `carried:` line, and the stack driver (the agent that restacks and ships a stack of pull requests) cut that output with `tail`, so nobody saw the gap. This change makes the gap visible in the `handed back:` line, stops a second `--conflict` ship at the same head from voiding again, and tells the stack driver never to cut a `ship` output.

## Deliverables

Before and after, for a ready CR whose verdict was recorded at the previous head and which was restacked since:

| | `owed before the merge:` clause |
|---|---|
| before | lists nothing about the verdict |
| after | `… ; no verdict VERIFIED at abc1234` (seven characters of the head), unless a verdict VERIFIED or a carried verdict is recorded at that head |

```mermaid
flowchart LR
  S1["ship --conflict (head A)"] -->|"cuts: voids earlier passes"| V["verdict VERIFIED at A"]
  V --> S2["ship --conflict (head A again)"]
  S2 -->|"before: cut moved, verdict voided<br/>after: cut unchanged, verdict stands"| R["handback ready"]
  S2 --> S3["ship --conflict (head B)"]
  S3 -->|"new head: a new cut, as before"| R2["verdict voided"]
```

Choices: the new item is read from the record and events only (no git, no forge) and reuses the tests `next` already makes (`last_verdict`, `carry_at`), so the `handed back:` line and `next` agree. A release PR is exempt, as its hand-back needs no verdict.

## Blast radius

Grade: 1

Two small read-side changes (one clause of the status line, one index in the event scan) and two card lines. A plain `git revert` restores the previous behaviour.

## Autonomous decisions

- The new test of the second `--conflict` ship is in `test_carry_restack.py`, not `test_carry_ship.py`: that file would have passed the repository's 400-line limit.
- The stack-driver brief byte budget goes from 7,400 to 7,600 for the one added `Never:` line (128 bytes, rounded up to the next 100).

## Known gaps

- No step of the long scenario was extended: its only `--conflict` ship is followed by the refusal, with no verdict after it, so a second ship at the same head would be a new step.
- Two `--conflict` ships at two different heads, after a clean patch-id match, are not stopped by the same-head rule: the new `owed before the merge` clause catches them.

<details>
<summary>Details</summary>

## Changes

- `status/ready_line.py`: new `verdict_owed`; `owed()` adds `no verdict VERIFIED at <head7>` after the long-gate item.
- `commands/crs.py`: `conflict_cut` returns the last `ship --conflict` whose head no earlier `--conflict` ship of the CR had.
- `declare/delivery.py`: the `--conflict` help states that the first ship at a head cuts and a later one at the same head cuts nothing more.
- `references/topics/conflicts.md`: the same rule in the `--conflict` bullet.
- `references/stack-driver.md`: one `Never:` line, never cut a `ship` output with `tail`, `head` or any filter.
- Tests: `test_ready_line.py` (7 parametrized cases), `test_carry_restack.py` (2 cases), `test_brief_bytes.py` (the budget), and the prepared ready CRs of `test_ready_line.py` and `test_judge.py` now carry a verdict at their head.

## Impacts

The `handed back:` line of a ready CR with no verdict at its head names it. No visual change to the board or the pane.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_ready_line.py`, `test_carry_restack.py`
- [x] Local gates at `2c4ce9c`: `just check` pass (3449 passed, 39 skipped), `just eval-dry-run` pass (31 of 31), long gate `just scenario` pass
- [x] Evidence: no visual change; the tests above are the evidence
- [x] Review: approved at `2c4ce9c` (carried from `55ae4bb`, the reviewed uncommitted diff; committed as `2c4ce9c`)
- [x] Verified at `2c4ce9c`
- [x] CI green at `2c4ce9c`: 5 of 5 checks pass

## Internal references

CR-558 a-cr-is-never-ready-with-no-verdict-at-its-head-after-a-restack

</details>
