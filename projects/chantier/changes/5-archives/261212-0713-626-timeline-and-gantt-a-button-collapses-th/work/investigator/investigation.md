# CR-626 investigation (web client only, root = `skills/chantier/scripts/cli/src/chantier/clients/web/`)

## Files and entry points
- State: new `js/ui/cr-column.js` (or in `js/ui/pan.js` next to `panControls`): `columnCollapsed()` reads
  `pref('crColumn')` in try/catch (`marks.js` pattern; `pref`/`setPref` already prefix `chantier.`, so the key is
  `crColumn`, stored as `chantier.crColumn`), else `matchMedia('(max-width: 760px)').matches`;
  `toggleColumn()` writes (try/catch; keep a module variable so a throwing storage still holds for the page's life) then
  `update({})`. Button helper `columnButton()` in the same module, `tag off` style, `aria-pressed`, label/title.
- Button placement: `panControls()` (`js/ui/pan.js`) is called by Kanban too, so add an option
  (`panControls({ zoom: true, column: true })`) and render the button only for Timeline and Gantt. A click handler
  can be a `delegate(root, 'click', '[data-column]')` in each view's `mount` (or in `bindPan`, guarded by the
  attribute). Redraw is `update({})`; the Gantt already redraws SVG in `after()`.
- Gantt: `js/views/batch-gantt.js` `row(c)` and `render()`; `css/views/batch-gantt.css` has the column in two places
  (240px grid + width formula; 220px again in `@media (width <= 700px)`). Collapse = a class on `.gt`
  (`gt-slim`) setting a `--col` var, replacing the three `240px/220px` literals with `var(--col)`; row drops badge,
  pr, name. Test `test_a_row_is_two_lines_and_no_card` and `test_in_a_narrow_row...` read the open row; keep them true.
- Gantt tooltip: `js/views/batch-gantt-tip.js` is keyed by `data-part` and `show()` hides when the part is under
  the sticky `.gt-labels` (`to <= from`), so a head part needs its own branch (place beside the head: right of it,
  clamped in box/window). `forget()` is called in `drawn()` on every redraw, so the head tips must be `say`d in the
  same pass (or a separate map).
- Timeline: `js/views/batch-timeline-lanes.js` `head()`; `js/views/batch-timeline.js` `leadHead()`. Collapsed: no
  `.nm`, no badge, no `.sub`. `HEAD_MAX` (380) used in `head()` for the set-back (`scale.width - HEAD_MAX - 4`):
  pass the collapsed width (square + chip, about 90px; measure with `measure()` or a constant) when collapsed. CSS:
  `.lhead` has `max-width: min(380px, calc(100vw - 60px))` in `css/views/batch-timeline.css`. Also search `380` /
  `HEAD_MAX` for other users (`model/timeline.js` scale padding, `batch-timeline-zoom.js`) before changing.
- Timeline tooltip: none exists. Share the Gantt one: move the generic part of `batch-gantt-tip.js` (element, clamp,
  place, hide, outside-press) into a shared module taking a box selector, or add a `.gt-tip` element to the timeline
  frame and call the same `show` with a different box. CSS `.gt-tip` is under `.batch`, scoped to `.gt-frame`
  (`position: relative`): the timeline frame needs the same positioning context (`.vframe.tl`).
- Two-tap rule: the folder opens through `bindOpen(root)` in `js/views/batch.js` (delegate on `click`, `[data-open]`),
  which is bound on the page root, an ancestor of the view. Intercept with a capture-phase `click` listener on the
  view root, as `bindPrLinks` does in the Gantt: if `event.pointerType === 'touch'` (click is a PointerEvent in
  Chromium/WebKit; verify in the browser) and the column is collapsed and the target is in a head
  (`.gt-row[data-open]`, `.lhead[data-open]`): `stopPropagation()`, and either show tip (first tap or a different CR)
  or fall through (second tap on the shown CR). Module state `tapped` = the CR whose tip is shown by a tap. Enter /
  Space go through `keydown`, never `click`, so keyboard is unaffected. Mouse hover: `pointerover` with
  non-touch pointerType on a head (as `over` in the tip module). `lhead.plain` has no `data-open`: a tap shows the
  full name, opens nothing.
- Width default liveness (spec open Q1): `batch.js` redraws on a `(max-width: 1100px)` media change only, not 760.
  To follow the window live add a `matchMedia('(max-width: 760px)')` change listener in the column module's
  mount (or in each view's `mount`) calling `update({})`; otherwise it is read at each draw only. Needs the CoS
  answer, but "each draw" plus the listener is cheap.
- Scroll kept: the Gantt `.gscroll` and Timeline `.tl-scroll` boxes are keyed (`data-key`) so a redraw keeps
  scroll; the Timeline's `lastBox` stops a jump to "now". Check in the browser that a column width change does not
  move the Timeline's view.
- i18n: add to `js/i18n/en-batch.js` and `fr-batch.js`: collapse label, expand label (two keys, or one pair);
  existing tests list required words per language.
- DESIGN.md: sections "The Batch Timeline" (l.428), "The Batch Gantt" (466), "The Batch views: height, navigation
  and zoom" (491); also "The Batch page on a phone" (532) probably mentions these views: check it stays true.
- Tests: add to `tests/test_board_gantt_web.py`, `test_board_timeline_web.py`, `test_board_pan_web.py` style, a few
  parametrized checks as spec section 7.

## Smallest change
One shared column module (state, button, tap rule), a `collapsed` flag passed into `row()`/`head()`/`leadHead()`, CSS
var for the Gantt column, one tooltip module shared by the two views, i18n pair, DESIGN.md, tests.

## Risks
- Old values: `240px`, `220px` (Gantt CSS, 3 places), `HEAD_MAX`/`380` (lanes + CSS `max-width`), `760px`
  (`store.js`, `tokens.css --phone-max`; a media query cannot use the var, so the literal is repeated as in store.js).
- Timeline heads are `pointer-events: none` on `.hrow`, `auto` on `.lhead`: tooltip hover/taps must target `.lhead`.
- `document` `pointerdown` close handler must not close the tip on the same tap that opens it (the Gantt's `away`
  ignores presses on a `[data-part]`; give heads the same exemption).
- A redraw (live data) must keep the shown tooltip (Gantt `keepTip`); the Timeline needs the equivalent.
- Gantt row heights change when collapsed (one line): bars are drawn from measured rows in `after()`, so redraw
  after the class change is enough, but the SVG must be redrawn after layout (it is, `after`).
- Kanban shares `panControls`: the button must not show there.

## Questions only the user can answer
None blocking. The three open questions of the spec are the CoS's; my recommendations: Q1 live (listener at 760),
Q2 kept choice wins at every width, Q3 drop the PR link when collapsed (spec as written).

## Evidence plan
UI change. Before/after screenshots of `batch-timeline` and `batch-gantt`, phone and laptop, with
`just docs-screenshots-pr <out> <checkout> batch-timeline,batch-gantt` (`.agents/guidelines/screenshots.guidelines.md`
rules). Verifier: Chromium touch emulation at 375x812 and 1400x860 on `docs/demo/` as the spec's Evidence lists.
Tests (few, parametrized) prove words, key, breakpoint and DESIGN text. Cannot be shown: a real phone (the PR says
"not tried on a real phone"); a throwing `localStorage` only by a test or an emulated private window.
