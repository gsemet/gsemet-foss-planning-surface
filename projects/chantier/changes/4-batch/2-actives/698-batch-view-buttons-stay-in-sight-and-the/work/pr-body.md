## Summary

On a phone or a narrow window, scrolling down a batch's Graph or DAG on the Batch page lost the line of buttons that act on it. On the multi-project Batches page the line stayed, but the zoom buttons − and + were hidden on a narrow page.

## Deliverables

- In a batch's paged Graph and DAG, the whole button line stays stuck under the page's bar while the page scrolls, and centring counts the space it covers.
- On the Batches page at 760px of page or less, − and + show and zoom the columns. With no chosen width, one column still fills the box. A width already chosen in that browser now applies there too.

## Blast radius

The web client only: stylesheet, graph scripts, design and user docs, tests. A plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- On a box wider than 540px, the filling step of a narrow Batches page is kept as "no chosen width", so the same browser still opens a wider page at its usual first width. On a box of 540px or less it is kept under that step's own name, as on a project's page.
- The page bar's real height is measured in script and given to the stylesheet, because it is not one constant.

## Known gaps

- No automated test reads the stylesheet's `--gfill: 1`, which gives the narrow Batches page its filling default: the width test sets it itself.

<details>
<summary>Details</summary>

## Changes

- `css/views/batch-graph.css`: the paged `.vbar` is sticky under the page's bar, on an opaque ground, outside full page mode; the narrow-page block no longer hides the zoom buttons or forces the column width.
- `js/ui/header.js`, `js/main.js`: the page bar's height is written as `--head-height`.
- `js/views/batch-graph-layout.js`: the readable region of a paged view starts under the stuck line.
- `js/model/graph-widths.js`, `js/views/batch-graph-state.js`, `-layout.js`, `-view.js`: the narrow Batches page's zoom steps are capped at the box and end on a filling step.
- `DESIGN.md`, `docs/chantier-web.md` and its phone picture of the Batches page.

## Human decisions

- −, + and full page stay stuck at the top of a project's Batch view while the page scrolls, on a phone and on a computer.
- The multi-project view shows − and + too, zooming as the project view does.
- It holds for every tab that has these buttons: Kanban, Graph, DAG, Timeline, Gantt.
- The change ships in v0.20.0.

## Impacts

The users of the web client see the buttons at all times in the paged Graph and DAG, and get zoom on the Batches page on a phone. No new word in the interface.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [x] Local gates at `484a54b`: `just scenario` on Windows, pass; the PR's CI is the pre-push gate
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [x] Review: approved at `484a54b` (carried from `0d890b2`)
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-698.
