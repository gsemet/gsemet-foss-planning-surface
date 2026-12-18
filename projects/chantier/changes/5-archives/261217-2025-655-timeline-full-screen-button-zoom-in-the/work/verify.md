# Verify CR-655: VERIFIED
Head: fd3abc200147c71d56ee6d6f46c36e820947babe
Result: VERIFIED. Claim 5 now holds (pills spread, none overlapping, none on a label, none under the CR column); claims 1 and 4 smoke-re-run at this head, 2, 3, 6 carried from f6e2f36 (the delta touches none of them).
UNVERIFIED (not the CR's, not mine): the forge's check list at fd3abc2 was all pending when read; long gate `scenario` (Windows) has no pass at this head (the Driver's).
open: none for the claims; CI and the long gate to read by the Driver.
Notes: PR body screenshots not judged (full pass only). Browser full screen on the document element: accepted (carried).
Tool: Playwright Chromium (uv scripts, verifier/*.py) against the demo copy served by the checkout's own board; clock fixed for screenshots; board stopped by each script, no process left.
Wording: none.

## Smoke at fd3abc2 (claims 1 and 4)
- Claim 1: `uv run --script verifier/fp.py <worktree>` (verifier/fp-fd3abc2.out): Timeline and Gantt, 1400x860 and 375x812: button `aria-pressed` false -> true, label "Back to the page", frame rect = window ([0,0,1400,860] and [0,0,375,812]), sidebar and breadcrumbs "covered" at 1400 while on; Escape and the second press -> `fp` false, "VISIBLE" again. Kanban, Graph, Batches also run: same.
- Claim 4: `uv run --script verifier/misc.py <worktree>` (verifier/misc-fd3abc2.out): reload keeps `z=3.375` (scrollWidth 6336), z clamps as at f6e2f36 (gantt 99 -> 4, timeline 99 -> 4, kanban 400 -> 150, graph 9999 -> 960), no z for default.
- Claims 2, 3, 6: carried from f6e2f36: the interdiff touches only the pills' placement, DESIGN.md and the probe test.

## Claim 1: full page, each view, 1400x860 and 375x812 — PASS (f6e2f36, smoke at fd3abc2)
Command: `uv run --script verifier/fp.py <worktree>` (output verifier/fp.out). Per view: zoom in once, scroll the box, click `[data-fullpage]`, probe, Escape, probe, click twice, probe.
- Desktop and phone, Timeline, Gantt, Kanban, Batch Graph, Batches page: button present (`vctl-fullpage`, last in group, `aria-pressed` false -> true, label "Show the view on the whole page" -> "Back to the page", title the same); frame rect [0,0,W,H] = window (1400x860 and 375x812); `elementFromPoint` at the centre of the sidebar, breadcrumb bar, head, bottom bar, phone bar = inside the frame ("covered") while on; all back "VISIBLE" after Escape and after the second button press. At 375 `bnav` and `phonebar` covered while on.
- Zoom unchanged: URL `z=` identical before/after (timeline 1.5, gantt 1.5, kanban 150, batches 540, graph default).
- Scroll place: horizontal kept (Timeline and Gantt sl 120 -> 120 -> 120). Where the box has no room to scroll in the larger frame the browser clamps it (Timeline vertical 20->0, Kanban sl 120->0 because the content fits). Graph and Batches vertical scroll moves (graph 20 -> 131 -> 279) the same way a plain window resize moves it on the base: base at dfcd170 with a 100px resize gave 20 -> 229 -> 279 (verifier/fp2-base-resize.out vs fp2-after.out). So "takes the new size the way a resize does today" holds; judged not a fault.
- Phone Graph also gets the button (the spec's phone-graph exclusion is about out of scope, not a refusal).
- Phone: the thin "back to the top" bar is absent in the full page (timeline-fullpage-375x812-f6e2f36.png).

## Claim 2: Escape order — PASS at f6e2f36
`uv run --script verifier/esc.py <worktree>` (verifier/esc.out). Gantt and Timeline, full page, click a CR (opens the file panel; `.pbody` above the frame, hit test true): Escape 1 -> `{panel:false, fp:true}`; Escape 2 -> `{panel:false, fp:false}`. Timeline's picked runs not exercised (Q2 decided: innermost first, code has `hasPicked()` before `fullPage` in `closeInnermost`).
History Back inside the full page leaves it (`fp` false).

## Claim 3: browser full screen — PASS at f6e2f36
Same run. Normal page: only the full-page button. Full page: second button "Browser full screen" (`aria-pressed` false). Click: `document.fullscreenElement` = HTML, button "Leave browser full screen" pressed; click again: left, `fp` still true; `document.exitFullscreen()` (what the browser's Escape does): `fp` true, button back to "Browser full screen". Leaving the full page while in browser full screen exits both. `fullscreenEnabled` stubbed false: no second button, full page works. `requestFullscreen` stubbed to reject: stays in full page, no page error, no console error. Node probe (verifier/node-probe.json, `node tests/web_zoom_address.mjs <web>`): buttons normal [fullpage], full [fullpage, browserfs], noApi [fullpage].
Deviation: request on `document.documentElement`, not the frame (see notes).

## Claim 4: the zoom in the address — PASS at f6e2f36
Node probe output verifier/node-probe.json: `read` gives z for timeline/gantt/kanban/graph/batches, null for cards, prs, `abc`, empty; `write` writes z only when given (gantt, batches), none for null, none on cards; `ranges` clamp (timeline 9->4, gantt 0.2->1 and 9->4, kanban 10->0.5, 400->1.5, graph nearest step); `calls` = replace, replace once (same address no second write), push without z after a tab change.
Browser (verifier/misc.py, misc.out): Timeline default no z; three zoom steps -> z 1.5, 2.25, 3.375 with `history.length` 4 -> 4 (replaceState); reload -> z 3.375, scrollWidth 6336 (default 1928); the copied address in a new tab -> z 3.375, scrollWidth 6336; Back leaves to `v=home` (not a zoom step). Loads: gantt z=99 -> 4, 0.1 -> default (no z), abc -> default; timeline 99 -> 4, 0.0001 -> 0.331 (box least), zzz -> default; kanban 10 -> 50, 400 -> 150, 70 -> 70; graph 1 -> 280, 9999 -> 960, 540; batches z=260 kept. Tab change gantt z=3 -> kanban -> no z, -> timeline no z. Ctrl+wheel x3 on the Gantt -> z=2.117 with no new entry. No console error or page error in the run.

## Claim 5: arrow origins — PASS at fd3abc2 (was FAIL at f6e2f36)
Command: `uv run --script verifier/gt2.py <worktree>` (verifier/gt2.out): on the demo's Gantt at 1400x600 and 1400x860, scrolled top, 120, 200 and bottom, for every shown `.gt-pill` it tests pill-vs-pill overlap, pill-vs-bar label (`.gt-t`, `.gt-now-t`) overlap, pill outside the box and pill left of the CR column's right edge.
Output: every one of the 8 scroll places: `pillPill: []`, `pillLabel: []`, `outsideBox: []`, `underColumn: []`. Pills shown 7 or 8 of 8 (the one hidden has its arrow x off screen at that place, as specified). Scrolled 120 at 1400x600: the six arrows into CR-148 and CR-144>CR-147 sit stacked at x=912, y 327, 344, 361, 396, 446, 496, in origin order, each 17px apart, no overlap (before the fix: six pills at one point, f6e2f36).
Pictures (opened once each): evidence/gantt-1400x600-scrolled-120-fd3abc2.png and the 3x crop gantt-scrolled-120-pills-crop3x-fd3abc2.png: CR-141, CR-142, CR-143 pills stacked and readable, CR-142's over its own hatched bar kept apart from CR-143's label; evidence/gantt-1400x600-scrolled-bottom-fd3abc2.png: CR-141, 142, 143, 144, 145, 146 stacked and readable; evidence/gantt-1400x860-fd3abc2.png (in view): pills beside the dots, none on a bar's label. Two of the stacked pills touch the hatched bars of their own CR (a bar's pattern, not a label); judged readable.
Interdiff read: only `batch-gantt-pills.js` (`spread`, with the labels as obstacles, in `place`), DESIGN.md and the probe test; the earlier pass's other parts of claim 5 (dots on the origin row's centre, pill title, pill at the box edge, hidden when x off screen) carried from f6e2f36 and re-observed by the positions above.

## Claim 6: rules kept — PASS (judged on the forge's list and the scoped audit)
- `gh pr checks 693` at f6e2f36: `just check (ubuntu-latest)` pass 15m21s, `(windows-latest, 1/2)` pass, `just scenario (ubuntu-latest)` pass 12m22s, `just eval-dry-run` ubuntu and Windows pass; macOS 1/2, 2/2 and windows 2/2 pending when read. `tests/test_board_design.py` runs inside `just check`; its result is the ubuntu job's.
- `uv run --script scripts/web_narrow_audit.py --widths 375,600,1100 --lang en --views batch-timeline,batch-gantt,batch-kanban,batch-graph,batches` at f6e2f36: "15 page and width pairs measured, 0 with a defect".
- `DESIGN.md` (diff read): "Arrow origins", "The zoom in the address", "The full page" paragraphs added, Zoom paragraph updated; router header line 6 lists `z=`.

## Claim 7: screenshots — captured, see before-after.md
Gantt before (dfcd170 base, a detached checkout of origin/main served separately, removed after) and after (f6e2f36), the after with an origin off screen (two scroll places); full-page Timeline at 1400x860 and 375x812; full-page Gantt at 375. Looks: no username or home folder in any image (demo data, `/home/demo` made-up paths). Full-page Timeline looks right: the frame alone, buttons at the top right, project slots band, no sidebar; phone: no bottom bar, no back-to-top bar.
The PR itself carries no screenshots yet.
