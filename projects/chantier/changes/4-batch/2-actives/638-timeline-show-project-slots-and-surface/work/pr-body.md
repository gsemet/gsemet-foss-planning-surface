## Summary

The batch Timeline shows which agents ran and when, but not how full the batch was. It now draws, above the lead's life line and on the same time scale, a **Project slots** line: one box per stretch of time during which the slots used over the batch's total do not change. The page also draws a **Surface slots** line (the workers of the whole planning surface over its limit, orange when the surface holds the project back) when `surface.slots` is set.

## Deliverables

- **Project slots line**: a box per stretch with `used/total` in the middle, in four looks: idle (`0/4`), some free (`3/4`), full (`4/4`, also `3/2`) and, on the Surface line only, surface limit reached. A null total reads `2/?`.
- **Surface slots line**: drawn when the server gives `timeline.slots.surface` (the surface-limit setting does, in the PR below). Orange box with "full: N in other projects"; the project's box of the same moment adds "held back".
- A legend under the view (three entries, four with the Surface line), a tooltip on each box and the same words on the read-out line.
- A box's text is the longest that fits (figures and words, figures, nothing) and stays in view while the view scrolls.
- The lead's line, curves and lanes move down by the height of the lines drawn (none, one or two).
- English and French words; `DESIGN.md` and the Timeline paragraph of `docs/chantier-web.md` updated.

Screenshots of the Timeline on the demo folder, before (c1e22ae) and after (77d2172), laptop and phone, then both lines (temporary data copy, `surface.slots: 3`):

![Before, laptop](https://github.com/user-attachments/assets/9bb4b8bb-9719-4952-8fa1-21e6a1010d49) ![After, laptop](https://github.com/user-attachments/assets/a729d140-a3cd-435c-b889-4386b0d18bd9)
![Before, phone](https://github.com/user-attachments/assets/ae302c72-fac0-489b-8104-ab11bf214d92) ![After, phone](https://github.com/user-attachments/assets/253f9be9-5897-4c97-ab74-3b6d317aa7f3)
![Both lines, laptop](https://github.com/user-attachments/assets/63175edb-3249-44ea-9028-d89a4b5f5c52) ![Both lines, phone](https://github.com/user-attachments/assets/a99e2889-7326-4f8c-a6c2-a6b2f17e1e36)

## Blast radius

Grade: **1**. Web client only (one new view module and sheet, small offsets in the Timeline views); a plain `git revert` restores the previous page. A server that gives no `slots` draws no line.

## Autonomous decisions

- The orange tint uses the existing `--state-waits-tint` token rather than a new one.
- The idle text uses `--ink2`, which reads at 4.5:1 on its fill.

## Known gaps

- The server's slot series and the Surface data come from the PR below this one; the Surface line was seen on that server's data.

<details>
<summary>Details</summary>

## Changes

- `js/views/batch-timeline-slots.js`, `css/views/batch-timeline-slots.css`: the lines and the legend, positions through `data-vars`.
- `js/views/batch-timeline.js`, `batch-timeline-lanes.js`: `RAIL_Y` becomes an offset shared by the lead's line, curves, lanes and canvas height.
- `js/i18n/en-batch.js`, `fr-batch.js`, `index.html`, `DESIGN.md`, `docs/chantier-web.md`.
- Tests: `web_timeline_slots_render.mjs` (Node), `test_board_timeline_slots_web.py`, `test_board_timeline_web.py`.

## Impacts

Users of the web board see the Project line once their server sends `slots`; nothing else changes.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at 77d2172: long gate `scenario` pass (a first run failed one timing check of the parallel unit, "a live lease is never named", and passed on the second run at the same head)
- [x] Evidence: before at c1e22ae, after at 77d2172
- [x] Review: approved at 77d2172 (round 2 diff approved before it was committed)
- [x] Verified at 77d2172
- [x] CI green at 77d2172

</details>
