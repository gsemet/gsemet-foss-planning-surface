## Summary

On the web board's Batch page, the Timeline, Gantt and Kanban views could only be moved sideways comfortably with a horizontal wheel, and their scroll bar could sit far below the window. The three views now fill the window and scroll inside, can be panned with a mouse, keyboard, buttons or finger, and the two time views can be zoomed.

## Deliverables

- **Fill the window.** On a running batch, the Timeline, Gantt and Kanban tabs take the height left under the figures and tabs (down to the bottom bar on a phone). The page does not scroll there, except on a very low window (see Autonomous decisions).
- **Pan sideways.** Drag the background (mouse or pen), left and right buttons (shown only when there is something to scroll), Left and Right keys on the focused view, Shift + wheel, and the finger on a phone. A bare vertical wheel is never turned sideways.
- **Zoom** on the Timeline and Gantt: buttons, Ctrl + wheel, trackpad pinch. From "the whole batch fits" to four times today's scale.
- **PR column** at 1100px and below on these three tabs: a collapsible panel above the view, closed by default.
- The hint lines, which now say how to pan and zoom, and the Timeline's read-out are one line above the view.

Before at `cc93c3f`, after at `dc60d68`, on made-up demo data.

| View | Before `cc93c3f` | After `dc60d68` |
| --- | --- | --- |
| Timeline, 1400x860 | ![before-batch-timeline-pc](https://github.com/user-attachments/assets/0035ea91-b930-41af-91da-3a37d5f2b59e) | ![after-batch-timeline-pc](https://github.com/user-attachments/assets/c1f9d9a3-6d94-4169-95e9-5fc0d5040035) |
| Gantt, 1400x860 | ![before-batch-gantt-pc](https://github.com/user-attachments/assets/8d7b9f37-32a0-4a5c-8894-d1bc108cc935) | ![after-batch-gantt-pc](https://github.com/user-attachments/assets/a4adc39e-39c2-4151-b303-d451c82019eb) |
| Kanban, 1400x860 | ![before-batch-pc](https://github.com/user-attachments/assets/9912594d-5c76-4dba-b74d-fb4756c8da36) | ![after-batch-pc](https://github.com/user-attachments/assets/91f0f06c-c6ae-403d-9f6b-44fd053fae5c) |
| Timeline, phone 375x812 | ![before-batch-timeline-phone](https://github.com/user-attachments/assets/610ff0b2-9c18-4a09-b48c-25daa1efb4ce) | ![after-batch-timeline-phone](https://github.com/user-attachments/assets/f81fee03-1779-4275-9ec3-be9177b159ac) |
| Gantt, phone | ![before-batch-gantt-phone](https://github.com/user-attachments/assets/8ffa3574-d5b8-4d4e-8233-defc1ddc629f) | ![after-batch-gantt-phone](https://github.com/user-attachments/assets/8857e98c-cf75-4ed2-9423-d9a4a2d17526) |
| Kanban, phone | ![before-batch-kanban-phone](https://github.com/user-attachments/assets/3f5a9442-1d7e-4171-bad7-465ab9aa7628) | ![after-batch-kanban-phone](https://github.com/user-attachments/assets/9244a422-ce94-4c5c-b434-1ba68e6feecb) |
| 1000x800, PR column | ![before-batch-timeline-1000](https://github.com/user-attachments/assets/25ecd44f-7df2-4d8c-a1dc-751b087f2805) | ![after-batch-timeline-1000](https://github.com/user-attachments/assets/d370fbcc-b726-4240-995c-349221aba725) |
| Low window, 1280x560 | ![before-low-window-1280x560](https://github.com/user-attachments/assets/0c65723c-1ffa-4847-b48b-cb637eb11379) | ![after-low-window-1280x560](https://github.com/user-attachments/assets/185b0d74-1186-40ad-b364-5c1bcd3cdc64) |
| PR panel open, 1000x800 (new) | | ![after-batch-timeline-1000-panel-open](https://github.com/user-attachments/assets/48aa52d1-3dee-4bd2-aa38-3ff00e8ae699) |

## Blast radius

The change is in the web client only; no server, protocol, record or command changes. The shell's height rule is shared by every page of the board. A plain `git revert` restores the previous behaviour.

Grade: 2

## Autonomous decisions

- The new behaviour lives in `js/ui/pan.js` (with the drag in `pan-drag.js` and the Timeline's zoom in `batch-timeline-zoom.js`) and one new sheet, `css/views/batch-views.css`.
- The Gantt's buttons are shown whenever its box overflows, which includes a phone and widths near 761px at zoom 1.
- The main area is now as tall as the window, never as the sidebar. On a window lower than the sidebar, the whole shell scrolls to the sidebar's end while the main area stays at the top.
- On a very low window a view, the PR column and Triage's columns keep a minimum height of 200px and an open PR panel 160px (a shorter one keeps its content's height); the main area then scrolls to them.
- The PR panel's header counts the PRs to review, not the drafts.
- A phone's two-finger pinch stays the browser's own; the buttons zoom there.

## Known gaps

- **UNVERIFIED:** the trackpad pinch, Safari's `gesture*` path, a real finger on a phone, Shift + wheel on macOS, a real two-finger pinch on a phone, and Firefox. Checks ran in headless Chromium only.
- The zoomed Gantt keeps hourly ticks, so at high zoom the visible part can show no axis label.
- A view that overflows only vertically can be dragged, with no grab cursor.
- On a phone the hint is mostly cut by its ellipsis, and a touch screen does not show the full tip.

<details>
<summary>Details</summary>

## Changes

- `js/ui/pan.js`, `js/ui/pan-drag.js`: drag, buttons, arrows, wheel, gestures.
- `js/model/timeline.js`: the scale takes a zoom; ticks are thinned at low zoom.
- `js/views/batch*.js`: bindings for the three views (the Kanban gains one), zoom, one-line hints, PR panel.
- `css/shell.css`, `css/views/triage.css`: the main area takes the window's height; floors for low windows.
- Sheets, English and French strings, `DESIGN.md`, `docs/web-board.md`, and a new test of the shipped files.

## Human decisions

- Shift + wheel scrolls sideways; Ctrl + wheel and the trackpad pinch zoom.
- The three views fill the window height, on a computer and a phone, with nothing under them; the page does not scroll on these tabs.
- At 1100px and below the PR column is a collapsible panel above the view, closed by default.
- The work is split in two changes: navigation first (this one), the Gantt's rows, colours and tooltip stacked on it.

## Impacts

On the three tabs the page no longer scrolls: the view does. Zoom is kept until the page is reloaded. On every page, a window lower than the sidebar now scrolls the whole shell to the sidebar's end.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_board_pan_web.py`
- [x] Local gates at `dc60d68`: `just scenario` passed on Windows; `just check-changed` passed on the same tree before the commit
- [x] Evidence: before at `cc93c3f`, after at `dc60d68`
- [x] Review: approved at `dc60d68`
- [x] Verified at `dc60d68`
- [x] CI green: the 8 checks pass at `dc60d68`

</details>

## Internal references

CR-621 (batch-35), the navigation half of the Batch views request; the Gantt half is `batch-gantt-rows-colours-tooltip`.
