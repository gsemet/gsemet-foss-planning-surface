## Summary

With several projects running batches on one planning surface, the board had no single place to see them all: the Batch page shows one project's batch. This adds a "Batches" page under "All projects", right below Notifications. Each running or paused batch is a column holding its graph, the columns side by side. Each column stays on its CRs in progress by itself and can be moved with the mouse.

## Deliverables

- A "Batches" entry (French "Batchs") in the menu of "All projects" only, between Notifications and History. It is not in a single project's sidebar or phone bar, and not a tab of the Batch page. An address that puts it on one project lands on that project's Home.
- One column per running or paused batch, in the project picker's order then the batch number. With no open batch, one sentence and no row. Columns appear and go as batches open and close, with no reload.
- A column's head: `project · batch`, a link to that project's Batch page; the state with its icon; CRs merged of the total; spend; a "Recentre" button. The head stays in view while the graph scrolls.
- The column body is the Batch page's graph (bands, arrows, hover light, a click on a card opens that CR's panel, which is the column's project's CR).
- Centring: a column follows the middle of its "In progress" band; with none, the Finished/Coming boundary, else the last finished CR's bottom, else the first queued CR's top. It centres again when the tasks in progress change, not on a cost or an age. A drag, the wheel, the keyboard or a finger suspends that column only; "Recentre" brings it back.
- A mouse or pen drag on a column's background moves the column vertically and the row horizontally in one gesture. Fixed reading width per column; on a phone one column fills the screen and the row snaps; the page itself never scrolls sideways.
- `DESIGN.md` and `docs/web-board.md` updated; `scripts/docs_screenshots.py` has a step for the page, with a second open batch added in its own copy of the demo (the published demo is unchanged).

Pictures of the page, wide and at a phone's width, are added to `docs/web-board/` (`batches-pc.png`, `batches-phone.png`), after at `f4205e8`, made from the capture script's own copy of the demo with a second open batch. Before, at `4b4ddd2`, the menu of "All projects" has no such entry.

## Blast radius

Grade: 2. The graph module, the drag helper, the panel and the menu rules are shared with the Batch page and other views; their behaviour is kept, and a revert restores the previous board.

## Autonomous decisions

- The "Recentre" button is per column, in the column's head, hidden but with its place kept while the column follows.
- Wheel, keyboard and finger scrolls suspend a column's centring as a drag does, so a column does not jump back under the reader.
- Light screenshots only, as the board has no dark theme.

## Known gaps

- Drag, centring on a live update, suspension and the phone snap are proved in a real browser run, not by a still.

<details>
<summary>Details</summary>

## Changes

- `js/views/batches.js`, `css/views/batches.css`, `js/model/centring.js` (the pure centring target table), `js/model/batch-records.js` (per-project records kept live for the page and the panel).
- `js/views/batch-graph.js`: the hover light and the keys are per column.
- `js/ui/pan-drag.js`, `js/ui/pan.js`: one drag can move two boxes and reports that it moved.
- `js/views/registry.js`, `js/ui/sidebar.js`, `js/core/router.js`, `js/main.js`: an entry with no project module, on "All projects" only, and the title link.
- `js/panel/panel.js`: the panel of a column's project stays open on this page.
- English and French words, one token (`css/tokens.css`), the page's stylesheet link (`index.html`) and the full-height rule (`css/shell.css`), `DESIGN.md`, `docs/web-board.md`, the capture script, and tests (a Node probe of the pure modules and checks in the existing `test_board_*` files).

## Human decisions

- The page sits right below Notifications on "All projects" only; one column per running or paused batch; the title opens that project's Batch page; fixed order, no reorder or hide.
- Graph only in a column, centred on the tasks in progress, with a per-column Recentre after a drag.

## Impacts

Users with several projects get one page for all open batches. The Batch page's own behaviour is the same.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `f4205e8`: `just check-changed origin/main` pass; long gate `scenario` pass
- [x] Evidence: before at `4b4ddd2`, after at `f4205e8`
- [x] Review: approved at `4b4ddd2`, committed as `f4205e8`
- [x] Verified at `f4205e8`
- [x] CI green at `f4205e8`

</details>

## Internal references

CR-644, batch-36.
