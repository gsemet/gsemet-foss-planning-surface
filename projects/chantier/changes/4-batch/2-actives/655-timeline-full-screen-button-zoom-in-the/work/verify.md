# Verify CR-655: NOT VERIFIED
Head: f6e2f36ad3e1407982f8a1e280aacdade8f3d29e
Result: NOT VERIFIED. Evidence 1-4 and 6 hold; evidence 5 (arrow origins, off screen) fails; the Windows long gate is UNVERIFIED.
Failed: 5 Arrow origins, off screen: on the demo's scrolled Gantt the pills of arrows that share an x pile on one spot and cannot be read.
UNVERIFIED: long gate `scenario` locally (Windows) has no pass at this head (`handoff` shows the box unchecked); not run, the head will move; the pipeline's `just scenario (ubuntu-latest)` is pass at f6e2f36.
UNVERIFIED: macOS `just check` (2) and windows 2/2 were still pending when I read the list.
open: Failed 5 (pill collision); UNVERIFIED long gate Windows; UNVERIFIED pending CI jobs.
Notes: the PR body carries no screenshots yet (spec item 7); my images are in verifier/evidence/ with before-after.md. Not judged (full pass never judges the description).
Browser full screen is requested on the document element, not on the frame the spec wrote: accepted, the brief says it is on purpose and the PR states why.
Tool: Playwright Chromium (uv script, verifier/*.py) against the demo copy served by the checkout's own board (`docs_screenshots.py` helpers), clock fixed for screenshots only; board stopped by the script at each run, no process left.
Wording: none.

## Claim 1: full page, each view, 1400x860 and 375x812 — PASS at f6e2f36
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

## Claim 5: arrow origins — FAIL at f6e2f36
Command: `uv run --script verifier/gt.py <worktree> x` (gt.out), `hz.py` (hz.out), `shots.py`.
Pass parts: the demo's Gantt has 8 arrows and 8 `circle.ring` dots, each `cy` = the origin row's centre (e.g. CR-142>CR-143 cy=96, row CR-142 mid 96; CR-141 46.5 vs 47) and each arrow has a `.gt-pill` with the origin's number and title "CR-143 waits for CR-142". In view, pills sit beside the dot. Scrolled so the origin is above the box, the pill sits at the box's top edge (st=200: y=208 for the top-edge pills; at the bottom: y=325 at the bottom end for CR-144 etc.), inside the box. Horizontally: pills never under the CR column (labels right 521, shown pills L >= 569), hidden when the arrow's x is off screen (hz.out at zoom 4, sl 0..1338).
Failure: five arrows (from CR-141, 142, 143, 145, 146) enter CR-148 at the same x, and CR-144>CR-147 shares it. With their origins off screen all of them are stuck to the same point: at st=200, six pills at (391, 208); at the bottom, six at (391, 325) (gt.out). In the picture the numbers overprint ("CR-14" with a garbled last digit) and no origin can be read: evidence/gantt-1400x600-scrolled-120-f6e2f36.png, 5x crop gantt-scrolled-120-pills-overlap-crop5x-f6e2f36.png; evidence/gantt-1400x600-scrolled-bottom-f6e2f36.png. The evidence line asks that a scrolled Gantt on the demo shows each arrow's pill; the user's problem is to tell where each arrow comes from, and here it is not possible. Also the in-view pill for an arrow whose waiting CR is on the right edge lands on the open bar's own label of the same CR (CR-142 over CR-142 at x~913 in gantt-1400x860-f6e2f36.png), hard to tell apart.
The spec says nothing about two pills that meet; the fix is the Coder's (spread the stacked pills along the arrow or stack them in one pill).

## Claim 6: rules kept — PASS (judged on the forge's list and the scoped audit)
- `gh pr checks 693` at f6e2f36: `just check (ubuntu-latest)` pass 15m21s, `(windows-latest, 1/2)` pass, `just scenario (ubuntu-latest)` pass 12m22s, `just eval-dry-run` ubuntu and Windows pass; macOS 1/2, 2/2 and windows 2/2 pending when read. `tests/test_board_design.py` runs inside `just check`; its result is the ubuntu job's.
- `uv run --script scripts/web_narrow_audit.py --widths 375,600,1100 --lang en --views batch-timeline,batch-gantt,batch-kanban,batch-graph,batches` at f6e2f36: "15 page and width pairs measured, 0 with a defect".
- `DESIGN.md` (diff read): "Arrow origins", "The zoom in the address", "The full page" paragraphs added, Zoom paragraph updated; router header line 6 lists `z=`.

## Claim 7: screenshots — captured, see before-after.md
Gantt before (dfcd170 base, a detached checkout of origin/main served separately, removed after) and after (f6e2f36), the after with an origin off screen (two scroll places); full-page Timeline at 1400x860 and 375x812; full-page Gantt at 375. Looks: no username or home folder in any image (demo data, `/home/demo` made-up paths). Full-page Timeline looks right: the frame alone, buttons at the top right, project slots band, no sidebar; phone: no bottom bar, no back-to-top bar.
The PR itself carries no screenshots yet.
