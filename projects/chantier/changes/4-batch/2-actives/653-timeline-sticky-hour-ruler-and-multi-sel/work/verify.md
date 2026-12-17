# CR-653 verify
Head: 14874272c4d9162e7c1603f2e6b362af49a29403
Judged SHA: 14874272 for the claims marked 14874272; the rest `carried from 8478b20: the interdiff 8478b203..14874272 touches only press() in batch-timeline.js, its tests and docs/chantier-web/batch-timeline-pc.png`. Before SHA for images: da98f242.

Method: board started from the head on a copy of the fictional demo (docs/demo, shop-api batch-03, fixed clock), not on the live batch-36 surface; driven by Playwright Chromium (1400x860 and 375 phone touch). Scripts: work/scratch/drive/t1..t17.py, lib.py, serve_demo.py. Firefox, WebKit not installed.

## CI and gate (cited, not run)
- 14874272: `gh pr checks 688 -R gsemet/chantier`: all 8 jobs pass (5 just check, 2 eval-dry-run, scenario ubuntu); PR head = 14874272c4d9162e7c1603f2e6b362af49a29403.
- 14874272: Driver note `before first push at 14874272: just check-changed <base>: pass (4797 passed)`.
- 14874272: long gate scenario local, log 20261217-062123.log, `result: pass at 14874272c4d9162e7c1603f2e6b362af49a29403` (via handoff).

## PASS (run in browser; carried from 8478b20 unless marked)
- Band sticky: after scroll to bottom its top equals box top; height 124 with one slot line (data-vars {"--h":"124px"}); ticks and now line aligned with canvas at default, panned, max and min zoom; lead head stays at left edge (4px by design).
- Closed batch: band 30 high, no lead, no slots; old closed batch single bar selectable, opens nothing, hint tl_hint_closed; closed batch with times: 2 selections give 2 tints.
- Selection: click, replace, toggle off, Ctrl/Meta+click add/remove, plain click on one of two replaces, two runs of one lane distinct, background click clears (mouse and phone tap on clear canvas), Esc clears, plain Enter selects; read-out stays; hover lights nothing more under a selection; survives leave, zoom, scroll, live redraw (DOM replaced).
- Look: outline solid 2px lane colour; tint opacity 0.2, 30px, spans start to end line, open run ends at now line; curves lit 1 / dimmed 0.18.
- Drag: from block and from lane head pans both axes, selects nothing, keeps selection; <5px is a click; cursors pointer/grab/pointer; Gantt head drag refused; Kanban same as base.
- Heads and Escape: head click opens CR panel, keeps selection; first Esc closes panel and keeps selection, next Esc clears; slot box click keeps selection.
- Arrow-key focus never leaves a block under the band. Hint text (EN) contains the new click text.
- Phone: band stays on top after swipe, tap selects, vertical swipe native as on base.

## Ctrl/Cmd+Enter (the one failed item at 8478b203), now PASS at 14874272
Board from the head on the fictional demo (serve_demo.py), Playwright Chromium, real keyboard events (scratch/drive/t20.py, t21.py, t2.py):
- plain Enter on a focused block selects its run; exactly 1 click event (no double).
- Control+Enter on a focused block of another run adds it (2 selected); no click event fired (so no double toggle); Control+Enter again removes it.
- Meta+Enter adds, again removes.
- Raw CDP keyDown (Windows-style text LF with ctrl, text CR with ctrl, Meta with no text): each toggles once (keydown+keyup only, no click).
- Plain Enter on another run replaces the selection; Space on a block replaces, 1 click (unchanged); Ctrl+Space adds via the native click.
- Arrow-key focus (right/left within a lane, down to head, up back): focus stays on blocks/heads not hidden under the band (t2 arrow checks PASS); after arrows, Ctrl+Enter on the focused block toggles its run (t21: selection went from [A] to [] on A).
- Unit test web_timeline_render.mjs only calls press(); the browser proof above is the real one.

## Spot-check at 14874272 (t1, t2, t5, t6, t23)
- Band sticky after scroll to bottom (bandTop 1 = box top + border), ticks aligned at default/pan/max/min zoom; all t2 selection and look checks PASS (click, replace, Ctrl/Meta add, background clear, Esc, tint, lit/dim, hover, survives leave/zoom/scroll).
- Drag from block and lane head pans both axes, selects nothing, keeps selection; <5px click; 8px drag (t5 all PASS).
- Live redraw (DOM replaced 3 times): selection identical (t6 PASS).
- Escape order: panel open, first Esc closes it (panel loses class `open`, element stays, selection kept), second Esc clears (t22; t6's `.panel` count check is a stale selector, not a fault).
- t1 "lead's name at left edge" FAIL (285 vs 280): 5 px against a 1+-3 tolerance in my script; carried design offset 4px noted at 8478b203; not a change since (the interdiff does not touch it).
- 0 and 2 slot-line bands in the browser (t23, board data patched in the page by JSON.parse override so slots.project=[] / slots.surface copy): 0 lines -> band 82 px, 1 -> 124, 2 -> 166 (data-vars --h matches); band top 1 after scroll to bottom in all three; two runs selected (Enter + Ctrl+Enter) give 2 tints of 30 px. Image of 2 lines opened: no username or home folder.

## UNVERIFIED / gaps
- Firefox, WebKit/Safari: UNVERIFIED, not installed (launch refused: Executable doesn't exist). Ctrl/Cmd+Enter proven in Chromium only.
- Real batch-36 board: UNVERIFIED. The live board (pid 39508, main checkout code) lacks this head and a second board would write board.json in the live git folder; the demo board was used.
- docs/chantier-web/batch-timeline-pc.png: retaken in 14874272; opened once: Timeline of demo shop-api batch-03, hours and Project slots band on top, made-up demo data; no username, no home folder (only a sync pill 'synced'). PASS.
- FR strings not viewed. Phone vertical scroll with the band stuck: box fits at 812, only touch-swipe at 560 was driven, not imaged.
- Wording: none noted.

## Images (verifier/evidence/, see before-after.md)
Each opened once; no username or home folder in any. After-two-selected is the retake from a fresh board (sync pill "synced").

## Left over
Detached base worktree .../scratchpad/base653 (da98f242, with .venv) from the first pass, still there. This pass's demo board (127.0.0.1:60539) stopped via stop.txt, port silent (only TIME_WAIT). No other background task.
