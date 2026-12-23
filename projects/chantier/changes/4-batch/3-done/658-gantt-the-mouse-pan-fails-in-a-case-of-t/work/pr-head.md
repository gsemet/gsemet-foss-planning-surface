## Summary

A mouse drag was reported to still fail to pan the batch Gantt sideways, in a case nobody had reproduced. The Gantt was tried in a real Chromium browser across window widths, the file panel, zoom levels, drag starts, a running and a closed batch, and drags held across a repaint. No combination failed to follow the pointer by the definition used here, so behaviour is unchanged. One missing test case is added.

**The case is still needed.** If you see the drag fail, please tell us: window size, file panel open or closed, zoom level, the gesture (where it starts, which way), what happens, and whether the batch is running or closed.

## Deliverables

- A test case for a drag that starts on the pill at an arrow's origin, the one start the existing drag test did not cover.
- The reproduction matrix (in the details below).

No visible change, so no screenshot.

## Blast radius

- **1**: test files only; a plain `git revert` restores the previous state.

Grade: 1

## Autonomous decisions

- With nothing failing, no code is changed; a test is added only for the pill at an arrow's origin.
- The Gantt is not made wider than its box at zoom 1, and a drag still does not start on a CR row: both are open questions below.

## Known gaps

- **The reported case is not reproduced.** Only Chromium was tried, with no real touch gesture and no other browser.
- **At zoom 1 a wide window has nothing to pan sideways.** The chart is as wide as its box, so a horizontal drag cannot move anything. This is a likely source of the report. Should the Gantt be made wider than its box so that it always pans?
- **A drag from a CR row does not pan in a running batch.** Where the box overflows, such a drag can even scroll it against the pointer, because the browser selects text and scrolls by itself. Should a drag also start on a CR row, as it does on a Timeline lane head?

<details>
<summary>Details</summary>

## Changes

`tests/web_pan_drag.mjs` gains a `pill` case and `tests/test_web_pan_drag.py` expects it to pan.

## Impacts

None for users. The drag test now also covers the pill.

## Test plan

- [ ] New test case `pill` (no behaviour change: it also passes on the previous code)
- [ ] Local gates at `<sha7>`
- [ ] Evidence: reproduction matrix run at the base, before the test change
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

<details>
<summary>Reproduction matrix</summary>

