## Summary

On the Batch page's Kanban tab each column scrolls its own cards, but nothing says so when a column holds more cards than it shows. A column now shows a small soft shadow at its top edge, its bottom edge, or both, while cards are hidden on that side.

## Deliverables

- Top shadow when the column is scrolled away from its top, bottom shadow when it is not at its end, none when all cards fit or the column is empty. An end counts as reached within 1 px, so a fractional position at a zoom other than 100 % leaves no shadow there.
- The shadow follows scrolling, live updates, window and column resizes (for instance the PR panel opening), the zoom and the small cards switch.
- It takes no click, hover, touch or wheel, is invisible to a screen reader, and moves no card nor changes the scroll length.
- Triage's columns (the same component) are unchanged.
- Screenshots: pending.

## Blast radius

Grade: 1. Local to the Batch Kanban tab and the column sheet, off unless the tab sets it; a plain `git revert` restores the previous behaviour.

## Autonomous decisions

- The shadow is 16 px high, smaller than the Graph view's fades, since the columns are narrower; it reads as a fade, not a border.
- It is drawn by two sticky pseudo-elements of the column body, with negative margins so the scroll length is unchanged; CSS scroll-driven animations are not used since not every browser has them.

## Known gaps

- **UNVERIFIED:** the look in a real browser (size, equal scroll length, zoom, touch) is not yet proved.

<details>
<summary>Details</summary>

## Changes

- `ui/shade.js` (new): the rule (`shadeOf`) and `bindShade`, which sets `data-shade` on each `.column-body` from a capture-phase scroll listener and a `ResizeObserver` on the columns and their cards, reading all then writing all.
- `views/batch-kanban.js`: binds it in `mount`, re-sets the states in `after` (a redraw loses them), removes both at cleanup.
- `css/components/column.css`, `css/tokens.css`, `DESIGN.md`: the shadow, its two tokens and the rule.
- `docs/web-board.md`: one sentence for the user.
- Tests: the rule under Node (fits, top, middle, end, 1 px from each end) and the shadow's `pointer-events: none` in the shipped sheet.

## Human decisions

- A small shadow shows where a Kanban column can still scroll.
- Batch Kanban only; Triage's columns keep their look.
- The "dragged card" case means the drag of the board's background, since no card can be dragged there.

## Impacts

Users see a soft shadow at the edge of a Kanban column that can still scroll. No change to scrolling, drag, zoom or Triage.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates at `<sha7>`:
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-646, batch-36.
