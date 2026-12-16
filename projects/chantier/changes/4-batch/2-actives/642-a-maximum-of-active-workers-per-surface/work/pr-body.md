## Summary

A project's batch has its own slots, but nothing capped the Drivers running at once across a whole planning surface. Several projects running batches together loaded the machine past what it could carry. This adds a surface limit beside each project's slots, with plain-words reasons when it holds a project back, and a fair order for freed slots.

## Deliverables

- New `surface.slots` and `surface.reservation` keys, read from the planning surface's root `chantier.yaml` only; refused in a project's file and for a project that plans in its own repository. Not set: no cap, today's behaviour.
- `take` and `order qa` are refused when the surface is full, above its limit, or the free slot is reserved for a less served project. `take --note "resume: ..."` and `take stack` are not checked.
- A slot freed by a hand-back, hold, park, cancel or finished QA order is reserved, for `surface.reservation`, for the least served project with a CR ready. A lapsed reservation is not passed on.
- A `surface-slot@1` journal line wakes the entitled project's watcher.
- One sentence says why a slot is held back, in `status`, `next` and the refusal of `take`.

## Blast radius

Grade: 2. Shared take and save paths change. With no `surface.slots` set nothing more is read or checked. Rolling back is a revert; the reservation file in the git folder is then ignored.

## Autonomous decisions

- Raising `order slots` creates no surface reservation; `access claim` neither uses nor writes a reservation.
- `surface-slot@1` also carries a `project` field.

## Known gaps

- The Timeline's slot series, the board's state and Configuration page, the web client and the docs follow in later commits of this PR.

<details>
<summary>Details</summary>

## Changes

- `core/surface_slots.py`, `core/surface_words.py`: count, ranking, reservations, the sentence.
- `commands/take_checks.py`, `commands/orders.py`, `commands/driver.py`: the surface check under the surface lock.
- `playbook/*`: the two keys and their checks.
- `hub/schemas*`, `hub/watch_lines.py`: the `surface-slot@1` line.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates at `<sha7>`:
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-642 (batch-36).
