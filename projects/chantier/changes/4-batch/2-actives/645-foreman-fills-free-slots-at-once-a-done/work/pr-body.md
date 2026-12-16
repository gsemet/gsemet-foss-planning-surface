## Summary

In a running batch a free slot could stand idle for hours while CRs were queued: `next` printed a take line for one CR, the Foreman waited for a go, and blocked CRs that had been cleared (round granted, wait cleared, unheld, out of context) were not offered at all. This change makes the Foreman fill every free slot at once from one list of takeable CRs, lets a hold be recorded on a queued CR, wakes the Chief of Staff once when a slot has stood free for 20 minutes, and shows idle slot time in the retro draft.

## Deliverables

- One list of takeable CRs (`status/takeable.py`, `status/words.py::takeable`): cleared CRs first, then queued ones, each in batch order. The due list, the board's "next" tag, the surface's idle-slot and hold-back sentences, the surface slot load and the stack's final check all read it.
- `next` prints one take item naming every takeable CR in order, each cleared one with its ground, the first CR's full `take` command and its `--note`; the stack driver's line says it holds no slot.
- `order hold` and `unhold` work on a queued CR; a held CR is not takeable and does not keep the batch moving.
- The slot watcher raises an idle-slot line when a slot has stood free for 20 minutes with a takeable CR, once per episode, and again 20 minutes after the stop of a previous one is seen gone.
- `retro draft` prints `idle slots:` lines (also with `--write`), from the events, built on `core/idle_slots.py`.
- Cards, help topics, the docs and `CONSTITUTION.md` follow, and the scenario checks the new lines.

## Blast radius

Grade: 2. The take advice, the board tag, the watcher and the stack's final check share the new list; a `git revert` restores the previous behaviour, but the watcher and the surface slot code need a check after it.

## Autonomous decisions

- Card figures in the size tests were raised only by the growth of the cards this change edits: `foreman.md` 5,497 to 6,099 bytes (+602), `chief-of-staff.md` 9,282 to 9,596 bytes (+314).
- `all_free` at the start of an idle window that began before the window is approximate in the retro draft.

## Known gaps

- **UNVERIFIED:** the stack driver's take line (it holds no slot) was proved by the unit tests and the long gate, not by hand against a forge.
- A pending hand-off: the web client's field for the tag was checked, not changed.

<details>
<summary>Details</summary>

## Changes

- `status/takeable.py`, `status/words.py`, `status/due.py`, `board/crs.py`, `core/surface_words.py`, `core/surface_slots.py`, `stack_final.py`: the list and its readers.
- `stack_upkeep.py`, `forge/watch_stack.py`, `forge/watch_lines.py`, `declare/watch.py`: the idle-slot check and its line.
- `commands/retro.py`, `commands/retro_draft.py`, `core/idle_slots.py`: the `idle slots:` lines.
- `commands/orders_hold.py`, `orders_reorder.py`, `stack_apart.py`, `stacks.py`, `status/now_next.py`: hold on a queued CR.
- Cards under `skills/chantier/references/`, `docs/`, `CONSTITUTION.md`, `scenario/`.

## Human decisions

The goal, the grounds of a cleared CR, the 20-minute alarm and the idle lines of the retro draft were decided with the user in the specification's grill.

## Impacts

Foremen and the Chief of Staff see one take item listing every takeable CR; a queued CR can be held; a free slot raises one alarm line after 20 minutes.

## Test plan

- [ ] New or changed tests (they fail on the previous code): `test_takeable*`, `test_watch_idle`, `test_idle_slots`, `test_stack_hold`, `test_retro_draft`, `test_stack_due`, `test_next_stack_upkeep`
- [x] Local gates at `e5d79bd`: `just check-changed origin/main`: pass; long gate `scenario`: pass
- [ ] Evidence: no screenshot, the change shows in command output
- [x] Review: approved at `e5d79bd`
- [x] Verified at `e5d79bd`
- [x] CI green at `e5d79bd`

</details>

## Internal references

CR-645, batch-36.
