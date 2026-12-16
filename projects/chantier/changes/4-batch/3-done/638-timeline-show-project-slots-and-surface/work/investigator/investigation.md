# Investigation CR-638 (web client and docs only; server is CR-642)

Paths under `skills/chantier/scripts/cli/src/chantier/clients/web/` (W) unless noted.

## Files and entry points
- `W/js/views/batch-timeline.js`: `render` builds `canvas` = bands + `svgOf` + `axis` + `.lane.lead` (head, chips) + lanes. `height = AXIS + LEAD_H + n*LANE_H` (line ~145). `lead()` draws the rail at `RAIL_Y`; `svgOf` draws grid/now line from `AXIS`/`22` to `height`.
- `W/js/views/batch-timeline-lanes.js`: exports `AXIS=30, LEAD_H=52, LANE_H=62, RAIL_Y=AXIS+38`; `runParts` computes `yc = AXIS + LEAD_H + i*LANE_H + TRACK_Y` and `curves()` uses `RAIL_Y`. Also `pos`, `num`, `at`, `dur`, `measure` (reuse for the new module).
- `W/js/model/timeline.js` (182 l): `scaleOf(lanes, pauses, now, zoom)` -> `scale.x(ms)`, `xNow`, `width`, `bands` (folded pauses). Slot stretches go through `scale.x`; "before the first start" is not drawn: clip `from` to `Date.parse(lanes[0].runs[0].start)`.
- CSS: `W/css/views/batch-timeline.css` (header says "Never a state colour here": amend), `batch-timeline-blocks.css` (block tops are hard-coded px inside a 62px lane, so the lanes themselves need no change). Vertical layout is flow: `.axis` (30px) then `.lane.lead` (52px) then lanes (62px). So the slot rows are inserted in the flow between axis and lead, and JS offsets `RAIL_Y`, `yc`, `height` by `slotsH` (0 / 1 / 2 rows). Make `RAIL_Y` a function of the offset, or pass an `offset` in `ctx` (`curves(run, yc, ...)` reads `RAIL_Y` directly: change to a parameter). `svgOf` `y1="22"` of the now line and `AXIS` grid start stay.
- Sticky label: reuse `.lhead`'s `position: sticky; left: 4px` pattern (a flex row with a `.gap`, no, here just a sticky label span on its own row). Boxes absolute by `--x/--w` via `pos()`; z-index 2 like lanes; bands (z 0) and the SVG "now" line (z 1) already cross, check the box z-index does not hide the now line (spec: the pause bands and "now" cross the slot lines).
- New: `W/js/views/batch-timeline-slots.js`, `W/css/views/batch-timeline-slots.css` (+ `<link>` in `W/index.html` after line 35), i18n `W/js/i18n/en-batch.js` / `fr-batch.js` (after `tl_*` near line 122), `DESIGN.md` "The Batch Timeline" (line 484; also the "Never a state colour" bullet), `docs/web-board.md` line 46 (Timeline paragraph) + `docs/web-board/batch-timeline-pc.png`.
- Tokens (`W/css/tokens.css`): `--warn-ink #8a5208`, `--state-waits #d08a1f`, `--state-waits-tint #fbf0de` exists (mock's `#fbf1de` is close: use the token, no new one, unless the Verifier wants the exact tint). Grey idle text: `--ink2 #545862` / `--ink3 #868a94` (ink3 on a grey fill likely < 4.5:1: use `--ink2`); fills `--accent-tint`, `--accent-line`, `--accent`, `--panel`, `--line`. Check each pair at 4.5:1 with the test's `luminance`.
- Hover/read-out: `bind()` uses `.blk` delegates; the slot boxes need their own `mouseover`/`click` delegate on `.slot` that calls `say(root, title)`; they are not `data-nav`, so arrows ignore them (`$$('[data-nav]')`). `light()` untouched.
- Words test `tests/test_board_timeline_web.py::test_every_word_it_uses_is_in_both_languages` reads only the two existing JS files: extend it to the new module (spec item 4). `test_the_sheet_is_linked` gets the new sheet. Contrast tests follow `test_a_lane_ink_reads_on_its_tint`.
- Node render test: model on `tests/web_cost_shares_render.mjs` (stubs for `matchMedia`, `localStorage`, `document`, `window`; JSON fixtures on stdin; Python driver as `tests/test_cost_shares_web.py`, NODE lookup at ~line 128). Needs a text-measure stub: `measure` uses `document.createElement('canvas').getContext('2d')` and `getComputedStyle`: the stub must give `measureText(text).width` (e.g. 6 px a character) so "a box too narrow has no text" is testable. Render `slotLines`/legend only (not the whole `render`, which needs the store).

## Smallest change
One module exporting `slotsOf(tl.slots, scale, first)` -> `{rows, height, legend}`; `render` adds the rows after the axis, adds `height` to the canvas height, to `RAIL_Y` (as `rail`), to `yc`; the legend goes under `.tl-scroll` inside `.vbody`/`.vframe`. Each box: `used/total` text (`?` for null total), class idle / some / full / surface-cap (looks per the spec table); width never over the stretch (`Math.max(w - 2, ...)` like blocks, but no 4px minimum that exceeds the stretch); text fits by `measure`: figures+words, figures, none; keep the tooltip. In a box wider than the window the text stays in view: `position: sticky` on an inner span (`left: 4px` / label width), the same trick as `.lhead`. Missing `tl.slots` or `slots.project` -> nothing drawn, height 0.

## Risks
- The old height/offsets are derived from `AXIS`, `LEAD_H`, `RAIL_Y`: search found them only in `batch-timeline.js` and `batch-timeline-lanes.js` (none elsewhere in `js/`). CSS has `.lane.lead {height:52px}` and `.axis {height:30px}` (not derived from JS but must match).
- The SVG now line is `y1="22"`: fine.
- On this branch (base origin/main) `board/times.py` does not emit `slots` (grep: none): the page draws nothing from the real server until CR-642 is under it in the stack. The demo screenshots (`docs/demo/` served by `chantier serve`) therefore show the Project line only when CR-642's server is in the served checkout (stack: CR-642 below, or cherry-pick for the capture only). Before shot: base; after shot: needs the server part.
- `docs/demo/` data: the demo's Timeline events come from the demo's `batch` data; the demo's open `batch` has no `open` event slots, so its total may be `?` (null) unless the demo records it; check at capture time; do not change the committed demo for the two-line picture (temporary copy).
- Phone: the sticky labels and boxes are in the same scroll box; narrow audit must show no new defect.
- Caption of the two-line picture: Surface data prepared (spec Evidence 6).
- "never a state colour" sentence in `batch-timeline.css` header and DESIGN.md must be amended for the orange exception (spec).

## Questions only the user can answer
None. (The spec's three questions are the Chief of Staff's, not this CR's; `2/?` behaviour is client-side: render `?`.)

## Evidence plan
Kind: visible web change + a CLI-package change (so the long gate applies) + docs.
- Before/after screenshots by `.agents/guidelines/screenshots.guidelines.md`: `just docs-screenshots-pr <out> <checkout> batch-timeline` on the base worktree (before) and the PR worktree (after, with CR-642's server below it), laptop 1400x860 and phone 375x812 (the Timeline is a WIDE tab), clock fixed; captions carry the two 7-char SHAs; kept in `<work folder>/verifier/evidence/before-after.md`. Plus one two-line picture from a temporary, uncommitted copy of the demo data (prepared `surface`), caption says prepared. `docs/web-board/batch-timeline-pc.png` retaken via `just docs-screenshots` view `batch-timeline` and committed.
- Tests: Node render test (project-only vs two lines, `3/2`, `0/4`, `2/?`, narrow box, French), extended `test_board_timeline_web.py` (words, sheet link, 4.5:1 per look), `test_board_design.py` green; `just check-changed <base>`.
- Geometry in a browser on the demo (zero/one/two lines, widest/narrowest zoom, folded pause, scrolling): screenshots or a recorded list of checks; `scripts/web_narrow_audit.py` before vs after on the Timeline.
- Gates: PR `check` jobs, `scenario (ubuntu-latest)`, Windows `scenario` only if on top of its part of the stack.
- Cannot be shown: the Surface line with real data (no server gives it), real-batch `2/?` of batch-36 beyond a demo copy.
