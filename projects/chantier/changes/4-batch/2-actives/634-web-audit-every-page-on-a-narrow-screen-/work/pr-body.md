## Summary

In a window about 830px wide, the Costs page came out badly: the 248px sidebar stays beside the page, the receipt keeps its fixed 420px, and the column next to it shrinks to a strip where "Recompute", "Copy as image" and the model/role switch are cut off. The cause is general: pages ask the window's width, not the room they really have, and `.main` hid what overflowed.

This change audits every page of the web board at 375, 600, 760, 830, 900 and 1100px (English and French), gives the pages one layout organisation that follows the width they really have, and fixes every defect the audit found.

## Deliverables

- **A page follows the room it has.** `#view` is a size container named `page`; the sheets ask `@container page (max-width: 760px)` (columns stack, Triage columns swipe, the Configuration Models table becomes blocks) and the pages with a side column use a second step at 960px (the Costs receipt goes above the data, the Batch PR column goes above the view). The scripts that pick a layout by width (`batch.js`, `batch-touch.js`, `store.js`, `cr-column.js`) read the same two steps from `js/core/page-width.js`.
- **Nothing is cut silently.** `.main` scrolls sideways if a box goes past it, so a defect shows; a measuring script fails on it.
- **Fixes, per page.** Costs (receipt stacks, figures wrap, the stamp sits below the receipt's head), Home and All projects, Triage (selection bar), History (filters), Configuration (legend, Models table, Limits, Timing), Batch (PR column, figures, Gantt), and the other pages' narrow rules; CR ids and figures in lists (Home's feed, Notifications, Dashboard, Costs) no longer break across lines.
- **The menu threshold: 1000px.** With the sidebar beside it, a window of 1001px leaves a page of about 689px, under the 760px step. `DESIGN.md` writes the value and its reason. This change does not move the menu: it still goes to the bottom at 760px, and between 761px and 1000px every page works with and without the sidebar.
- **`scripts/docs_screenshots.py`** takes `--widths`, `--height`, `--lang` and `--hide-sidebar`, and new views (PRs, History, Dashboard, Configuration's Limits and Timing, a not-finished Costs, a closed Batch) on request; its default run takes the same pictures as before.
- **`scripts/web_narrow_audit.py`** measures, in a browser, elements past the main area's right edge and sideways scroll of the page, for each page and width, with the sidebar shown or hidden, and a check that a CR id, a figure or a date is never broken over two lines.
- **Documents.** `DESIGN.md` has a "Layout organisation" section and its passages naming 760, 900 or 1100px are updated; `--phone-max` (used by no sheet) is replaced by `--kpi-min`; `docs/web-board.md` describes the narrow window.
- **Tests.** `test_board_layout_steps.py` reads the shipped sheets, scripts and `DESIGN.md` and checks the step widths and the menu threshold agree; two existing tests that pinned a changed width are updated.

Before and after pictures (base `4933875`, head `368b450`) follow the description.

## Blast radius

Grade: 2. The change touches the shared shell sheet and most page sheets, so any page could lay out differently. Rollback is a plain revert of the commits; no data, format or API is involved. A window of 1400px looks as before, but for a CR id that the board broke over two lines in Home's feed and Costs' tables and now keeps whole.

## Autonomous decisions

- The menu threshold is 1000px, chosen from the audit's measures (the reason written in `DESIGN.md`). The user sees the number at the merge ask.
- The Costs receipt, the stamp and "Copy as image" keep their look; the receipt's own narrow rules and the stamp's 760px rule stay on the window, because the copied image has no page container and its output must not change.
- The two page steps are 760px and 960px; the touch screen keeps `(max-width: 1100px) and (pointer: coarse)` for the Batch views.

## Known gaps

- In French at 375px the language button's label is cut ("Françai"); the button still shows once and works.
- The Dashboard's ranked table of a project with closed batches is not drawn by the demo, so its CR ids kept whole by a rule were checked on a made-up row only.
- The menu does not move at 1000px in this change; that belongs to the sidebar change that follows.

<details>
<summary>Details</summary>

## Changes

- `css/shell.css`, `css/tokens.css`: the `page` container, `.main` scrolls instead of hiding overflow, `--kpi-min`.
- Page sheets (`css/views/*.css`, `css/components.css`, `picker.css`, `sidebar.css`): narrow rules moved from `@media` on the window to `@container page` where they lay out a page.
- `js/core/page-width.js` (new) and four scripts that follow its steps.
- `scripts/docs_screenshots.py`, `scripts/web_narrow_audit.py`: the audit means.

## Human decisions

- One change delivers the audit, the organisation and the fixes (2026-12-15).
- Widths 375, 600, 760, 830, 900 and 1100px (the audit also measured 1000px, the menu threshold).
- The menu threshold is set from the audit; the merge ask states it and shows a page just above and below.
- The screenshot script keeps the audit widths and views as an option, its default run unchanged.

## Impacts

Users with a window between 761px and about 1100px see pages that fit instead of being cut; the board has no dark theme, so light only.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `368b450`: long gate scenario pass (Windows)
- [x] Evidence: before at `4933875`, after at `368b450`
- [x] Review: approved at `47e88bb`, committed as `368b450`
- [x] Verified at `368b450`
- [x] CI green at `368b450`

</details>

## Internal references

CR-634, batch-36, `web-audit`.
