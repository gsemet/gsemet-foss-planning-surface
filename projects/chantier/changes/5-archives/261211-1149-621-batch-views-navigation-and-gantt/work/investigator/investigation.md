# CR-621 investigation (before round 1)

`WEB` = `skills/chantier/scripts/cli/src/chantier/clients/web/`. `TESTS` =
`skills/chantier/scripts/cli/tests/`. The worktree was only read. Probes: `work/scratch/probe_before.py`,
`work/scratch/probe_input.py` (`uv run --script <probe> <worktree> <main checkout>`).

## Files and entry points

| What | Where | Today |
| --- | --- | --- |
| Shell height | `WEB/css/shell.css` (`.app` 100dvh, `.main` scrolls, `.view` flex `1 0 auto`; `.view:has(> .triage)` is the pattern) | at <=760px `.main` already ends at the top of `.bnav`: no `calc` with `--bar-height` is needed |
| Batch layout | `WEB/css/views/batch.css` (`.bwrap` grid, `minmax(0,1fr) 380px`; one column <=1100px; `.bkanban`) | box heights come from their content |
| Boxes | `batch-graph.css` `.gscroll`; `batch-gantt.css` (`240px minmax(400px,1fr)`, 220px <=700); `batch-timeline.css` `.tl-scroll`; `batch.css` `.kanban .board` | |
| Page | `WEB/js/views/batch.js`: `render`, `tabModule(state)` (null for kanban and for a closed record), `mount(root)` once per project and view, `after(root,state)` swaps the tab module's mount and cleanup | the Kanban has no binding |
| Views | `batch-timeline.js` (markup ~l.121, `bind`, `jumpState`, `toNow`), `batch-gantt.js` (`scaleOf` l.28, `ticksOf` l.40, markup l.72, `after` draws the SVG from `.gt-area`'s measured width), `batch-kanban.js` (pure `kanbanBlock`), `batch-prs.js` (`prsBlock`, count in `h3 .c`) | |
| Scale | `WEB/js/model/timeline.js`: `PX_PER_MIN` l.7, `scaleOf` l.23 (piecewise: folds are `FOLD_W`), `ticksOf` l.57 (every quarter hour). `views/batch-timeline-lanes.js` fits texts to widths | no px-to-instant function |
| Redraw | `WEB/js/core/paint.js`: restores scroll by `data-scroll`, else `data-key`, and focus by `data-key`, after `applyVars` and BEFORE the view's `after()`. `core/store.js` `update()` is synchronous | |
| Words | `js/i18n/en-batch.js`, `fr-batch.js` (`batch.tl_hint` l.52); `en.js`, `fr.js` (`batch.hover` l.204; `batch-graph.js` l.111 uses it too) | |
| Docs | `WEB/DESIGN.md` (~l.60 shell height, ~l.423 Timeline, ~l.456 phone); `docs/web-board.md` l.46, 52, 60 turn stale (the spec does not name this file) | |

## Smallest change

- New `WEB/js/ui/pan.js`, delegated on the root (a repaint replaces the box): `wheel` with
  `{passive:false}` (`core/dom.js` `delegate` takes no options), captured `scroll`, mouse/pen drag plus
  a capture-phase click guard, `keydown` only when `event.target` is the box, `gesture*`, and one
  function that renders and syncs the control group (hidden, disabled; on scroll, resize, after, fonts).
- `batch.js`: mark the fill case (a live batch with a box, on kanban/timeline/gantt only). In
  `batch.css`, `.view:has(> .batch.<mark>)` as Triage, then a flex / `min-height:0` chain
  `.batch > .bwrap > .gcol > tabpanel > frame > box`. PR panel: open state in a module variable (closed
  by default, survives repaints), placed above at <=1100px. A bare `<details>` would lose its state on a
  repaint and would also collapse above 1100px.
- Kanban: `data-scroll="kanban"` and a `data-key` on `.board`; `.bkanban{flex:1;min-height:0}`; a small
  binding.
- Timeline and Gantt: one line above the box (controls and hint or read-out); `data-key`,
  `tabindex="0"`, label on the box (focus restore needs the `data-key`); zoom in a module variable.
- Timeline zoom: a zoom argument to `scaleOf`, and its inverse for the anchor.
- Gantt zoom: the width must be in the rendered markup (a `data-vars` property such as `--z`, the
  400px floor and the 240/220px labels kept), or paint's scroll restore clamps before `after()`.
- `css/components/chip.css`: `button.tag:disabled` and a hidden rule (`.tag` sets `display`, which beats
  `[hidden]`; `.tl-jump` already needs its own rule).
- Four i18n files, `DESIGN.md`, `docs/web-board.md`, one test file beside `test_board_timeline_web.py`.
  `index.html` only for a new sheet.

## Existing tests the change must keep

- `test_board_design.py`: tokens only; page sheets set layout properties only on component classes;
  `shell.css` has no `:has(.kanban)`; `batch-kanban.js` holds none of `draggable`, `dragstart`, `drop:`,
  `ondrop`, `'drop'`, `"drop"`, `data-col`, `call(`, nor `.folder`.
- `test_board_graph_arrows.py` l.150-170: no `order:` in `batch-prs.css` (put it in `batch.css`);
  after `@media (max-width: 760px)` in `batch.css`, no `.gcol` before the `/* the Kanban tab` comment;
  `batch.js` keeps `let opened = false;` and exactly one `scrollIntoView`;
  `.batch .gscroll` keeps `overflow-x: hidden`, the Gantt's keeps `overflow-x: auto`.
- `test_board_timeline_web.py`: every `'batch.tl_*'` literal in both `-batch` files.

## Measured on the base (demo, headless Chromium)

| Window | main client/scroll h | box client/scroll w: kanban, timeline, gantt |
| --- | --- | --- |
| 1400x860 | 860 / 1490, 970, 998 | 688/688, 686/1928, 686/686 |
| 800x800 | | 488/624, -, 486/640 |
| 761x800 | | 449/624, -, 447/640 |
| 375x812 | 739 / - | 351/926, 349/1928, 349/620 |

Input: Shift+wheel already scrolls sideways natively (event: `deltaY` with `shiftKey`); a bare wheel
does not; `deltaX` does; Ctrl+wheel is not cancelled (`defaultPrevented` false); a touch swipe on the
Timeline box already works (600 to 777).

## Risks

- Shift+wheel scrolls twice unless the module calls `preventDefault`. Convert only when `deltaY` is set
  and `deltaX` is not (macOS already sends `deltaX`); handle `deltaMode` lines.
- The spec's examples are not exact: the Gantt overflows at zoom 1 on a phone and near 761-800px (the
  400px floor); the Kanban overflows above 761px when its box is under 624px. Measuring
  `scrollWidth > clientWidth` handles both. Keep today's floor at zoom 1; assert hidden buttons at 1400
  only.
- Heights: the open PR panel (528 to 603px) is taller than the room left on a phone or a short window,
  so it needs a maximum height and its own scroll; the box starts at 374-393px on 761-800px widths, so
  give it a minimum height.
- "One line" above the box: `batch.tl_hint` is about 230 characters and wraps on a phone. A read-out
  that wraps on hover moves the box under the pointer: keep one line, ellipsis.
- Timeline low zoom: quarter-hour ticks overlap (thin them as the Gantt does); the fit zoom must leave
  out the fixed `PAD`, `AIR` and folds and have a positive floor (folds alone can exceed a phone box);
  measure the box in `after()`; text fitting and pips change with the zoom.
- The box now scrolls vertically too: the time axis scrolls away; `.tl-jump` sits over the bottom
  scroll bar.
- Kanban on a phone: `scroll-snap-type: x mandatory` snaps button and drag amounts; turn it off while
  dragging and check that start places are snap points.
- A live repaint during a drag replaces the box (pointer capture is lost).
- The drag background must exclude `.blk`, `[data-open]`, cards, buttons and links.
- Not checked: whether an already sized Gantt SVG keeps `scrollWidth` wide after a zoom out or a resize.

## Questions for the user

None.

## Evidence plan

Kind: a visible change of the web client. Rules: `.agents/guidelines/screenshots.guidelines.md`
(before = the tip of the base branch, after = head, captions with 7-character SHAs, PR Deliverables,
fictional demo data only, no username or home path in an image).

1. Screenshots at laptop size: `just docs-screenshots-pr <out> <checkout> batch,batch-timeline,batch-gantt`.
2. Phone size: that script's `tab()` step skips the phone and its `batch` view opens the Graph there, so
   a short Playwright script in the work folder takes the three views at 375x812, plus 1000px with the PR
   panel closed and open.
3. Browser check: a Playwright script in the work folder on the probes' harness, its log on base and
   head (the spec's list). On the base these must fail: heights, buttons, drag, arrows on the box,
   Ctrl+wheel cancelled. These already pass there, so they only guard regressions: touch swipe, `deltaX`,
   bare wheel, Shift+wheel (assert `defaultPrevented` true and exactly one step). Drive touch with CDP
   `Input.dispatchTouchEvent` (`Input.synthesizeScrollGesture` does nothing in headless).
4. The new shipped-files test, and `just check-changed
   chantier/batch-35/cr-620-notifications-a-live-recent-activity-car`.

Cannot be shown: a real trackpad pinch, Safari's `gesture*` path, a real finger on a phone (the owner's
failing swipe was not reproduced; emulated only), macOS Shift+wheel and Firefox's line deltas.
