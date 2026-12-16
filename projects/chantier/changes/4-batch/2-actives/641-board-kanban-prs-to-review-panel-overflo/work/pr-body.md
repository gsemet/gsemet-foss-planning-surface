## Summary

On the web board's Batch page, the "PRs to review" block was drawn as two framed boxes in the panel above a view (the header, then the list), with the draft PRs in the second one, and it had no maximum height, so a long list pushed the kanban columns down. The Batch kanban also had no zoom and no way to see many CRs at once. This PR makes the block one framed item with the drafts inside, caps its height with an inner scroll, and gives the kanban a zoom and a very-small-cards toggle.

## Deliverables

- **One item.** The block is one frame: the "PRs to review" header, the PRs to review, then the drafts under their own "PRs in draft, not to merge yet" line. It looks the same beside a view, below a view and in the panel above a view; only the panel's header is a button.
- **A cap.** The block is no taller than 40 % of the window's height at every width and on every tab that shows it, touch screens included; the header stays visible and the list scrolls inside. Beside a view on a wide page it is as tall as the view (Kanban, Timeline, Gantt) or as the window (Graph, Time cards). A short list keeps its own height, and the views keep their 200px floor. The "Open PRs" lists of Home and the overview get the same cap.
- **Kanban zoom.** − and + buttons, Ctrl + wheel and a two-finger pinch scale the whole card, text included, from 50 % to 150 %, on the three columns at once. The control bar is always shown on this tab.
- **Very small cards.** A toggle in the same bar draws one-line cards: the CR number, the state icon and the first letters of the title (the full title is the tooltip). A click or Enter opens the CR's folder; the open CR stays marked.
- **Remembered per browser.** The zoom and the toggle are kept through the client's preferences; with the storage off both still work until the page is closed.
- The two pictures of the Batch page in `docs/web-board/` are made again.
- Screenshots, each pair captioned `before 0e1b3d7` / `after feaaa93`: the Kanban and Graph tabs on a phone (375px) and a laptop, the list scrolled to its end, the Kanban zoomed out and with very small cards

**Kanban, phone, panel open** (before `0e1b3d7`, after `feaaa93`)

![before 0e1b3d7 kanban phone](https://github.com/user-attachments/assets/4306d37a-6e46-4daf-98e5-445ef265889a)

![after feaaa93 kanban phone](https://github.com/user-attachments/assets/25bb3c13-567c-4731-b47a-a82775948ca8)

**Kanban, phone, list scrolled to its end** (before `0e1b3d7`, after `feaaa93`)

![before 0e1b3d7 list end phone](https://github.com/user-attachments/assets/23849ebd-4340-471f-8d32-cf160c6637b4)

![after feaaa93 list end phone](https://github.com/user-attachments/assets/83125e98-10a4-4dcb-8e7e-9ac051341fb2)

**Graph, phone** (before `0e1b3d7`, after `feaaa93`)

![before 0e1b3d7 graph phone](https://github.com/user-attachments/assets/229e527c-ed31-43b4-b97e-37bc2e84b5ca)

![after feaaa93 graph phone](https://github.com/user-attachments/assets/9bbedca0-d664-4645-94fe-9ba65c7b1da8)

**Kanban zoomed out** (after `feaaa93`)

![after feaaa93 kanban zoomed out](https://github.com/user-attachments/assets/913a06aa-4c41-48dd-a438-4ad208332b37)

**Very small cards** (after `feaaa93`)

![after feaaa93 very small cards](https://github.com/user-attachments/assets/7eb5546e-f4c0-4b2a-bae0-578c7b8ea7ba)


## Blast radius

Grade: 1. Web client only (CSS, client modules, two words in two languages, docs); no server, record or CLI change. A `git revert` restores the previous layout.

## Autonomous decisions

- The cap uses `40dvh` (the client's sheets already use `dvh` for touch screens).
- The very-small-card variant is named `tiny`, because `compact` is already the Graph's card variant.
- The zoom scales through one custom property set from the client's data attributes, no `style` attribute.

## Known gaps

- With the panel open on a short desktop window the kanban board can shrink to about 168px, because the panel keeps its content height up to the cap; the page scrolls and the tab panel keeps its 200px floor.
- Zoomed out, the columns still fill the board's width (the cards get wider); only 150 % overflows sideways and pans.
- At 760px and under a button or arrow-key pan is kept by the sideways scroll snap at 100 % and 150 %; a background drag shorter than half a column returns to the column start, as before the change.
- **UNVERIFIED:** a real two-finger pinch on a phone and Safari's gesture events: only emulated touch events were run.

<details>
<summary>Details</summary>

## Changes

- `js/views/batch-prs.js`, `css/views/batch-prs.css`, `css/views/batch-prpanel.css`, `css/views/batch-views.css`: one framed item, the panel is the frame, the header stays while the list scrolls; the cap in every layout.
- `css/views/home.css`, `js/views/home-prs.js`, `js/views/overview.js`: the "Open PRs" list gets the cap.
- New `js/views/batch-kanban-zoom.js` (zoom model, 50 % to 150 %, preference), `js/ui/pan.js` and `js/views/batch-kanban.js` (the zoom through the existing pan controls), `css/components/column.css`.
- New `js/views/batch-kanban-compact.js`, `css/components/card-tiny.css`, `js/views/kanban-cards.js`, `js/ui/card.js`, `index.html`, `js/i18n/en-batch.js`, `js/i18n/fr-batch.js`: the toggle and the very small card.
- `DESIGN.md`, `docs/web-board.md` and its two pictures; `tests/test_board_pan_web.py` (three tests that stated "no zoom"), new `tests/test_board_prs_block_web.py`.

## Human decisions

- The cap applies always, at every width, with an inner scroll; 40 % of the window above or below a view, the view's height or the window's beside one.
- Zoom, pan and very small cards are for the Batch kanban only.
- Home and the overview get the cap; the PRs page is unchanged.
- The zoom scales the whole card, 50 % to 150 %; a pinch zooms the kanban as on the Timeline.
- A very small card adds only the state icon to the number and the title's first letters.
- Zoom and the toggle are remembered per browser.

## Impacts

Users see one framed PR block that never pushes the page, a zoomable kanban and a one-line card mode. The kanban's pinch is no longer left to the browser.

## Test plan

- [x] New or changed tests (they fail on the previous code, 17 of them): `test_board_prs_block_web.py`, `test_board_pan_web.py`
- [x] Local gates at `feaaa93`: `just check-changed` pass (375 tests), `web_narrow_audit.py` at 375, 600, 760, 900, 1100 pass (155 pairs, 0 defects), long gate pass
- [x] Evidence: before at `0e1b3d7`, after at `feaaa93`
- [x] Review: approved at `0e1b3d7`, committed as `feaaa93`
- [x] Verified at `feaaa93`
- [x] CI green at `feaaa93`

</details>

## Internal references

CR-641, batch-36.
