## Summary

The Gantt tab of the web board's Batch page was tall and spoke another colour language than the Timeline: a large card per change, bars coloured by state, and the browser's own slow tooltip that a phone cannot open. It now reads denser and in the Timeline's colours.

## Deliverables

- Each change is a two-line row: its identifier, state badge and pull request link, then its title on the full width.
- Each bar takes the colour pair of that change's agent, the same as its lane on the Timeline. The end mark and the "not started" cross keep their state colours.
- Hovering or tapping a part of a bar opens the board's own tooltip: the change, the state, the span and how long it lasted.

Laptop, before `7fd0c72` then after `a8be038`:

![Gantt on a laptop, before](https://github.com/user-attachments/assets/03a63cd0-67eb-4a0c-84c4-51468375a0e1)
![Gantt on a laptop, after](https://github.com/user-attachments/assets/c66d15a0-7282-43f2-b8ea-639babbdbd4b)

Phone, before `7fd0c72` then after `a8be038`:

<img alt="Gantt on a phone, before" width="300" src="https://github.com/user-attachments/assets/316b31ce-7e51-45ed-b39a-d6a346eeff6f"> <img alt="Gantt on a phone, after" width="300" src="https://github.com/user-attachments/assets/a08292a2-e08f-432b-aa52-21c899aa507f">

The tooltip at `a8be038`, on hover and on a tap (before `7fd0c72` there was only the browser's own):

![The board's tooltip on a bar](https://github.com/user-attachments/assets/7d1693dc-e847-4de7-a6ba-d136decc9521)

<img alt="The tooltip after a tap on a phone" width="300" src="https://github.com/user-attachments/assets/f267db9c-310a-4d1e-8d1b-08d8401d3daa">

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Only the web client's Gantt tab; the Timeline reads its lane colour through a helper the two now share. No server, protocol, record or CLI change.

Grade: 1

## Autonomous decisions

- A started change with no lane on the Timeline gets a neutral ink, never a state colour.
- The end mark's tooltip shows the change, the end state and the end time, with no duration: the bar's segments carry it.
- The tooltip lives in its own module, because the Gantt module passed the linter's file size limit.
- The end mark and the "not started" cross keep their state colours, since they are markers and not bars.
- The tooltip opens on hover and on tap, with no keyboard focus on bar parts.

## Known gaps

- The bar parts take no keyboard focus: the row stays the keyboard's reading of a change.
- In a narrow row a long state word is cut with an ellipsis; its full text is a hover title, which a touch screen does not show.
- `docs/web-board/batch-gantt-pc.png` still shows the previous Gantt.

<details>
<summary>Details</summary>

## Changes

- `js/views/batch-gantt.js`: the two-line row replaces the card; bars get their lane's colour class.
- `js/views/batch-gantt-tip.js` (new): the tooltip, one element, placed inside the Gantt and the window.
- `js/model/timeline.js`: the lane colour class, shared with the Timeline.
- `css/views/batch-gantt.css`, `DESIGN.md`, `docs/web-board.md`, the English and French words.
- Tests: `test_board_gantt_web.py` (new), `test_board_design.py`, `test_board_pan_web.py`.

## Human decisions

- Row layout: line 1 identifier, state badge, pull request; line 2 the title on the full width.
- Bar colours by agent, as on the Timeline.

## Impacts

- Users of the web board see the new rows, colours and tooltip on the Gantt tab.
- Builds on the merged change that made the Batch views fill the window with pan and zoom.

## Test plan

- [x] New or changed tests (`test_board_gantt_web.py` fails on the previous code, seen at `25b2f0a`, carried since the later base change adds nothing these assertions read; it passes at `a8be038`)
- [x] Local gates at `a8be038`: `just scenario` passed (Windows); the PR's CI is the pre-push gate
- [x] Evidence: before at `7fd0c72`, after at `a8be038`
- [x] Review: approved at `a8be038` (carried from `2419398`: the rebase kept the same patch)
- [x] Verified at `a8be038`
- [x] CI green at `a8be038`

</details>

## Internal references

CR-622 `batch-gantt-rows-colours-tooltip` of batch-35, stacked on CR-621 (merged).
