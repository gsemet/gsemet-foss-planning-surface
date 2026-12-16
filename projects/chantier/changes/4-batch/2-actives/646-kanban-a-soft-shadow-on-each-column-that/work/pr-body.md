## Summary

On the Batch page's Kanban tab each column scrolls its own cards, but nothing says so when a column holds more cards than it shows. A column now shows a small soft shadow at its top edge, its bottom edge, or both, while cards are hidden on that side.

## Deliverables

- Top shadow when the column is scrolled away from its top, bottom shadow when it is not at its end, none when all cards fit or the column is empty. An end counts as reached within 1 px, so a fractional position at a zoom other than 100 % leaves no shadow there.
- The shadow follows scrolling, live updates, window and column resizes (for instance the PR panel opening), the zoom and the small cards switch.
- It takes no click, hover, touch or wheel, is invisible to a screen reader, and moves no card nor changes the scroll length.
- Triage's columns (the same component) are unchanged.
- Screenshots: `2-actives` at the top (bottom shadow) and scrolled to the middle (both shadows), before at `75d163e`, after at `2378f8e`.

Before at `75d163e`, `2-actives` at the top:

![Before at `75d163e`, `2-actives` at the top](https://github.com/user-attachments/assets/9d95c086-bc26-4c9f-9745-6ce75a370b01)

After at `2378f8e`, `2-actives` at the top (bottom shadow):

![After at `2378f8e`, `2-actives` at the top (bottom shadow)](https://github.com/user-attachments/assets/7a3a1c81-bdbe-4fb5-a6c0-b56173aa835f)

Before at `75d163e`, scrolled to the middle:

![Before at `75d163e`, scrolled to the middle](https://github.com/user-attachments/assets/969da470-deb6-4eee-a9a6-e91e2cb975d4)

After at `2378f8e`, scrolled to the middle (both shadows):

![After at `2378f8e`, scrolled to the middle (both shadows)](https://github.com/user-attachments/assets/ba7e2900-a6cc-4045-a34f-241b530dd3ac)

## Blast radius

Grade: 1. Local to the Batch Kanban tab and the column sheet, off unless the tab sets it; a plain `git revert` restores the previous behaviour.

## Autonomous decisions

- The shadow is 16 px high, smaller than the Graph view's fades, since the columns are narrower; it reads as a fade, not a border.
- It is drawn by two sticky pseudo-elements of the column body, with negative margins so the scroll length is unchanged; CSS scroll-driven animations are not used since not every browser has them.

## Known gaps

- A classic (non-overlay) scroll bar was not exercised in the browser: the headless browser draws overlay scroll bars. The shadow takes no pointer event, so it should not cover one.

<details>
<summary>Details</summary>

## Changes

- `ui/shade.js` (new): the rule (`shadeOf`) and `bindShade`, which sets `data-shade` on each `.column-body` from a capture-phase scroll listener and a `ResizeObserver` on the columns and their cards, reading all then writing all.
- `views/batch-kanban.js`: binds it in `mount`, re-sets the states in `after` (a redraw loses them), removes both at cleanup.
- `css/components/column.css`, `css/tokens.css`, `DESIGN.md`: the shadow, its two tokens and the rule.
- `docs/web-board.md`: one sentence for the user; `docs/web-board/batch-pc.png` retaken so the page shows the shadow.
- Tests: the rule under Node (fits, top, middle, end, 1 px from each end) and the shadow's `pointer-events: none` in the shipped sheet.

## Human decisions

- A small shadow shows where a Kanban column can still scroll.
- Batch Kanban only; Triage's columns keep their look.
- The "dragged card" case means the drag of the board's background, since no card can be dragged there.

## Impacts

Users see a soft shadow at the edge of a Kanban column that can still scroll. No change to scrolling, drag, zoom or Triage.

## Test plan

- [x] New or changed tests (they fail on the previous code): 124 passed at `2378f8e`
- [x] Local gates at `2378f8e`: `just scenario` pass; the PR's CI is the pre-push gate
- [x] Evidence: before at `75d163e`, after at `2378f8e`
- [x] Review: approved at `186ab53`, committed as `2378f8e`
- [x] Verified at `2378f8e`
- [x] CI green at `2378f8e`

</details>

## Internal references

CR-646, batch-36.
