## Summary

A project's batch has its own slots, but nothing capped the Drivers running at once across a whole planning surface. Several projects running batches together loaded the machine past what it could carry. This adds a surface limit beside each project's slots, with plain-words reasons when it holds a project back, and a fair order for freed slots.

## Deliverables

- New `surface.slots` and `surface.reservation` keys, read from the planning surface's root `chantier.yaml` only; refused in a project's file and for a project that plans in its own repository. Not set: no cap, today's behaviour.
- `take` and `order qa` are refused when the surface is full, above its limit, or the free slot is reserved for a less served project. `take --note "resume: ..."` and `take stack` are not checked.
- A slot freed by a hand-back, hold, park, cancel or finished QA order is reserved, for `surface.reservation`, for the least served project with a CR ready. A lapsed reservation is not passed on.
- A `surface-slot@1` journal line wakes the entitled project's watcher.
- One sentence says why a slot is held back, in `status`, `next`, the refusal of `take` and the board; the board shows the same words per project and per CR, with the surface's figure ("Surface 5 of 6", or "5 running, limit 3" above the limit).
- The board's Configuration page has a group for `surface.slots` and `surface.reservation`, saved to the surface root's `chantier.yaml`; a raise frees slots.
- `project.state` carries `batch.timeline.slots` (the project's and the surface's slots over time, from the projects' events) for the Timeline to draw later; the `open` event records the batch's slots.
- Screenshots, on the demo with a surface limit of 2 (taken before this change and after it; the rebases onto CR-637 and main changed no screen):
  - Batch head and Slots card: before ![batch before](https://github.com/user-attachments/assets/5e594e29-1246-49eb-a1d5-52dfe1eb0b9b) after ![batch after](https://github.com/user-attachments/assets/7d2f4c11-db60-4867-b47f-8f50c5b3954c)
  - The project's Home card: before ![project before](https://github.com/user-attachments/assets/c122e659-f8dc-4210-8621-9e4126c15c04) after ![project after](https://github.com/user-attachments/assets/8cbcab6f-2eac-4015-94be-626b1c2f446a)
  - Configuration, Limits tab (the new "The whole surface" group; the before shows the base's own `unknown key "surface"` line): before ![config-limits before](https://github.com/user-attachments/assets/42a58696-ee35-497a-ac4d-8c1b85ee1fd8) after ![config-limits after](https://github.com/user-attachments/assets/a6a33854-abfa-4834-a308-d7313009cd97)
- The cards' size figures in `test_help_topics.py` are raised for the new lines: topics 370,500 → 371,153 bytes, references 701,500 → 703,253 bytes (measured on the merged cards).

## Blast radius

Grade: 2. Shared take and save paths change. With no `surface.slots` set nothing more is read or checked. Rolling back is a revert; the reservation file in the git folder is then ignored.

## Autonomous decisions

- Raising `order slots` creates no surface reservation; `access claim` neither uses nor writes a reservation.
- `surface-slot@1` also carries a `project` field.

## Known gaps

- The Timeline's slot lines are not drawn here; this PR serves their data only.

<details>
<summary>Details</summary>

## Changes

- `core/surface_slots.py`, `core/surface_words.py`: count, ranking, reservations, the sentence.
- `commands/take_checks.py`, `commands/orders.py`, `commands/driver.py`: the surface check under the surface lock.
- `playbook/*`: the two keys and their checks.
- `hub/schemas*`, `hub/watch_lines.py`: the `surface-slot@1` line.
- `core/slot_series.py`, `board/times.py`, `board/state.py`: the slots over time and the board's fields.
- `board/config_api.py`, `playbook/edit*.py`: the surface keys' saves.
- `clients/web/`, cards, docs and `AGENTS.md`: the figures, the group, and the rules.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `c1e22ae`: long gate `scenario` pass (Windows; a first run failed on a 3 s lease window under load, the rerun passed); `just check-changed` on the base branch passes
- [x] Review: approved in round 5, carried to `c1e22ae` by the rebases onto CR-637 and main (same patches)
- [x] Verified at `c1e22ae`
- [x] CI green at `c1e22ae`: every job passes (`gh pr checks 667`)

</details>

## Internal references

CR-642 (batch-36).

