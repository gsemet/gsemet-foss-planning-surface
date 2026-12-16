## Summary

The batch Gantt was reported not to pan sideways with the mouse while the Timeline does. Both views bind the same drag code, and no failing press (background, bar, end mark, cross, axis label) could be reproduced in a scripted run. This PR changes no behaviour and adds a test that pins the Gantt's drag.

## Deliverables

- A Node test (`tests/web_pan_drag.mjs`) with a Python wrapper (skipped without Node) driving the real `pan-drag.js` on a stubbed Gantt box: a mouse drag moves the box sideways from the background, a bar, an end mark, a cross and the axis labels; it does not from a CR row or a PR link, nor when the box has nothing to scroll.
- No screenshot: no visible change.

## Blast radius

Grade: **1**. Tests only; a plain `git revert` removes them.

## Known gaps

- **UNVERIFIED:** the owner's failing case is not reproduced; the likely one is a wide window at zoom 1, where the Gantt's content is as wide as its box so there is nothing to scroll and the drag is refused, as on a Timeline that fits. The Node test cannot show real CSS widths. Making the Gantt wider than its box at zoom 1 would be a behaviour change left to the owner.

<details>
<summary>Details</summary>

## Changes

- `skills/chantier/scripts/cli/tests/web_pan_drag.mjs`, `test_web_pan_drag.py`: new (the harness stubs the `Element` global, so it runs on Node 24).

## Test plan

- [x] New or changed tests (they fail on the previous code) No behaviour change: this is a pin test, so it passes on the previous code too.
- [x] Local gates at `dc4a3d7`: `gate scenario` (local long gate) pass.
- [x] Evidence: no visible change, no screenshot; the test run is in the Verified box.
- [x] Review: approved at `5eb5398` (round 1); the later commit `dc4a3d7` only gives the Node harness an `Element` global for Node 24
- [x] Verified at `dc4a3d7`
- [x] CI green at `dc4a3d7`

</details>

## Internal references

CR-643.
