# Investigation CR-656 (DAG tab)

- Smallest change: a `dag` tab (`TABS` after `graph`, `ZOOM_TABS` +`dag`), a pure `js/model/dag-layout.js`, a view `js/views/batch-dag.js` (lazy `LOADERS.dag`), a card variant sheet, i18n, DESIGN.md, docs, screenshot step, a node probe plus tests.
- Reuse `.gview.one`/`.gframe`/`.gbox` markup and `panControls({zoom:true})`, so fill, full page (`batch-fullpage.css` keys on `.batch .gview`), pan, shade come free.
- Risk 1: tests that pin the tab list or its fill rule must change (see Risks).
- Risk 2: `.card-dag` tint of a working card: no token confirmed (`--state-working-tint` exists, border tint maybe not); fall back to the plain border (spec allows).
- Risk 3: zoom unit for `z=` is not specified; I propose a factor 0.5 to 1.5 as the Kanban's (percentage in the address). Coder picks, documents in DESIGN.md.
- open: none (Q8, the click opening the folder, stays the Chief of Staff's default).

## Files and entry points (under `skills/chantier/scripts/cli/src/chantier/clients/web/`)
- `js/core/router.js` line 36 `TABS`; `js/core/router-keys.js` line 8 `ZOOM_TABS` (this is where `z=` is allowed for a tab: `zoomPage`, `zoomKeys`, `resolve`, `setZoom`). Without `dag` there, `z=` is dropped. Header comments of both name the zoom tabs: update.
- `js/views/batch.js`: `LOADERS` (add `dag`), `FILL_TABS` / `wideGraph()` (add dag to the fill rule: wide and not narrow touch, like the Graph, so a `wideGraph`-like `wideTab`), `recorded()` (its `panel` map and `fill`, closed record via `recordRows(rec)`), `tabModule()` (graph and kanban are special-cased; the lazy tabs read `entries`; `lazyTab()` also waits for `timesState(state)`, which a closed DAG must NOT wait for: add dag to the early-render branch as graph is). The lazy loader means `render` for dag is available only after the import; or import it statically like `batch-graph-view.js` (simpler, avoids a loading flash; the layout is small).
- Model to reuse from `js/model/semantics.js`: `edges(rows)`, `levels(rows)` (levels returns columns of rows, cycle = 0), `related`, `isMet`, `isOpen`, `vstate`. Edges from `edges()` are `[from,to]` (from finishes first).
- Hover/light: `js/views/batch-graph.js` `light`, `bindLight`, `lightEdges` act on `svg.edges` paths with `data-from`/`data-to`, `circle`, `path.head[data-to]` and `svg.edges.top`; `light(root, rows, id)` can be reused if the DAG's SVG uses the same markup (two `svg.edges`, `path[data-from][data-to]`, `circle.ring`, `path.head[data-to]`) and its cards carry `data-id`. `badge(c)` is exported from there. Note one head per waiting CR in the Graph; the mock draws one head per edge: with several incoming edges, heads at distinct ports are right, so give each head `data-to` and `data-from` too, or lighting by `data-to` will light all heads of a lit target (check: `lightEdges` marks a head lit when any lit arrow ends there; fine for hover, adjust if per-edge heads).
- Zoom: three models to copy: `js/views/batch-kanban-zoom.js` (`adoptZoom` taking `askedZoom()` once, `setZoom`, pref key, `within`, `zoomText` in `js/model/zoom-address.js`) is the closest (CSS scale of the whole drawing, offset kept). Write `batch-dag-zoom.js` with a `dagZoom` pref and `zooming(root)`. Scale by a CSS variable or `transform` on the stage; the layout is not recomputed (spec). If a transform is used, set the stage wrapper's size to the scaled size so the box scrolls correctly.
- Pan: `bindPan(root, zooming(root))` in `mount`; box needs `data-pan-box`, `data-scroll="dag-box"`, `tabindex=0`.
- Legend: `legend()` in `batch-graph-view.js` is not exported; export it (or a shared `legendMarkup`) rather than copy; `legendStates` is exported.
- Edges CSS: `css/views/batch-graph-edges.css` selectors are `.batch svg.edges ...`: reuse the `svg.edges` class and the DAG's arrows get the styles (met dash, hl, dim, ring, head), no new colour.
- Index: new sheets must be linked in `index.html` (near line 19 `card-dag.css`, near line 35 a `batch-dag.css`).
- i18n: `js/i18n/en-batch.js` / `fr-batch.js` add `batch.tab_dag` ('DAG', 'DAG'), plus an aria label for the box (`batch.dag_box`) and the zoom buttons' labels if different (default `batch.zoom_in/out` suffice).
- Docs: `DESIGN.md` (Components table line ~441; new section "The Batch DAG"; the "Batch views: height, navigation and zoom" section line 737 and CR-655's list of full-page views), `docs/chantier-web.md` line 50 ("five tabs ... five ways", the address list with `&t=dag`), plus a paragraph and the image `docs/chantier-web/batch-dag-pc.png`.
- `scripts/docs_screenshots.py` line ~582: add `"batch-dag": tab("dag")` (the `tab()` helper at line 432). The demo fixture must have dependencies to look like something: check the demo batch's `after` values.
- New: `js/model/dag-layout.js` (pure; port the mock's algorithm: levels -> dummies per crossed layer -> barycentre sweeps -> pack/relaxation of x -> ports -> curve points), `js/views/batch-dag.js`, `css/components/card-dag.css`, `css/views/batch-dag.css`, `tests/web_dag_probe.mjs` + a Python test (pattern: `tests/test_board_prs_batches.py` / `tests/web_batches_probe.mjs`).

## Risks (values other code measures from; found by searching)
- `TABS = ['kanban', 'graph', 'timeline', 'gantt', 'cards']` is pinned by `tests/test_board_timeline_web.py:21` (exact string: update to include `'dag'`); `tests/test_board_design.py:306` `_check_tabs` only matches the start `TABS = [ 'kanban'` (survives).
- `tests/test_board_pan_web.py:242-243` pins `wideGraph` exactly and `FILL_TABS.includes(state.batchTab) || wideGraph(state.batchTab)`: changing the fill rule for dag breaks them; either add dag through a separate expression and update the assertions, or generalise `wideGraph` to a list `WIDE_TABS`. Update the tests with the code.
- `ZOOM_TABS` in `router-keys.js` and any test of "which tabs zoom" (grep `zoomPage`: tests for `z=` in `test_board_*zoom*` / `web_batches_probe.mjs`: run `just test` to find them).
- Tab arrows (`arrows()` in `batch.js`) cycle over `TABS`: fine. The tab bar scrolls sideways on a phone (`batch.css:59` comment "five tabs": update to six).
- `defaultTab()` unchanged; stored `batchTab` of a user is still valid.
- Search of old values: `five tabs`/`five ways` in `docs/chantier-web.md:50`, `batch.js:1-2` header, `batch-graph.js` header, `router.js` header; `NARROW_TOUCH` is untouched.
- Closed record rows (`recordRows`) carry `after` and `state`, not `stage`/`phase`: the layout must read only `cr`, `after`, `state`, `folder`, `title`.
- `lazyTab` waits for `batch.times` on a closed batch: the DAG needs none; do not route it through `lazyTab`.

## Questions only the user can answer
None. (Q8, a click opens the folder, is the Chief of Staff's default and unconfirmed.)

## Evidence plan
- Kind: web-client visual change plus a pure layout module.
- Layout: Node probe `tests/web_dag_probe.mjs` run by a Python test (skipped without node), fixtures per the spec's Evidence 1 and 3; it shows the strip order, layers, no crossings, no overlap, routes clear of cards, ports, cycle and outside-edge cases. No before: new module.
- Visual: follow `.agents/guidelines/screenshots.guidelines.md` (read it before capture; it sets the technique, the fixed clock and where the images go in the PR). Before: the Batch page's tab bar with five tabs; after: the DAG tab (`batch-dag`, desktop and phone) via `just docs-screenshots`, and the closed batch `batch&b=batch-01`. The Verifier compares with `work/prototypes/dag-mock.html` in the same browser.
- Not showable by a still: hover light, zoom, `z=` and full page behaviour (checked by the probe on `related()` and by an interactive pass; a test reads the shipped router for `z=`).
- Not covered by anything shown: the demo batch's dependencies may be too few to look like the mock; the mock fixture is only reproducible in a live batch.
