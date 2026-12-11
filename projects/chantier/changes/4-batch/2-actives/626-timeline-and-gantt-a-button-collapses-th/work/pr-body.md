## Summary

On the board's Timeline and Gantt, the left column (the Gantt's two-line CR rows, the Timeline's lane heads) takes much room, above all on a phone. A button in each view's control bar now collapses it so that only the CR chip stays. At 760px or less the column starts collapsed; a tap on a collapsed CR shows its title in a tooltip.

## Deliverables

- A "CR column" button in the control bar of the Timeline and of the Gantt (not the Kanban), a real `<button>` with `aria-pressed`, an English and French label and title.
- One choice shared by both views, kept in the browser (`chantier.crColumn`, through the store's `pref`/`setPref`); with no kept choice, collapsed at 760px or less and open above, following the window live.
- Collapsed Gantt: each row shows the CR chip alone and the column narrows; the bars are redrawn against the rows.
- Collapsed Timeline: a CR lane head shows its colour square and chip; a lane with no CR number keeps its colour square alone; the head's set-back near "now" uses the narrower width.
- A tooltip naming the task on a collapsed head (the board's `.gt-tip` element, now on the Timeline too): on hover for a mouse or pen; on touch, the first tap shows it and opens nothing, a second tap on the same CR opens its folder, a tap on another CR moves it. A click, Enter and an open column behave as before.
- `DESIGN.md` and a few parametrized tests updated.
- Before (3c72735) and after (702554a) screenshots of the Timeline and the Gantt, phone then laptop:

| | Before | After |
|---|---|---|
| Gantt, phone | ![before gantt phone](./before-batch-gantt-phone.png) | ![after gantt phone](./after-batch-gantt-phone.png) |
| Timeline, phone | ![before timeline phone](./before-batch-timeline-phone.png) | ![after timeline phone](./after-batch-timeline-phone.png) |
| Gantt, laptop | ![before gantt laptop](./before-batch-gantt-pc.png) | ![after gantt laptop](./after-batch-gantt-pc.png) |
| Timeline, laptop | ![before timeline laptop](./before-batch-timeline-pc.png) | ![after timeline laptop](./after-batch-timeline-pc.png) |

- Not tried on a real phone.

## Blast radius

Grade: 1. Web client only (two views, one new module, CSS, DESIGN.md, tests); a plain `git revert` restores the previous behaviour.

## Autonomous decisions

- The width default follows the window live (a listener on the 760px query redraws) rather than being read once at load.
- A kept choice wins at every width in that browser.
- A collapsed Gantt row drops the PR number with the title and the state badge.

## Known gaps

- **UNVERIFIED:** behaviour on a real phone; only a touch emulation is proven.

<details>
<summary>Details</summary>

## Changes

- `js/ui/cr-column.js` (new): the shared state, button, tooltip and two-tap rule.
- `js/ui/pan.js`: the button, offered by Timeline and Gantt only.
- `js/views/batch-gantt.js`, `batch-gantt-tip.js`, `css/views/batch-gantt.css`: slim rows, one column-width variable.
- `js/views/batch-timeline.js`, `batch-timeline-lanes.js`, `css/views/batch-timeline.css`: slim heads.
- `js/i18n/en-batch.js`, `fr-batch.js`: the new words.
- `DESIGN.md`, `tests/test_board_pan_web.py`.

## Impacts

Board users see the new button; phone users see the two views collapsed by default.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at 702554a: none; the PR's CI is the pre-push gate (8 of 8 green)
- [x] Evidence: before at 3c72735, after at 702554a
- [x] Review: approved at 3c72735, committed as 702554a
- [x] Verified at 702554a
- [x] CI green at 702554a

</details>

## Internal references

CR-626, batch-35.
