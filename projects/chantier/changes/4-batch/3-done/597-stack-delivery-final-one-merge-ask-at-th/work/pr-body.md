## Summary

For a stack batch, the user can choose when they are asked to merge. The default stays "ask as soon as a bottom part of the stack is mergeable" (`continuous-stack`). A new opt-in delivery, `final`, asks once, when everything the user has to merge is ready, which suits a night run. In an earlier batch the user had ordered one whole stack and was still asked about partial stacks four times first.

## Deliverables

- `open --delivery continuous-stack|final` and `order delivery --note continuous-stack|final` (either direction, any time before the batch closes). A word already in force prints one line and records nothing. An absent value reads as `continuous-stack`, so existing records need no migration.
- One predicate decides when the `final` ask is due: the stack is complete, or nothing more can move. `next`, `status`, `judge`, `asks` and the shape line all read it.
- While the ask is not due: `next` lists no stack ask, `judge` prints `no ask:` and records nothing, `asks` records the ask with a "not due" mark, and the shape line reads `alone asks: held until the stack's one ask`.
- Once due, the single ask names what is left out and why (`left out: <cr> <why>`) and the PRs to merge after a release is published (`after <release> is published: ...`).
- `status` shows a `stack delivery:` line for stack batches, and `STATUS.md` and `STATUS.json` carry the delivery.
- A new help topic, `stack-final`, holds the rules for the Foreman and the Chief of Staff; the related topics and `docs/use-cases-foreman.md` point to it.

### `status --refresh` of one prepared stack batch

#### continuous-stack (the default)

```text
shape stack: next parallel until 2 ready with a PR; stack driver: none; native stack: absent; alone asks: allowed for CR-101 only
shape: stack: read `$CHANTIER help stack` now and after each compaction
stack delivery: continuous-stack (asked as the mergeable part grows)
stack: CR-101 handed back ready-to-merge, no ask yet (`asks "ready-to-merge CR-101 …"`)
```

#### final

```text
shape stack: next parallel until 2 ready with a PR; stack driver: none; native stack: absent; alone asks: held until the stack's one ask; delivery: final
shape: stack: read `$CHANTIER help stack` now and after each compaction
stack delivery: final (one ask when the stack is complete; 1 of 3 ready; to come: CR-102, CR-103)
```

(no `stack:` ask line: the ask is not due while CR-102 works.)

## Blast radius

Grade: 2. The change touches the shared ask logic of `next`, `judge`, `asks` and `status`, but the default delivery keeps today's output. Reverting the PR restores the previous behaviour; a `delivery` key left in a record is ignored.

## Known gaps

- The web board and `chantier live` do not show the delivery.

<details>
<summary>Details</summary>

## Changes

- `core/records.py`: new `delivery` field of the batch record.
- New `stack_final.py` (the predicate and its reading) and `stack_read.py` (readers shared with `stack_upkeep.py`); delivery words moved to `stack_words.py`.
- `status/due.py`, `status/judge_words.py`, `commands/judge.py`, `rails_release.py`, `stack_shape.py`, `status/views.py`, `status/markdown.py`, `status/ready_line.py`: read the predicate.
- `declare/` and `commands/` opening and orders: the two entry points.

## Impacts

Users who say nothing see no change. Users who pick `final` get one merge ask at the end, with the reasons for anything left out.

## Test plan

- [x] New or changed tests (they fail on the previous code): `tests/test_stack_final.py`
- [ ] Local gates: `scenario` passed at `0001390` (long gate, local run)
- [x] Evidence: after at `0001390` (real CLI flow in a scratch project; no before: new feature)
- [x] Review: approved at `0001390` (carried from `d984309`: the round-2 pass, over a rebase onto the restacked base that had conflicts in 5 files; fast gate passed at `0001390`)
- [x] Verified at `0001390`
- [x] CI green at `0001390`

</details>

## Internal references

CR-597, batch-34, after CR-596.
