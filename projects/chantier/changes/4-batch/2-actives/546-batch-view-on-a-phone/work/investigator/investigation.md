# CR-546 investigation: the batch view on a phone, one vertical graph

Read at the worktree head `fd348eb2`. `WEB` = `skills/chantier/scripts/cli/src/chantier/clients/web/`,
`TESTS` = `skills/chantier/scripts/cli/tests/` (the spec's `tests/...` paths live there).

## Files and entry points

| File | Today | Change |
| --- | --- | --- |
| `WEB/js/views/batch-graph.js` | `graphBlock` (levels -> `orderLevels` -> `.lvl` columns, `foldBar`, `toggleFold`, `unfolded`); `node`/`recordedNode`; `drawEdges` + `path` (right edge to left edge S-curve) + `head` (tip on the left edge); `light`/`related`; `badge`, `bindLight` used by the Gantt | One column in up to three `.band` sections (Finished `!isOpen`, In progress open and not `queued`, Coming `queued`; empty band not drawn). Order inside a band: `levels(rows)` over all rows turned into a `cr -> level` map, stable sort, ties in record order. Delete `level()`, `foldBar`, `toggleFold`, `unfolded`, the `orderLevels` import. `drawEdges`: keep only open rows in `shown`, so `reducedEdges` runs over open CRs only; new `path`/`head` that route in a lane. `light`, `relight`, `bindLight`, `badge`, `marker` unchanged (the Gantt imports them). |
| `WEB/js/views/batch.js` | `graphTab.mount` binds `[data-fold]`; `graphTab.after` = `drawEdges`; `figures`/`recordFigures` markup; `render` order `bhead`, `bwrap(gcol, prsBlock)` | Drop `toggleFold` import and the `stopFold` delegate. Add the one scroll in `graphTab.after` (module-level `opened` flag; when `.graph` is in the root, set the flag and `$('[data-band="progress"]').scrollIntoView({block:'start'})` if there is one; the flag is set even with no In progress band, otherwise a CR that starts later scrolls the page on a live update, against Q4/Q14). The scroll container is `.main` (`css/shell.css`: `overflow-y:auto`), not the window; `scrollIntoView` handles that. Markup of figures and `render` stays. |
| `WEB/js/core/router.js` | `TABS[0]` as default in `keptTab`, `resolve`, `settle`, `keep`, `apply`, `tabOf`; comment "the first is the default" | One `defaultTab()` = `matchMedia('(max-width: 760px)').matches ? 'graph' : 'kanban'`, used at each of those six places; the comment corrected. `TABS` keeps `kanban` first. |
| `WEB/js/core/store.js` | initial `batchTab: 'kanban'` | Must read the same rule. `router.js` imports `store.js`, so the helper cannot live in the router without a cycle: put `defaultTab()` in `store.js` (exported) and import it in the router, or initialise `batchTab` to `null` and let the router set it (first `apply`). Coder's choice; the first is smaller. |
| `WEB/js/model/semantics.js` | `levels`, `orderLevels` (lines 208-229), `reducedEdges`, `related`, `edges` | Delete `orderLevels` and its comment. `levels` stays (ordering). The Gantt uses `edges`. |
| `WEB/css/views/batch-graph.css` | `.gscroll` `overflow-x:auto`; `.graph` flex row; `.gbar`, `.lvl` (z-index 1, 180-300px, `container: graph-level`), `.lvlh`; phone block `.lvl {width:250px}` | `.gscroll` no sideways scroll; `.graph` a centred column (`max-width` = new token, `margin-inline:auto`), padding-right for the lane; `.band` (z-index 1, flex column, gap) and `.bandh` replace `.lvl`/`.lvlh`; delete `.gbar`, the phone block. Keep the `svg.edges`, `.np`, `.spark`, `.gate` rules (`.gscroll[data-scroll="gantt"]` in `batch-gantt.css` still needs `.gscroll`). |
| `WEB/css/views/batch.css` | phone block: `.bhead` 2 columns, `.gcol {order:1}` | `.bhead` stays `repeat(4, minmax(0,1fr))` (it is already 4 columns on desktop; just delete the `1fr 1fr` override), delete `.batch .gcol {order:1}` (that rule is what puts the PR column first); the title-row rules stay. |
| `WEB/css/components.css` | `.kpi` (padding `--space-3 --space-4`, `b` 24px, `.sub`) | Phone block scoped `.batch .bhead .kpi`: smaller padding, label and value type, `.sub` and `.meter` `display:none`. `.kpi` and `.meter` are not in DESIGN.md's component table, so `test_board_design`'s component check lets `batch.css` do it too (as `costs.css` does for `.costs .kpi`); the spec's place, `components.css`, also passes. "Handed back ready" in a quarter of 375px needs `min-width:0` + ellipsis or two lines: check at 375px. |
| `WEB/css/components/card.css` | `.card-compact` variant (top row no wrap, `.tag`/`.sb` `flex:none`) | Phone lightening of the graph node, see "The card" below. |
| `WEB/css/components/chip.css` | lines 223-228 `@container graph-level (max-width:239px) { .sb .sbw {display:none} }` | Delete the block (its container goes with `.lvl`). The badge shows its word; the `.lbl` already shrinks (`min-width:0`). Check at 375px that the badge word fits on the top row (number, "next" tag, label, burst, badge). |
| `WEB/css/tokens.css` + `WEB/DESIGN.md` table | no 720px token (`--ticket-width` 420, `--panel-width` 680) | Add `--graph-width: 720px` (kind `size`) and its table row; `test_token_table` fails otherwise. Lane/gutter spacing: existing `--space-*`. |
| `WEB/js/i18n/en.js`, `fr.js` | `batch.no_dep`, `batch.level`, `batch.fold_merged/cancelled/show/hide` | Replace the first two by `batch.band_finished` / `band_progress` / `band_coming` (Finished, In progress, Coming; Terminés, En cours, À venir) and delete the four fold keys in both files. Keep `batch.fold_abandoned` (en-batch.js/fr-batch.js, `droppedSub`), `batch.waits_for`, `batch.arrow`, `batch.hover` (the Gantt shares it). The `batch.arrow` legend sentence stays true. |
| `WEB/DESIGN.md` | "The Batch graph's arrows" (344), "layout" (361), "title row" (326), card rule (line ~37 "a CR card shows its batch folder") | Rewrite the two graph sections per the spec; add a "The Batch page on a phone" section (tile row, PR column below, lighter card, default tab); say in the card rule that the folder chip is hidden in the graph on a phone. |
| `TESTS/test_board_graph_arrows.py` | `test_the_graph_draws_one_head_per_cr_and_the_lit_arrows_on_top` uses `_rule(css, ".batch .lvl")` for z-index (line 40); `test_the_graph_draws_the_reduction_folds_the_done_and_fits_the_column` guards `orderLevels`, `foldBar`, `.lvl`, `graph-level`, the fold keys | Both change: the first compares `svg.edges.top` to `.batch .band`; the second is rewritten (bands present, `reducedEdges` in `drawEdges`, no `orderLevels`/`data-fold`/`.gbar`/`.lvl`/`graph-level`, fold keys absent but `waits_for` and `batch.arrow` present in both languages, band keys present in both). The function slices `graph.index("function path(")`, `"function head("`, `"let lit"`, `"export function graphBlock"` are anchors: keep those names or update the slices. |
| `TESTS/test_board_design.py` | `test_a_batch_view_draws_the_batch_folder_chip_not_a_priority` reads `priority: c.stage` in `batch-graph.js` | Keep `priority: c.stage` in the markup and hide the chip in CSS: the test then needs no change (the spec's first branch). |
| `docs/web-board.md` lines 40, 44, 54 (prose), `scripts/docs_screenshots.py` (comment "on a phone the PR column comes first", wait on `.graph svg.edges path.head`) | describe levels, the "N merged" chip, Kanban as the only default, a closed record's arrows | Not named by the spec. The prose goes stale; screenshots are out of scope (retaken before a release). See the questions. |

## The card (Q5, Q12), where the test rules bite

`test_components` forbids a page sheet from restyling a registered component's class (`tag`,
`lbl`, `sb`, `card-*`...) with anything but layout properties; `display:none` is not layout. So:

- Folder chip: rule in `card.css` (the card's own sheet), selecting structurally, e.g.
  `@media (max-width: 760px) { .card-compact.node > .card-top > :first-child { display:none } }`.
  `card.js` guarantees the priority chip is the first child of `.card-top`, `node` is no
  registered class. No class on `.tag.pri-*` in the selector (that is `chip.css`'s).
- Footer: `meta`, `end` and `foot` are all children of `.card-meta`, and the merged "merged N
  ago" span has no class (`gate` has). Hiding "everything but the foot" needs a hook: add a class
  on the foot spans in `mergedBand` (and one on the node for a merged CR, e.g. `node mg`), then in
  `card.css`: `.card-compact.node:not(.mg) .card-meta {display:none}` and, for `.mg`, hide the
  `meta` spans and `.card-end` (`:not(.ago, .gate)`). Without a hook, `:has()` would do but no sheet
  uses it yet. An empty band must not leave its padding and top border: hide `.card-meta` whole.
- Keep: `.tag.cr`, `nextTag`, `.lbl`, `spark`, `.sb`, title, `.np`; Q12 says "next" tag, burst, merged
  ago and gate stay.
- The Gantt's label cell is also a `compact` card, with `.node`? Check `batch-gantt.js` line 63
  (it sets `variants:['compact']`): scope the phone rules to the graph (`.graph .card-compact`,
  `.graph` is no registered class) so the Gantt label keeps its chip.

## The arrows: the design point the spec leaves to the Coder

- An arrow must never cross a card (Q13) and each waiting CR has one head "where all its arrows
  meet". If a neighbour arrow enters the top edge and a lane arrow enters the side, one CR gets two
  meeting points. Smallest rule: every arrow leaves the source's right edge, runs down or up the
  lane beside the column and enters the waiting card's right edge, head pointing left. It needs no
  neighbour test, handles upward waits as is, and keeps `path.head[data-to]` one per target.
  Parallel arrows need separate lane x (interval colouring over the vertical spans) so two do not
  overlap; the lane sits inside `.graph`'s right padding and the svg stays measured from zero.
- Lit arrows are copied to `svg.edges.top` by `lightEdges`; the unlit ones stay under the cards:
  `.band` z-index 1 over the svg z-index 0, as `.lvl` was.
- `reducedEdges` over open CRs only changes which arrows show: a transitive wait that went through a
  finished CR is now drawn directly (the finished CR is not in `shown`). That is what the spec asks
  (Q16, "reducedEdges over open CRs only"); the tap still lights through `related()` over all rows.
- Every `CSS.escape`/`.node[data-id]` lookup in `drawEdges` finds nodes of finished CRs too; filter by
  `isOpen` before, not after, the lookup.

## Risks (every value derived from the old ones, found by searching)

- `.lvl` width values (180, 250, 300px), `container: graph-level`, `239px`: only in
  `batch-graph.css`, `chip.css` (searched `graph-level`, `\.lvl`, `lvlh`, `gscroll`, `gbar`). `.gbar` also
  names the Griller's own bar (`css/griller.css`, `js/panel/griller.js`): different element, leave it.
  `.gscroll` is shared with the Gantt (`batch-gantt.css`, `data-scroll="gantt"`): keep its class.
- Old keys: `batch.no_dep`, `batch.level`, `batch.fold_*` used only by `batch-graph.js` and `batch.js`;
  `fold_abandoned` kept. `test_board_graph_arrows.py` is the only test naming them.
- `drawEdges` still serves the Gantt? No: the Gantt draws its own `.gt-svg`; `drawEdges` looks up
  `.graph` and `svg.edges:not(.top)` and returns when absent. The spec's "the Gantt's `drawEdges`" is
  `bindLight`, `light`, `relight`, `marker`, `badge` only. Do not rename them.
- `scripts/docs_screenshots.py` waits for `.graph svg.edges path.head`: on the demo batch open waits
  remain (CR-143 -> CR-145, CR-144 -> CR-147, CR-145/146 -> CR-148), so the selector still matches.
- Closed record: all CRs finished, so it draws no arrow at all, and `batch.deps_partial` /
  `batch.deps_none` ("... no arrow") notes describe arrows that no longer exist. See the questions.
- The kept-tab preference: `keep()` writes `batchTab` each time the Batch view shows, so any device
  that has opened the Batch page already holds `kanban` (the old default) and keeps it. The width
  default reaches only a device that never opened Batch (or a cleared `localStorage`).
- Phone tiles: label "Handed back ready" and a value like "$63.18" in a quarter of 375px
  (about 80px after gaps) can overflow; the figure type needs an existing `--text-*`/`--title-phone`
  token (24px as now is too big; `--text-off-18` or `--text` exist, no new token needed).
- Resize across 760px: the default tab is read at load only; the one scroll never repeats, so a
  rotation changes nothing by itself. `matchMedia` runs in the browser only; no Python test can run it,
  the structure test reads the source.
- CR-545 (`after CR-545`, same `DESIGN.md` and `batch.css`, `js/core/paint.js`): expect a rebase conflict
  in those two files; this CR adds no scroll-restoring code.
- Windows long gate waived (O-11, stack): validated by CR-548. `just check` and `just eval-dry-run`
  before the first push still owed (the change is under the CLI's `src/`).

## Questions only the user can answer

1. **Q7 reaches few devices.** Because `keep()` stores the shown tab at every visit, a phone that
   already opened the Batch page keeps `kanban`; only a first visit opens on the Graph. Is that what
   the owner means ("the last tab chosen is kept as today"), or should the phone's first load after
   this release ignore a stored `kanban` once? (Recommended: ship as specified, tell the owner.)
2. **Closed batch's record: no arrow.** Every CR is Finished, so the record loses all its arrows and
   `batch.deps_partial` / `batch.deps_none` ("... no arrow") become misleading. Accept (the spec's
   wording), or keep the two notes out and draw nothing? (Recommended: accept; the Coder removes the
   two notes' arrow wording only if the Chief of Staff says so.)
3. **`docs/web-board.md` prose** (lines 40, 44, 54: levels, "N merged" chip, Kanban the default tab,
   arrows on a closed record) is outside the spec's file list. Update the prose in this PR (small), or
   leave it to the release's screenshot pass? (Recommended: update the prose here, leave the images.)

No other question: lane routing, the foot hook and the token's name are the Coder's.

## Evidence plan

Kind of change: a visible UI change to the web board, plus structure tests. The project's rules
(AGENTS.md; the spec's "Evidence that proves it") ask for `just check`, `just eval-dry-run`, and
screenshots in the PR's Deliverables from a real browser run at the PR's head, 375x812 and desktop,
hiding the user name, home folder, network address and key (floor 8). There is no pane screenshot
rule here (not `hooks/register.tsx`).

Technique: the repository's own browser harness, `scripts/docs_screenshots.py` (Playwright,
Chromium already in `~/AppData/Local/ms-playwright`, `uv run --script`), which copies `docs/demo/`
to a temp folder, serves it with `chantier serve` on loopback with a fixed clock, fakes the surface
name and path in the page (`fix_board*`, `SURFACE_SHOWN`) and takes viewport shots. A one-off script in
`work/scratch/` imports its helpers and drives the demo project `shop-api`; the images go to
`evidence/`. The demo batch has 1 merged, 2 working, 1 blocked, 3 ready, 2 queued: patch the served
copy's `batch.json` (`CR-142` to `merged`) so there are two finished, two in progress plus the blocked
one, two coming, with open waits (`CR-144 -> CR-147`, `CR-145/146 -> CR-148`, the last a non-neighbour
arrow in the lane). Use a fresh context per width (so the width default is read, no stored tab).

Captures (each at the PR's head; "before" is the same script on the base build, from the main
checkout read-only or the committed `docs/web-board/batch-phone.png` and `batch-graph-pc.png`):

1. Phone 375x812, no `t=`: the Graph tab selected, figures in one row of four with no sub-line or meter,
   the tab bar right below, the page scrolled to the "In progress" heading, the PR column under the
   graph. Full-page shot as well as the viewport shot (the PR column is below the fold).
2. Phone, scrolled to the top: Finished band unfolded above, bands in order, arrows only between
   unfinished CRs, no arrow from a finished CR; card without folder chip or footer, with the "next"
   tag, folder label, burst (set the clock so a CR changed under ten minutes ago), badge, title, step
   line; a merged CR still with "merged N ago".
3. Phone, tap a CR with a wait on a finished CR: it lights the waits and the finished CR as a card,
   no arrow to it.
4. Desktop 1400x860: Kanban by default (fresh context), then the Graph tab: column centred at about
   720px (assert the `.graph` box width in the script and print it), bands, lane arrow beside it
   crossing no card (assert no path point inside a node's rect), four tiles with their sub-lines and
   meter, PR column on the right, full card with folder chip and footer.
5. Scroll checks, as printed assertions of `.main`'s `scrollTop` rather than pictures: nonzero after
   the first show of the Graph tab; unchanged after (a) a CR changing state in the served `batch.json`
   (wait for the board's refresh), (b) a viewport resize and a 375x812 to 812x375 rotation, (c) the
   Kanban tab and back (no second scroll); zero when no CR is in progress. One line of output each.
6. Gantt tab and a closed batch's record (the demo's archives, `v=batch&b=<closed id>` if the demo has
   one, else a patched copy) still draw: one shot each, or `.gt-svg *` and `.graph .band` selectors found.
7. Default-tab rule: a context with `localStorage chantier.batchTab=kanban` on the phone opens Kanban
   (the kept tab wins); `t=gantt` in the address wins over both.

Structure evidence: `just test` on the two rewritten files (`test_board_graph_arrows.py`,
`test_board_design.py`), `just check` and `just eval-dry-run` outputs, in the PR text. The long gate is
waived (O-11).

Cannot be shown: a real touch device and the browser's own rotation (Chromium emulation only); the
page's jump to the top-left after a refresh (CR-545's root, this CR only proves it adds no scroll of
its own); Windows (the long gate's run is CR-548's); the `docs/` screenshots (retaken by hand before a
release). The PR's Deliverables carry the captures 1 to 4 and the printed lines of 5 and 7.
