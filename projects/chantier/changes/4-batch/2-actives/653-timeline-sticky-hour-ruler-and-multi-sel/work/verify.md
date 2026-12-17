# CR-653 verify
Head: 8478b203d582204e8e59bd78913b531eede04c1c
Judged SHA for every claim below: 8478b203 (worktree head). Before SHA for images: da98f242.

Method: board started from the head on a copy of the fictional demo (docs/demo, shop-api batch-03, fixed clock), not on the live batch-36 surface; driven by Playwright Chromium (1400x860 and 375 phone touch). Scripts: work/scratch/drive/t1..t17.py, lib.py, serve_demo.py. Firefox, WebKit not installed.

## CI and gate (cited, not run)
- `gh pr checks 688` at the head: all 8 jobs pass (ubuntu re-run once for a port flake).
- Driver note: just check-changed <base> pass (4797 passed) at 8478b20.
- Long gate scenario local (Windows), log 20261217-050726.log: "result: pass at 8478b203d582204e8e59bd78913b531eede04c1c".

## PASS (run in browser)
- Band sticky: after scroll to bottom its top equals box top; height 124 with one slot line (data-vars {"--h":"124px"}); ticks and now line aligned with canvas at default, panned, max and min zoom; lead head stays at left edge (4px by design).
- Closed batch: band 30 high, no lead, no slots; old closed batch single bar selectable, opens nothing, hint tl_hint_closed; closed batch with times: 2 selections give 2 tints.
- Selection: click, replace, toggle off, Ctrl/Meta+click add/remove, plain click on one of two replaces, two runs of one lane distinct, background click clears (mouse and phone tap on clear canvas), Esc clears, plain Enter selects; read-out stays; hover lights nothing more under a selection; survives leave, zoom, scroll, live redraw (DOM replaced).
- Look: outline solid 2px lane colour; tint opacity 0.2, 30px, spans start to end line, open run ends at now line; curves lit 1 / dimmed 0.18.
- Drag: from block and from lane head pans both axes, selects nothing, keeps selection; <5px is a click; cursors pointer/grab/pointer; Gantt head drag refused; Kanban same as base.
- Heads and Escape: head click opens CR panel, keeps selection; first Esc closes panel and keeps selection, next Esc clears; slot box click keeps selection.
- Arrow-key focus never leaves a block under the band. Hint text (EN) contains the new click text.
- Phone: band stays on top after swipe, tap selects, vertical swipe native as on base.

## FAILED
- Ctrl+Enter or Cmd+Enter on a focused block = Ctrl/Cmd+click (spec section 2 table; Evidence "Ctrl+Enter and the arrow keys"). No keydown handler exists; the code relies on the native button click. In Chromium Ctrl+Enter fires keydown/keyup only (Playwright), or a keypress with charCode 10 and no click (CDP, Windows text "\n"); Meta+Enter fires no keypress and no click. Plain Enter works. Probes: scratch/drive/t3.py, t4.py. The unit test only calls pick({ctrlKey:true}) so it does not catch this.

## UNVERIFIED / gaps
- Firefox, WebKit/Safari: not installed.
- Band at 0 slot lines (82px) and 2 lines (166px) in a browser: only the CI unit test web_timeline_render.mjs covers them.
- Real batch-36 board: not run; demo used.
- docs/chantier-web/batch-timeline-pc.png not retaken by the Coder (r1 note); listed as a gap.
- FR strings not viewed. Phone vertical scroll with the band stuck: box fits at 812, only touch-swipe at 560 was driven, not imaged.
- Wording: none noted.

## Images (verifier/evidence/, see before-after.md)
Each opened once; no username or home folder in any. After-two-selected is the retake from a fresh board (sync pill "synced").

## Left over
Detached base worktree .../scratchpad/base653 (da98f242, with .venv). Both boards stopped (ports 56962, 62913 silent).
