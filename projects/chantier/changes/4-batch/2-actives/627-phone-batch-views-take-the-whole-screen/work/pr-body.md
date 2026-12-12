## Summary

On a phone or a touch tablet, a live batch's Timeline, Gantt and Kanban were pinned under the title, figures and tabs and left the view little room. On a narrow touch screen the page now scrolls, and each view takes the whole screen, with a thin bar at its top as the one way out, and one-finger pan and two-finger pinch inside it.

## Deliverables

- On `(max-width: 1100px) and (pointer: coarse)`, the page scrolls on the three tabs. The view's frame is as tall as the scroller's visible height (phone: `100dvh` less the bottom bar; touch tablet: the main area beside the sidebar). The page settles with the view at the top (proximity scroll snap, no smooth scroll under reduced motion) and the breadcrumb bar scrolls away.
- A thin bar (at least 32px, a `button` with an English and French `aria-label`) tops each view's frame: a drag on it scrolls the page, a tap returns the page to its top.
- Inside the view: one finger pans the box both ways without chaining to the page; two fingers zoom the Timeline and the Gantt (the zoom buttons stay); the Kanban has no zoom.
- A move to another view or project resets the phone's scroller as well as the main area.
- `DESIGN.md`, the screenshot script (phone variants, a Kanban step) and shipped-file tests are updated.
- The desktop, and a narrow desktop window with a mouse, are unchanged (the laptop screenshots of the three views are byte-identical before and after).

Phone screenshots, before at `702554a` and after at `622ae60` (after: the page scrolled so the view takes the screen, the thin bar at its top):

![before timeline phone (702554a)](https://github.com/user-attachments/assets/ef1afc14-4c15-47c2-a95a-e1dc4292270e)
![after timeline phone (622ae60)](https://github.com/user-attachments/assets/cf416434-5d4b-4c12-a728-a6c515afc73e)

![before gantt phone (702554a)](https://github.com/user-attachments/assets/deb923a9-72d5-4806-88be-67f38d192b91)
![after gantt phone (622ae60)](https://github.com/user-attachments/assets/e645d683-84ea-4287-b56b-6219a71acb15)

![before kanban phone (702554a)](https://github.com/user-attachments/assets/5a972d7c-763f-4bac-9d45-66be1fd7a314)
![after kanban phone (622ae60)](https://github.com/user-attachments/assets/ef9e753c-c349-4ce0-97c4-ad9f68fa2db3)

## Blast radius

Grade: 1. Web client only (CSS, JS, words, docs), gated by one media query; a `git revert` restores the previous behaviour.

## Autonomous decisions

- The pinch uses touch events, not pointer events: Chromium cancels the first pointer under `touch-action: pan-x pan-y`.
- The PR panel rules moved unchanged into `css/views/batch-prpanel.css` because `batch-views.css` went over the 300-line limit of the linter.

## Known gaps

- **UNVERIFIED:** not tried on a real phone; the behaviour is proved on a touch emulation only, so the browser toolbar showing and hiding, nothing jumping while a finger is down, `prefers-reduced-motion` and a pinch's focal point staying in place are not proved.
- On the Kanban, the board takes no pinch, but the browser's own pinch still zooms the page there (`touch-action: auto` on the board).

<details>
<summary>Details</summary>

## Changes

- `js/views/batch-touch.js`: the media query constant; same text in `css/views/batch-views.css` (a test proves them equal).
- `js/ui/pan-pinch.js`, `js/ui/pan.js`: two-finger pinch into each view's `zoom.by`.
- The three views draw the leave bar; `js/main.js` resets the phone's scroller too.

## Human decisions

- The page scrolls and the view catches the top; a thin bar is the way out; whole-screen behaviour is for a narrow touch screen only; no Kanban zoom.

## Impacts

Phone and touch-tablet users of a live batch.

## Test plan

- [x] New or changed tests (they fail on the previous code): shipped-file tests in `test_board_pan_web.py` and `test_board_phone.py`
- [x] Local gates at 622ae60: `just check-changed` and the long gate `just scenario` pass; CI's results are in the box below
- [x] Evidence: before at `702554a`, after at `622ae60`
- [x] Review: approved at `702554a`, committed as `622ae60`
- [x] Verified at 622ae60
- [x] CI green at 622ae60

</details>

## Internal references

CR-627 `phone-views`, batch-35, stacked on CR-626 `column-collapse`.
