# Investigation CR-644

Web root `W` = `skills/chantier/scripts/cli/src/chantier/clients/web/` (read at the worktree head, base origin/main).
The specification's code facts hold; checked by reading, nothing run.

## Files and entry points

New: `W/js/views/batches.js` (render/mount/after), `W/css/views/batches.css` (linked in `index.html` like the others).

Edited:
- `js/views/registry.js`: entry `{ id: 'batches', icon, word: 'nav.batches', overview: batches }` after `inbox`, no `module`. `moduleFor(view, project)` returns `undefined` on a project (host.js shows "Loading" for ever): make `moduleFor` return `null` for a missing module, and have `host.js` not be reached (see router).
- `js/ui/sidebar.js` `shown` (used by `bottombar.js`): on a project, require `view.module`: `state.project === ALL ? Boolean(view.overview) : Boolean(view.module)`.
- `js/core/router.js` `settle`: add the reverse rule: a project (not ALL) with a view that has no module (needs a `rules.projectViews`, so `configure(views, overview, topics, projectViews)` in `main.js`) goes to `home`. Needed also in `go` via `known`, and in `resolve`.
- `js/main.js`: `[data-view]` click calls `go({view})` only; the column title needs a link to `{project, view: 'batch'}` through `router.href` with the `confirmLeave` guard (new `goOnClick(body, '[data-batch-open]', el => ({project, view:'batch'}))` plus a real `<a href>`; `go` with project set resets state via `apply`).
- `js/views/batch-graph.js`: module state `lit` is global (`let lit`); make it per root (a `WeakMap` root -> id, or store on the root's dataset). `drawEdges` uses `$('.graph', root)` (first graph): for a column pass the column element as `root` (works already, one graph per column root). `bindLight(root, rowsNow)` is already per-root; its cleanup sets the global `lit = null`, which must become per root. Keys: `data-key="graph"`, `data-scroll`, `node-${cr}`, `open-c:CR-n` repeat across columns: prefix with the project (add a `scope` argument to `graphBlock`, `node`, `opener(key, scope)`; `paint.js` finds focus and scrolls by `data-key` over the whole root, so duplicates move the wrong box). CSS in `batch-graph.css` is all under `.batch`: add a `.bcol` ancestor selector (or give the column the class `batch`) rather than copy.
- `js/ui/pan-drag.js`: `bindDrag(root, boxOf)` moves one box on both axes and `fits` refuses when it fits. Change to accept `boxesOf(event)` returning `{ y: column box, x: row box }` (both optional), refuse only when neither overflows, set `box.scrollTop` from the column and `scrollLeft` from the row, report `moved` (callback `onDrag(box)`) so the page suspends that column. Existing callers (`pan.js`: `bindDrag(root, boxOf)`) keep a one-box adapter. `OWN` selector already refuses cards, links, buttons.
- `js/core/paint.js`: `restore` runs inside `paint`; centring must come after it: do it in the view's `after(root, state)` (host.js calls `view.after` after `paint`), so no `paint.js` change is needed except that scrolled elements are named by `data-key`/`data-scroll`: give each column box a unique `data-scroll="col-<project>"` and the row `data-scroll="batches-row"`. A drag in progress: `pan-drag` finds the box again with `boxesOf` at each move, so a redraw that replaces markup is survived if `boxesOf` resolves by project id from `drag`.
- `js/panel/panel.js` `syncPanel` closes a panel whose `project !== state.project`; `js/ui/open.js` uses `targetFor(state, key)` on the shown project's record. For ALL on this page: `openPanel(state, target)` with `project` of the column (the spec says the panel is that project's). Smallest: a click handler in `batches.js` (not `bindOpen`) that builds the target from that column's record and calls `openPanel({ ...state, project: pid }, target)`; `syncPanel` must skip the close when the view is `batches`, and `panelMarkup`/`current(state)` (uses `state.data`, empty on ALL) must read the column's record: hold a store key `panelRecord`/`panelData` set at open and refreshed from the live column subscription; `js/panel/load.js` reads `snapshot().panel.project` already. This is the riskiest part: `panel/head.js`, `griller` and `tree` read `state.data?.batch`.
- `js/i18n/en.js`, `fr.js`: `nav.batches` ("Batches" / "Batchs" pending Q1), empty sentence, `batches.recentre`, "graph not there", aria labels. Reuse `batch.no_cr_yet`, `state.*`.
- `W/DESIGN.md` (read first): new section, menu rule, graph's "never scrolls by itself" rule scoped to the Batch tab, panel-on-ALL exception, drag two boxes, tokens.
- `docs/web-board.md`, `scripts/docs_screenshots.py` (`STEPS`, `NAMED_ONLY`-style entry; a step that builds a second open batch in its own surface copy, `make_surface`/`fix_board`), tests below.

Data: the `board` line gives each project's `batch` (id, state, merged/total, spent) in the store (`state.board.projects`, `overview.js` reads `p.batch`, `p.merged`, `p.total`, `p.spent_usd`). Per column `subscribe('project', { project }, cb)` from `core/transport.js` (as `activity-feed.js` `watchOne`, keep the stop functions in a Map synced to the board list, `MAX_SUBS` 32 caps; refusal callback shows the "graph not there" line). Keep each record `withLive(data)` in a module Map and call `update({})` (or a dedicated key) to redraw; `host.js` repaints on every store change.

Centring (after paint, per column): target scrollTop of the column box = (target y within the content) - box.clientHeight/2, clamped to `[0, scrollHeight - clientHeight]` (clamp gives "no blank space"). Targets by `[data-band]` rects: progress band mid; else boundary between the finished band bottom and the coming band top (midpoint of the gap); finished only: last node bottom; queued only: first node top. Keep a per-column signature of `(cr, state)` of the in-progress CRs plus band membership (not cost/age); re-centre only when it changes, on resize of the box (ResizeObserver or `onPageResize` plus `document.fonts.ready`, same moments as `drawEdges`) and on Recentre; a suspended set (module `Set`, cleared in `mount`). Suspend triggers: drag (and, if Q2 is yes, user `scroll` events not caused by our own `scrollTop` assignment: flag it) .

Layout: `.bcol` fixed width (token), row `display:flex; overflow-x:auto` with `scroll-snap-type: x mandatory` on narrow only; the page fills the window like Triage (`css/shell.css` line 127 `.view:has(> .triage)`: add `.view:has(> .batches)`); columns `overflow-y:auto`; head `position: sticky; top: 0`. Layout steps (760/960) via `core/page-width.js` only; no third (guarded by `test_board_layout_steps.py`). CR-634 narrow rules: row must be the only horizontal scroller (`min-width: 0` all the way).

## Smallest change that meets the spec

A view module that renders one `<section class="bcol">` per open batch containing a head and `graphBlock(rows, batch, now)` (scoped keys); reuse of `drawEdges`/`bindLight` per column root; per-root `lit`; `pan-drag` generalised to two boxes; the registry/sidebar/router rules for a no-module entry; the panel for another project than the shown one; strings; DESIGN; docs; capture step; tests.

## Risks

- Panel on ALL (above): `state.data`-based readers in `panel/*`, `ui/open.js`, `model/targets.js` assume the shown project; `closePanel` on leaving the page must be added (`panel.project !== state.project` already closes on project change, but `ALL` to `ALL` view change closes via `closed` in router `apply` when `turned`: fine).
- `let lit` global and fixed `data-key`s: hover in one column would dim cards of another with the same CR number; `paint.js` restores scroll/focus by `data-key` and would copy a scroll to the wrong column.
- `moduleFor` undefined: "Loading" for ever and the empty `settle` path; also `go({view})` for a view unknown on a project (`known` only checks the global list). Search `overviewIds`, `knows(` (links to later views), `ids()` users; `test_board_web_menu.py` asserts menu lists.
- `bindDrag` change must keep `test_board_pan_web.py` string checks (`pointerType === 'touch'`); `test_board_design.py` may assert tokens/fixed widths and no raw colours/px: add tokens in the DESIGN table and the sheet's `:root`.
- Old-value search: `--graph-width` (`max-width` of `.graph`) is the reading width; a column should use the same token, not a copy. `.batch .graph` padding reserves the right lane for arrows (`--space-off-50`): the column must not clip it (`gscroll overflow-x:hidden`).
- Subscriptions: the page adds up to N `project` subscriptions while the activity feed (Notifications) is not mounted (separate page); the always-on `board` and `inbox` watch count against `MAX_SUBS` 32; unsubscribe on leave.
- `scrollsOf` in `paint.js` records only elements with scroll above 0: a column at top 0 is not restored, fine, centring follows anyway.
- Scroll events from our own centring would suspend the column if Q2 is accepted: needs the programmatic-scroll flag.
- Windows/Playwright: `docs_screenshots.py` needs Playwright and a built surface; the demo has one open batch only.

## Questions only the user can answer

None beyond the spec's four (name, what suspends, dark shots, second demo batch); the specification proposes answers, the Coder can follow the proposals unless the Chief of Staff says otherwise. Proposed: (1) "Batches"/"Batchs"; (2) any user vertical scroll suspends; (3) light only; (4) capture script's own copy.

## Evidence plan

Kind: a visible web UI change plus tests; `.agents/guidelines/screenshots.guidelines.md` rules (not re-read here; the Coder reads it).
- Before/after screenshots through `scripts/docs_screenshots.py` (`just docs-screenshots-pr`): before = menu of "All projects" with no Batches entry (from base SHA), after = the page with two open-batch columns, wide and phone width, light, with SHA, no username or home folder in the image; the demo needs a second open batch added by the script's own surface copy (Q4 proposal b).
- Tests (parametrized, file reads, no browser) in `test_board_web_menu.py` (menu order, absent from a project, address on a project lands on Home), `test_board_graph_arrows.py` (per-root `lit`, scoped keys, per-column arrows), `test_board_pan_web.py` (two-box drag), `test_board_design.py` (new section and tokens), `test_board_layout_steps.py` (no third step). Centring targets are only readable in a real browser (no JS runner in the tests): table logic kept in a small pure module (e.g. `js/model/centring.js`) so a test can parse its rules; behaviours 5.1-5.7 of the spec are the Verifier's in a real browser.
- `scripts/web_narrow_audit.py --widths 375,600,760,900,1100` exit 0 with the step included; `just check-changed` as the worker gate, long gate `scenario` at the PR head.
- Cannot be shown by a still: drag, follow/suspend, live-update centring (Verifier's browser run; a short note, no video).
