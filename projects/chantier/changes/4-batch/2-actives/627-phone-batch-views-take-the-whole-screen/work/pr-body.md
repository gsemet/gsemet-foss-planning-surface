## Summary

On a phone or a touch tablet, a live batch's Timeline, Gantt and Kanban were pinned under the title, figures and tabs and left the view little room. On a narrow touch screen the page now scrolls, and each view takes the whole screen, with a thin bar at its top as the one way out, and one-finger pan and two-finger pinch inside it.

## Deliverables

- On `(max-width: 1100px) and (pointer: coarse)`, the page scrolls on the three tabs. The view's frame is as tall as the scroller's visible height (phone: `100dvh` less the bottom bar; touch tablet: the main area beside the sidebar). The page settles with the view at the top (proximity scroll snap, no smooth scroll under reduced motion) and the breadcrumb bar scrolls away.
- A thin bar (at least 32px, a `button` with an English and French `aria-label`) tops each view's frame: a drag on it scrolls the page, a tap returns the page to its top.
- Inside the view: one finger pans the box both ways without chaining to the page; two fingers zoom the Timeline and the Gantt (the zoom buttons stay); the Kanban has no zoom.
- A move to another view or project resets the phone's scroller as well as the main area.
- `DESIGN.md`, the screenshot script (phone variants, a Kanban step) and shipped-file tests are updated.
- The desktop, and a narrow desktop window with a mouse, are unchanged.

## Blast radius

Grade: 1. Web client only (CSS, JS, words, docs), gated by one media query; a `git revert` restores the previous behaviour.

## Autonomous decisions

- The pinch uses touch events, not pointer events: Chromium cancels the first pointer under `touch-action: pan-x pan-y`.
- The PR panel rules moved unchanged into `css/views/batch-prpanel.css` because `batch-views.css` went over the 300-line limit of the linter.

## Known gaps

- **UNVERIFIED:** not tried on a real phone; the behaviour is proved on a touch emulation only.

<details>
<summary>Details</summary>

## Changes

- `js/views/batch-touch.js`: the media query constant; same text in `css/views/batch-views.css` (a test proves them equal).
- `js/ui/pan-pinch.js`, `js/ui/pan.js`: two-finger pinch into each view's `zoom.by`.
- The three views draw the leave bar; `js/main.js` resets `.app` too.

## Human decisions

- The page scrolls and the view catches the top; a thin bar is the way out; whole-screen behaviour is for a narrow touch screen only; no Kanban zoom.

## Impacts

Phone and touch-tablet users of a live batch.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates at `<sha7>`: None: the PR's CI is the pre-push gate
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-627 `phone-views`, batch-35, stacked on CR-626 `column-collapse`.
