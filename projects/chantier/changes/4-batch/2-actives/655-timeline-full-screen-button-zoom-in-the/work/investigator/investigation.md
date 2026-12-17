# CR-655 investigation

Smallest change: a `fullPage` flag in the store drives one CSS rule on the active frame (fixed, inset 0, z-index 8, `--panel`); `panControls()` writes the two buttons; a `z` key in the router, written by `replaceState` from each zoom module; the Gantt's `arrow()` also draws a dot, plus an HTML pill placed by JS through custom properties.
Questions for the user: none (spec questions 1-4 have proposals; the CoS decides, see "Questions").
Risks:
- Browser full screen on the frame hides the file panel, the tooltips and anything outside it (only descendants render): call it on `document.documentElement`.
- The Batch graph's frame is `.gview` (bar outside `.gframe`), not `.gframe`.
- No view redraws when its box resizes (Timeline/Gantt listen to `window resize` only): fire a resize or `sync` after a toggle.
- `z=` must reach the view's zoom before its first paint, and the Timeline's `least()` needs the box.
open: none

## Files and entry points (all under `clients/web/`)

- `js/ui/pan.js`: `panControls()` builds the one `.vctl` group; `button()` gives the `tag off` style; `bindPan` has the delegated clicks (`presses`), the window `resize` and the `sync`. Add `data-fullpage` and `data-browserfs` buttons here, with `aria-pressed`, label and title; two new i18n keys per button in `js/i18n/en-batch.js` and `fr-batch.js` (four labels, plus one for the pill's title).
- The frames: `batch-timeline.js` `.vframe.tl`, `batch-gantt.js` `.vframe.gt-frame`, `batch-kanban.js` `.vframe.kanban`, `batch-graph-view.js` `.gview` (its `.vbar` is a sibling of `.gframe`, so `.gframe` alone would drop the bar). Both graph pages use `graphView()`.
- State: add `fullPage: false` to `js/core/store.js` (data block); `reset` in `router.js` need not clear it, but `apply()` must set `fullPage: false` on a change of tab, view, project or batch. Putting the state in the store (not the DOM) survives the 5 s redraws that replace the frame.
- CSS: a rule keyed on the store flag. `main.js` `draw()` sets a `data-fullpage` attribute on `.app` or `body`. Rule: `[data-fullpage] .vframe, [data-fullpage] .gview { position: fixed; inset: 0; z-index: 8; height: 100dvh; background: var(--panel) }`. Z order: sidebar and `.head` 5, `.bnav` 6, backdrop 9, panel 10, so 8 clears the shell and stays under the panel. On the narrow touch screen `.batch.fill .vframe` has `height: 100dvh` and `calc(100dvh - var(--bar-height))` at 1000px or less (`css/views/batch-views.css` lines 210 and 285): override these in the full-page rule. The `leave` bar needs `hidden` in full page (`leaveBar()` is drawn from `narrowTouch()`: check `fullPage` there). Check `.main`/`.app` for no transform or contain (none found in `shell.css`), or the fixed frame would be trapped.
- Escape: `closeInnermost()` in `js/main.js`; add `else if (fullPage) update({ fullPage: false })` after `helpTopic` and before `hasPicked()` (or after it, per question 2). The browser's own Escape leaves browser full screen first, and `fullscreenchange` then returns to the full page.
- Browser full screen: a `document` `fullscreenchange` listener in `ui/pan.js` (or `main.js`) keeps one `fullscreen` flag; the button is hidden when `!document.fullscreenEnabled`. A refused `requestFullscreen()` is caught with no message. Leaving the full page while in browser full screen also calls `document.exitFullscreen()`.
- Router (`js/core/router.js`): `resolve()` reads `z` (raw string, only for `view==='batch'` tabs timeline, gantt, kanban, graph, and for `view==='batches'`/All projects graph); `askedKeys` is the model. `href()` writes `z` from `place.zoom`. Add `zoom` to the store (as `zoomAsked`) and to `go()`; `tabOf`-style helper: a change of tab, view, project or batch gives `zoom: null`. A new export `setZoom(text)` does `history.replaceState(history.state, '', href({...current place, zoom}))` and sets `here`, so Back's `guard` still works (`here` is compared on a refused leave).
- Zoom modules each read the asked zoom once, then keep their own: `batch-timeline-zoom.js` (`zoom` var, `least()` clamp when the box is laid out), `batch-gantt.js` (`zoom` var, 1..4), `batch-kanban-zoom.js` (`kanbanZoom()` reads `pref`; `kept()`), `batch-graph-state.js` `wanted()` (`pref` or `v.wide`; `reset()` empties `v` at each mount, so `z` must be applied after `reset()` in `bindGraphView` and `graphView` markup). Each `by()` ends by calling `setZoom` with the default test: Timeline 1, Gantt 1, Kanban 1 (stored as 50..150 percent in the address, 100 default), graph `FIRST[mode]` (400 or 720).
- Arrows: `arrow()` in `batch-gantt.js`: add `<circle class="gt-dot" cx=x cy=ys.get(from) r=3>` inside the arrow's group, so `relight()` in `batch-graph.js` (it matches paths by `data-from`/`data-to`: check it dims a `<g>` or the circle too). The pill is an HTML `<span class="tag cr gt-pill" title=...>` in `.gt-area` (an SVG `foreignObject` would be needlessly fragile), absolutely positioned by `--pill-x` and `--pill-y` set with `setVars`, recomputed in `after()` and on `scroll` (`keepTip`'s capture listener is the model). Pill y = the origin's y, clamped to the box's visible span (`scrollTop + axis` to `scrollTop + clientHeight`) and to the arrow's own span. It hides when the arrow's x is under `.gt-labels` or beyond the box. Number goes through `whole()`.

## Risks (values derived from what changes)

- `.batch.fill .vframe` heights: found by searching `100dvh` in `css/views/batch-views.css` (2 places) and `calc(100dvh - var(--bar-height))`: the full-page rule must win over both, in the media query too.
- `z=` is the same string for four zoom shapes: Timeline factor (`0.01..4`), Gantt `1..4`, Kanban percent `50..150` (the store keeps `0.5..1.5`: pick one unit and say it; the spec says percentage), graph step must be one of `WIDTHS[mode]` (a number not in the list is out of range: snap to the nearest step; `ladderOf` caps a single graph at the box width).
- Kanban/graph: an address `z=` wins for this load only (proposal 1) means `kanbanZoom()` needs a one-shot override that a hand change turns into `keep()`. Without it, `z=` would silently overwrite the device preference.
- `history.replaceState` on every wheel tick: the wheel gives many calls; throttle by writing only when the value changed (the Timeline's `nextZoom` already returns equal values at the ends). Safari throttles replaceState (100 per 30 s): write on a frame.
- `go()` pushes the state with `href(next)`: `z` must not leak from a previous place (`tabOf` pattern), or Back through a tab change keeps the old zoom.
- Escape order with the file panel: `.panel` is z 10 over the full page (8): fine. `confirmLeave` path unchanged.
- Fullscreen on the frame: see head block. On an iPhone `fullscreenEnabled` is false: the button is absent but the full page works.
- Test constraints: `tests/test_board_design.py` (tokens only: a raw `z-index: 8` is the pattern the existing sheets use, so no token needed; verify), `test_board_pan_web.py` (it reads `panControls` and wide views' markup: adding buttons to every view changes its counts), `test_board_gantt_web.py` (slices `arrow(` to `drawn(`).

## Questions only the user can answer

None. The four questions of the spec are for the CoS; my reading of each: (1) address wins for the load, a hand change writes both; (2) innermost first: Escape clears picked runs, then leaves the full page (this is the reverse of `closeInnermost()`'s current "picked runs last", so the full page goes after `hasPicked()`; the spec's "after the help topic" is compatible with either); (3) the Gantt, confirmed: the Timeline's `batch-timeline-lanes.js` draws curves, no dependency arrow; (4) not in the address, as the spec's out-of-scope says.

## Evidence plan

Kind: visible UI change plus address and state logic.
- Before and after: Gantt with dependency arrows on the demo (`docs/demo/`), desktop 1400x860, scrolled so one origin is off screen; a full-page Timeline on desktop and at 375x812. Technique: `.agents/guidelines/screenshots.guidelines.md` (Playwright on the demo, no username or home folder in the image; floor rule 8).
- Probes: node probe of `router.js` (`resolve`/`href` for `z`, clamp, non-number, tab change), like `tests/web_*.mjs` and a `tests/test_web_*.py` wrapper; node probe of the Gantt's drawing (dots at origin y, pill with number, pill clamp when scrolled); `fullscreen` API stubbed in a probe.
- Real browser: reload and shared link keep the zoom; Back after three zoom steps leaves the page; Escape order with the panel open over the full page; real browser full screen (desktop only).
- Cannot be shown: iPhone Safari's missing full screen and Safari gestures (no device); a screenshot cannot show the full screen (the browser's own chrome).
