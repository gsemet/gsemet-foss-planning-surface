## Summary

A batch's page gets one more view, a **DAG** tab: a real dependency graph drawn top to bottom, with small cards, where finished work sits at the top and in-progress and coming work below it. Every declared wait is drawn, so the order of a batch can be read at a glance. The existing Graph tab is unchanged.

## Deliverables

- A `DAG` tab right after `Graph` on a batch's page (`t=dag`), on a live batch and on a closed batch's record, in English and in French.
- A pure layout module: layers, an order that cuts crossings, cards centred on their neighbours, long edges routed around cards, ports spread along a card's edges, and a wrapped strip at the top for work with no wait at all (finished first, then in progress, then coming).
- Small cards (144 px wide): number, state badge, slug, two-line title. A click or Enter opens the CR's folder, as on the Graph.
- Arrows in the Graph's look: ring at the origin, head at the end, dashed when the wait is met. Hovering or focusing a card lights the card, what it waits for and what waits for it.
- The DAG zooms (buttons, Ctrl and wheel, pinch), keeps its zoom in the address as `z=`, and has the full-page button.
- `DESIGN.md` ("The Batch DAG" and a component row) and `docs/chantier-web.md` describe the view.

No screenshot: the docs image is not captured yet; `scripts/docs_screenshots.py` gains the `batch-dag` step for it.

## Blast radius

Grade: **1**. A new tab and new files; shared code touched is a card variant, a one-line head-lighting rule and the tab and zoom lists. A plain `git revert` restores the previous behaviour.

## Autonomous decisions

- `z=` is a percentage from 50 to 150, as the Kanban's.
- A working card keeps the plain border: no token exists for the mock's tinted one.
- A card's ports are ordered by the next stop of each route, so sibling routes never cross at their start.

## Known gaps

- The docs image of the DAG tab is not taken yet.

<details>
<summary>Details</summary>

## Changes

- `js/model/dag-layout.js`, `dag-order.js`, `dag-route.js`: the pure layout.
- `js/views/batch-dag.js`, `batch-dag-zoom.js`: the view and its zoom; `batch.js`, `router.js`, `router-keys.js`: the tab, fill rule and `z=`.
- `css/components/card-dag.css`, `css/views/batch-dag.css`, a `card-lines` variant in `card.css`.
- `tests/web_dag_probe.mjs` and `test_board_dag_web.py`.

## Impacts

Users see a sixth tab on a batch's page. The Batches page is unchanged.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [x] Local gates at `72f1ff6`: `just scenario` pass (Windows); the PR's CI is the pre-push gate
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-656, batch-36, after CR-655.
