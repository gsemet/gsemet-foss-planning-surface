## Summary

The batch Timeline shows which agents ran and when, but not how full the batch was. It now draws, above the lead's life line and on the same time scale, a **Project slots** line: one box per stretch of time during which the slots used over the batch's total do not change. The page is also ready to draw a **Surface slots** line (the workers of the whole planning surface over its limit, orange when the surface holds the project back) as soon as the server gives it data.

## Deliverables

- **Project slots line**: a box per stretch with `used/total` in the middle, in four looks: idle (`0/4`), some free (`3/4`), full (`4/4`, also `3/2`) and, on the Surface line only, surface limit reached. A null total reads `2/?`.
- **Surface slots line**: drawn only when `timeline.slots.surface` is a non-empty list. Orange box with "full: N in other projects"; the project's box of the same moment adds "held back". Not drawn today: no server gives this data yet.
- A legend under the view (three entries, four with the Surface line), a tooltip on each box and the same words on the read-out line.
- A box's text is the longest that fits (figures and words, figures, nothing) and stays in view while the view scrolls.
- The lead's line, curves and lanes move down by the height of the lines drawn (none, one or two).
- English and French words; `DESIGN.md` and the Timeline paragraph of `docs/web-board.md` updated.

No screenshot yet: **UNVERIFIED** until the server's slot series is under this branch.

## Blast radius

Grade: **1**. Web client only (one new view module and sheet, small offsets in the Timeline views); a plain `git revert` restores the previous page. A server that gives no `slots` draws no line.

## Autonomous decisions

- The orange tint uses the existing `--state-waits-tint` token rather than a new one.
- The idle text uses `--ink2`, which reads at 4.5:1 on its fill.

## Known gaps

- The page draws nothing from a real server until the server computes `timeline.slots`; that part is not in this PR.
- The Surface line is exercised on prepared data only.
- **UNVERIFIED:** geometry in a browser (lead's line and curves with none, one and two lines, zoom, folded pause) and `web_narrow_audit.py`.

<details>
<summary>Details</summary>

## Changes

- `js/views/batch-timeline-slots.js`, `css/views/batch-timeline-slots.css`: the lines and the legend, positions through `data-vars`.
- `js/views/batch-timeline.js`, `batch-timeline-lanes.js`: `RAIL_Y` becomes an offset shared by the lead's line, curves, lanes and canvas height.
- `js/i18n/en-batch.js`, `fr-batch.js`, `index.html`, `DESIGN.md`, `docs/web-board.md`.
- Tests: `web_timeline_slots_render.mjs` (Node), `test_board_timeline_slots_web.py`, `test_board_timeline_web.py`.

## Impacts

Users of the web board see the Project line once their server sends `slots`; nothing else changes.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates at `<sha7>`: 
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>
