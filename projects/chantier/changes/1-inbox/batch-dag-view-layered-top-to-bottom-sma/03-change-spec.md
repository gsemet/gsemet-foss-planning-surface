# Batch DAG view: layered top to bottom, small cards, every wait

## Goal

The user wants one more view of a batch: a real DAG, drawn top to bottom. Finished CRs sit at the
top, the in-progress and coming ones below them. Cards are small (CR number, state badge, slug,
title). Every declared dependency is drawn. The placement must be "optimal for the DAG to be
beautiful", and the view keeps the look and feel of the current Batch graph.

The user approved the mock `work/prototypes/dag-mock.html` (v3, a batch-36 snapshot of the evening
of 2026-12-16, with the real CR numbers and the dependencies declared then). **It is the visual
reference.** Its script holds the layout algorithm. Read it as a prototype, not as code to ship.

**Dependency: this CR goes after CR-655** ("Batch views: full page, zoom in the address, arrow
origins", `4-batch/2-actives/655-timeline-full-screen-button-zoom-in-the`). Its branch is based on
main once CR-655 is merged, or, in a stack, on CR-655's branch. The DAG's full-page button and its
`z=` zoom address are CR-655's mechanics, used here (Q6).

## Decisions (from `02-answers.md`)

- **Q1.** A DAG view, top to bottom: finished CRs at the top, in-progress and coming CRs below.
  Small cards (CR, slug, title; about 150 px wide at most). Every dependency visible. A real DAG
  layout in the look and feel of the Batch graph.
- **Q2.** Every declared dependency is drawn (`after`), not only the ones that block. A stack's
  branch base is not a dependency and is not drawn.
- **Q3.** The placement of v3: layers, an order that cuts crossings, each card centred on its
  neighbours, long edges routed around the cards. The first layout (rows by level, cards placed
  without care) was rejected.
- **Defaults taken by the Chief of Staff** on the user's "do it in the running batch", as the
  user's later answers leave them:
  - **(a)** The DAG is one more view in a batch's list of views, next to the existing Graph. It does
    not replace it.
  - **(b)** CRs with no dependency at all (they wait for nothing and nothing waits for them) go in a
    strip at the top, above the layers, wrapped, as in the mock.
  - **(c)** Overridden by Q5: no DAG on the Batches page.
  - **(d)** A closed batch shows the same DAG, drawn from its record.
  - **(e)** Overridden by Q6: the DAG zooms, with `z=`, and goes after CR-655.
- **Q4.** The tab reads **DAG**, in English and in French.
- **Q5.** No DAG on the Batches page for now. The DAG is only a tab of one batch's page; the Batches
  page stays as it is.
- **Q6.** The DAG zooms, and its zoom is kept in the address with `z=`. The view therefore depends
  on CR-655 (full page and zoom address) and goes after it.
- **Q7.** The free strip is ordered: finished CRs first, then in progress, then coming.
- **Q8.** A click on a card opens the CR's folder, as on the Graph and the Kanban (the Chief of
  Staff's default, to be confirmed by the user; the user did not answer it).

## What changes

Every path below is under `skills/chantier/scripts/cli/src/chantier/clients/web/` (the web client)
unless it says otherwise. The change reads `DESIGN.md` first and keeps it true (`AGENTS.md`).

### 1. A new tab, `dag`

- `js/core/router.js`: `TABS` gains `'dag'` right after `'graph'`:
  `['kanban', 'graph', 'dag', 'timeline', 'gantt', 'cards']`. The address takes `t=dag`, and the tab
  is kept on the device like the others (`batchTab`). `defaultTab()` (`js/core/store.js`) does not
  change: the Kanban is still the default on desktop and the Graph on a phone.
- `js/views/batch.js`: the Batch page's panel draws the DAG for the `dag` tab, on a live batch and
  on a closed batch's record (`recorded()`, decision (d)). A closed record's rows come from
  `recordRows(rec)` with their recorded `after`, the same rows the Graph uses. The tab's module
  (`render`, `mount`, `after`) is a new view, `js/views/batch-dag.js`. Like the Timeline, the Gantt
  and the time cards, it may be loaded on the tab's first opening (`LOADERS`).
- **Height.** The DAG behaves like the Graph tab: it fills the window on a wide screen (it joins the
  `wideGraph`/`fill` rule) and scrolls with the page on a narrow page or a narrow touch screen. Its
  one box scrolls both ways and is bound by `bindPan` (`js/ui/pan.js`): background drag, the `‹ ›`
  buttons, Left and Right on the focused box, Shift and the wheel. A redraw keeps the box's place
  (`data-scroll`).
- **Words.** A new key, `batch.tab_dag`, reads "DAG" in both `js/i18n/en-batch.js` and
  `js/i18n/fr-batch.js` (Q4), plus any line the view needs (the legend's words reuse
  `batch.legend_dep`, `batch.legend_met` and `state.*`).
- **The PR column** stands beside the DAG, as it does beside the Graph.
- **The Batches page** (`js/views/batches.js`) does not change: it shows no DAG (Q5).

### 2. The layout: a pure module

`js/model/dag-layout.js` is a new pure module with no DOM. It takes a batch's rows and the card's
size, and returns the free strip, the layers, each card's position and each edge's route. The mock
gives the method. A coder may improve it, but must never place cards worse than these rules allow:

- **Edges.** They are the Batch graph's: `edges(rows)` from `js/model/semantics.js`, meaning every
  `after` whose row is in the batch, implied ones included, and never the stack base (Q2). A wait is
  met by `isMet()` (merged or done). An edge from a cancelled or abandoned CR stays solid.
- **Free strip (b), ordered (Q7).** A CR with no edge in or out is placed in the strip at the top,
  wrapped, above the layers, under a dashed separator. The strip holds the finished CRs first (a
  closed row, `!isOpen()`: merged, done, cancelled or abandoned), then the CRs in progress (every
  other open row but the coming ones), then the coming CRs (`vstate()` `queued` or `waits`: not
  started yet). Within each group, the batch's record order. The mock has no heading for the strip.
  If the strip is empty, it is not drawn.
- **Layers.** Each connected CR sits in the layer one below the deepest CR it waits for, using the
  rule `levels()` already applies in `js/model/semantics.js` (a cycle counts as level 0). That puts
  finished CRs at the top and the in-progress and coming ones below them (Q1).
- **Order within a layer.** An edge that spans several layers runs through a dummy slot in each
  layer it crosses. Starting from record order, the layers are reordered by barycentre, sweeping
  down then up and repeating, so crossings go down (Q3).
- **Horizontal place.** Each card moves toward the mean centre of its neighbours (real or dummy),
  in alternating passes. The layer's order and a minimum gap between cards (20 px in the mock;
  dummies are narrower, 14 px) are kept. The DAG is centred in its box.
- **Edge routes.** An edge leaves the bottom edge of the CR it waits for and enters the top edge of
  the CR that waits. In between it passes through its dummy slots as a smooth curve, so it crosses
  no card. A card's outgoing ports are spread along its bottom edge and its incoming ports along its
  top edge, each list ordered by the x of the CR at the other end. An edge that would point upward
  (a cycle) is drawn upward as it is, which is the Batch graph's rule.

### 3. The card

- **Small card.** 144 px wide (at most about 150 px) and the mock's height (78 px), at the default
  zoom. It shows:
  - a top row with the CR number and the state badge (the graph's `badge(c)`: the state's icon and
    word, in the state's colour);
  - the slug, on one monospaced line with an ellipsis (`slug(c.folder)`);
  - the title, two lines at most with an ellipsis, and its whole text in `title`.

  It is a variant of the card component (`js/ui/card.js`). Following DESIGN.md's Components rule,
  it is styled in its own sheet, for example `css/components/card-dag.css`, and gets a row in
  DESIGN.md's Components table. It carries no folder chip, band, meta line, burst or wait count.
- **Look and feel of the Batch graph.** The dotted grid box (the `.gbox` ground), white cards with
  rounded corners on the card's hairline border, the state badge with icon and word, the teal
  `--accent` border on hover and focus, and only the board's tokens: no new colour, and no literal
  in a sheet (DESIGN.md's Tokens rule, checked by `tests/test_board_design.py`). An in-progress
  card keeps the state tint the mock shows on its border only if a token exists for it. Otherwise
  it keeps the plain border.
- **Opening (Q8).** A click, or Enter on a focused card, opens the CR's folder as a Graph node does
  (`opener`). A closed record's card opens nothing, as on the Graph. Each card has `tabindex="0"`.

### 4. The arrows

- Each edge is drawn from a small ring at its origin (the CR that finishes first) to an arrowhead
  at its end (the CR that waits). A met wait is dashed and lighter, and a wait still open is solid.
  The styles are the Batch graph's (`path.met`, `circle.ring`, `.head`, and the `--edge` and
  `--accent` colours, as in `css/views/batch-graph-edges.css`), as CR-655 leaves them. Shared rules
  can be reused or extended, but no new colour.
- Unlit arrows are drawn behind the cards.
- A legend line under the view, like the Graph's (`legend()` in `js/views/batch-graph-view.js`),
  gives the arrow, the dashed arrow and the states present.

### 5. Hover and focus

Hovering or focusing a card lights that CR, every CR it waits for and every CR that waits for it
(`related()` in `js/model/semantics.js`), with their arrows, rings and heads in `--accent`. Every
other card and arrow dims, at the Batch graph's opacities. The lit arrows are drawn above the cards
so they can be followed end to end, as on the Graph. Leaving the card, or blurring it, clears the
light.

### 6. Zoom, zoom address and full page (Q6, after CR-655)

The DAG is one more view that zooms, by CR-655's rules as merged:

- **Zoom.** The DAG has the zoom means CR-655's views share: the zoom buttons of its
  `panControls()` group, Ctrl and the wheel, the pinch and Safari's gestures. The zoom scales the
  whole drawing (cards, gaps, arrows, the free strip) about the box's view, and the layout is not
  computed again. The scroll place follows the zoom, as on the Kanban.
- **`z=`.** The DAG's zoom is written in the address as `z=` on `t=dag`, a row added to CR-655's
  table in `js/core/router.js`: written only when it differs from the default, with
  `history.replaceState`, read on load and on Back or Forward, brought inside the range when out of
  it, and dropped on a change of tab, view, project or batch, all as CR-655 does for the other
  tabs. The tab opens at the zoom it keeps as a preference, as the Kanban and the Graph do.
- **Full page.** The DAG's control group carries CR-655's full-page button and, in the full page,
  its browser full-screen button, with the same words, Escape order and behaviour. A click on a card
  in the full page opens the file panel above it.

### 7. Docs

- `DESIGN.md` gets a new section, "The Batch DAG", stating the rules above: the tab, the free strip
  and its order, the layers, the order and placement, the routes and ports, the card, the arrows,
  the hover, the zoom and full page, and the closed record. It also gets the card variant's row in
  Components, adds the DAG wherever DESIGN.md names the tabs ("The Batch views: height, navigation
  and zoom" lists which tabs fill the window and which zoom), and adds it to CR-655's list of views
  with the full-page button.
- `docs/chantier-web.md` adds the DAG tab: the tab list ("five tabs show the same batch five ways"
  becomes six), the address list (`&t=dag`, and `z=` for it), plus a paragraph describing the view.
- `scripts/docs_screenshots.py` gains `"batch-dag": tab("dag")`. `just docs-screenshots` adds
  `docs/chantier-web/batch-dag-pc.png` (and the phone image if the script takes one for every tab),
  and `docs/chantier-web.md` shows it.

## Out of scope

- The existing Batch graph (its bands, arrows, centring, widths) does not change. The DAG sits
  beside it (a).
- The Batches page: no DAG, no switch, no change (Q5).
- No change to the server, the CLI, the record or the data the client receives. The DAG uses the
  rows and `after` the Graph already gets.
- No stack-base edge, no Gantt change, and no new colour or token.
- CR-655's full-page and `z=` mechanics are not built here: this CR uses them, once CR-655 is in its
  base.

## Evidence

1. **The layout, under Node.** A new probe, `skills/chantier/scripts/cli/tests/web_dag_probe.mjs`,
   run by a Python test the way `web_batches_probe.mjs` is (skipped when there is no node). It
   loads the shipped `js/model/dag-layout.js` at the head under test and runs it on a fixture: the
   mock's batch-36 snapshot (17 CRs, the states it shows, and its 10 edges 642→638, 642→645,
   642→649, 638→649, 638→653, 643→653, 649→653, 640→651, 640→654, 650→654). The test asserts:
   - the free strip holds exactly 634, 637, 641, 644, 646 (merged), then 647, 648 (queued), in that
     order;
   - on a second fixture whose record order mixes the groups (a queued CR, then a working one, then
     a merged one, none with an edge), the strip reads merged, working, queued (Q7);
   - the layers are {642, 643, 640, 650}, {638, 645, 651, 654}, {649} and {653};
   - zero edge crossings between adjacent layers, counting the dummy slots;
   - no two cards of a layer overlap, and the gap is at least the minimum;
   - no edge route crosses a card's box (its curve, sampled, stays out of every card except at its
     two ends);
   - the ports of a card with several edges on one side are distinct and ordered by the other
     end's x;
   - a fixture with a cycle (A waits for B, B waits for A) and one with an edge to a CR outside the
     batch both give a layout with no error and no edge to the missing row;
   - a closed record's rows (a `recordRows` shape) give the same layers.
2. **The tab and its words, from the shipped files.** A test reads `js/core/router.js` (`TABS` holds
   `'dag'` right after `'graph'`, and `z=` is read and written for `t=dag`), both i18n files
   (`batch.tab_dag` reads "DAG" in English and in French, and every new key exists in both), the new
   sheet (tokens only: `tests/test_board_design.py` passes with the new sheet and its Components
   row), and `DESIGN.md` (the new section and the component row).
3. **Hover.** The probe, or a test on the shipped view, shows that lighting a CR on the fixture
   lights exactly `related(rows, id)` and its edges. For 638 that is 642, 649 and 653, and the edges
   642→638, 638→649 and 638→653.
4. **Against the mock.** The Verifier opens the DAG tab on a live batch that holds the fixture's CRs
   and dependencies, or on the demo with the screenshot script's fixed clock (see
   `.agents/guidelines/screenshots.guidelines.md`), and compares it with
   `work/prototypes/dag-mock.html` opened in the same browser. Same strip (in the Q7 order), same
   layers, cards of the same size and content at the default zoom, arrows from ring to head, dashed
   when met, and the hover lighting the same set. A click on a card opens its folder. The PR
   carries the before and after captures of the Batch page (`batch-dag` after; the tab bar before
   and after), on desktop and on a phone.
5. **Closed batch.** The DAG tab on a closed batch of the demo (`batch&b=batch-01`) draws the
   record's CRs with their recorded waits, with no PR column and no link.
6. **Zoom and full page.** The DAG passes CR-655's own checks for a view that zooms and has the
   full-page button: zooming in writes `z=` on `t=dag` with no new history entry, a reload with that
   address opens the DAG at that zoom, a change of tab drops it, and the full-page button and
   Escape behave as on the other views.
7. **The Batches page.** It is unchanged: its view and its tests are untouched, and it shows no DAG.
8. `just check` passes (the Driver reads the PR's `check` jobs, `AGENTS.md`). This is a web-client
   change, so `just scenario` (ubuntu) is green at the PR's head.
