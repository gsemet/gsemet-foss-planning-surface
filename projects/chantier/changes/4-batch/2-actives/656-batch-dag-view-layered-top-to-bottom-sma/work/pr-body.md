## Summary

A batch's page gets one more view, a **DAG** tab: a real dependency graph drawn top to bottom, with small cards, where finished work sits at the top and in-progress and coming work below it. Every declared wait is drawn, so the order of a batch can be read at a glance. The existing Graph tab is unchanged.

## Deliverables

- A `DAG` tab right after `Graph` on a batch's page (`t=dag`), on a live batch and on a closed batch's record, in English and in French.
- A pure layout module: layers, an order that cuts crossings, cards centred on their neighbours, long edges routed around cards, ports spread along a card's edges, and a wrapped strip at the top for work with no wait at all (finished first, then in progress, then coming).
- Small cards (144 px wide): number, state badge, slug, two-line title. A click or Enter opens the CR's folder, as on the Graph.
- Arrows in the Graph's look: ring at the origin, head at the end, dashed when the wait is met. Hovering or focusing a card lights the card, what it waits for and what waits for it.
- The DAG zooms (buttons, Ctrl and wheel, pinch), keeps its zoom in the address as `z=`, and has the full-page button.
- `DESIGN.md` ("The Batch DAG" and a component row) and `docs/chantier-web.md` describe the view.

No screenshot: the forge's command line cannot attach an image, and the docs image is not committed (see Known gaps).

## Blast radius

Grade: **1**. A new tab and new files; shared code touched is a card variant, the Graph's hover-lighting code (refactored so the DAG's heads share it), the Graph legend's export and the tab and zoom lists. A plain `git revert` restores the previous behaviour.

## Autonomous decisions

- `z=` is a percentage from 50 to 150, as the Kanban's.
- A working card keeps the plain border: no token exists for the mock's tinted one.
- A card's ports are ordered by the next stop of each route, so sibling routes never cross at their start.

## Known gaps

- The docs image `docs/chantier-web/batch-dag-pc.png` is not committed, so `docs/chantier-web.md` shows no DAG image. `scripts/docs_screenshots.py` has the `batch-dag` step and `just docs-screenshots` produces the image.

<details>
<summary>Details</summary>

## Changes

- `js/model/dag-layout.js`, `dag-order.js`, `dag-route.js`: the pure layout.
- `js/views/batch-dag.js`, `batch-dag-zoom.js`: the view and its zoom; `batch.js`, `router.js`, `router-keys.js`: the tab, fill rule and `z=`.
- `css/components/card-dag.css`, `css/views/batch-dag.css`, a `card-lines` variant in `card.css`.
- `js/views/batch-graph.js`: the hover-lighting helpers also light a head that names both its ends; `batch-graph-view.js` exports `legend()`.
- `tests/web_dag_probe.mjs` and `test_board_dag_web.py`.

## Impacts

Users see a sixth tab on a batch's page. The Batches page is unchanged.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_board_dag_web.py` and `web_dag_probe.mjs`
- [x] Local gates at `6335606`: `just scenario` pass (Windows); the PR's CI is the pre-push gate
- [x] Evidence: after at `6335606`: 17 cards of 144x78 with number and badge on one row, layers and strip as the design, hover, click, zoom with `z=`, full page, closed batch
- [x] Review: approved at `72f1ff6` (round 2 diff, committed as `6335606`)
- [x] Verified at `6335606`
- [x] CI green at `6335606`: `check` on all three systems, `scenario`, `eval-dry-run`

</details>

## Internal references

CR-656, batch-36, after CR-655.
