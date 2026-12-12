Head: 622ae603e6dcc798901b3be4b2fbfb20841c0103

# CR-627 verification at 622ae603 (PR 653)

Probe: `work/scratch/probe627.py` (Playwright Chromium on the demo copy of each checkout, board started and stopped by the script;
touch through CDP `Input.dispatchTouchEvent`), logs `work/scratch/probe627-*.log`. Base = detached 702554a (worktree removed after).

Claims (all judged at 622ae603 unless said):

1. Shipped-file tests. `uv run --no-sync pytest .../tests/test_board_pan_web.py .../tests/test_board_phone.py -q` -> `57 passed`. PASS.
2. CI at the head: `gh pr checks 653`: 5 `just check` jobs, 2 `eval-dry-run`, `just scenario (ubuntu-latest)` all pass. Long gate: `$CHANTIER handoff CR-627`: `result: pass at 622ae603e6dcc798901b3be4b2fbfb20841c0103`, gate log 20261212-005535 (first line names that head). PASS.
3. Phone 375x812 (touch, coarse), the three views: scrolled down, the frame's rect is top 0, height 739 = 812 - 73 (`--bar-height`) = the scroller's clientHeight 739; breadcrumb bar `position: static`, bottom -277 (scrolled away); `elementFromPoint(center, 4)` is inside `.vframe`. PASS (timeline, gantt, kanban). Note: the scroller on the phone is `.main` (mainMax 327, appMax 0), not `.app` as the spec says; behaviour is as specified.
4. Catches the top: a native touch drag of 267px from the header zone (60px short of the view) ends with frame top 0; a 40px drag from the top returns to scrollTop 0. PASS, three views, phone and tablet. (Not-jump-while-finger-down and reduced motion: read in CSS only, not run: see UNVERIFIED.)
5. One finger pans the box: timeline scrollLeft 1579 -> 1470 (-109), gantt 0 -> 109, finger drags. Kanban: a 150px sideways drag snaps back (existing `scroll-snap-type: x mandatory` at 760px or less, same 0 -> 0 on the base); a 260px drag moves scrollLeft 0 -> 312 -> 575. PASS. Tablet gantt/kanban boxes do not scroll sideways at 1024 (scrollWidth == clientWidth): not testable there.
6. No chaining: box at top-left, three finger-down/right drags (x3): page scroller 327 -> 327 (phone), 384 -> 384 (tablet), all three views. PASS.
7. Pinch (two-finger CDP touch): timeline box scrollWidth 1928 -> 2469 out, -> 2260 in; gantt 492 -> 609 -> 563; `visualViewport.scale` stays 1 (page not zoomed). Tablet same (gantt 710 -> 847 -> 794). Kanban: scrollWidth unchanged 926 -> 926 (board takes no zoom); the browser's own pinch zooms the page there (visualViewport.scale 2.20 phone, 1.85 tablet), as the CSS says (`touch-action: auto` on the Kanban board): the spec's "does nothing on the Kanban's board" holds for the board's content, the page's own zoom is the browser's. PASS with that note.
8. Zoom buttons: timeline scrollWidth 2260 -> 3353 -> 2260 (in, out); gantt 563 -> 799 -> 563; none on the Kanban. PASS (phone and tablet).
9. Thin bar: one `button.leave`, height 32 (`leaveH`), tap with scroller at 327 -> 0 (phone), 384 -> 0 (tablet); drag finger down 250px on the bar with scroller at its end -> 0. PASS, three views.
10. Live update: a file of the batch written on the surface; WebSocket frames received during the wait 2 or 3; scroller (327) and box (40,0) unchanged after. PASS, phone and tablet, three views. (Only that a frame arrived is shown; that the DOM redrew from it is not.)
11. Move to another view: scrolled to 327 (phone) / 384 (tablet), Triage click -> `.app` and `.main` scrollTop both 0. PASS.
12. Touch tablet 1024x768: frame h 768 = main's clientHeight 768, frame top 0 when scrolled, breadcrumb static and scrolled away, bar and gestures as above. PASS.
13. Desktop 1400x860 mouse and 1000x800 mouse (no touch): `.leave` count 0, `mq` false, breadcrumb sticky, `mainMax` 0, frame top/height identical to the base (294/566 at 1400, 384/416 at 1000) in the three views (probe logs head-desktop, base-desktop, head-desk1000, base-desk1000). Laptop screenshots byte-identical (`cmp`). PASS.
14. Screenshots: before/after under `verifier/evidence/`, listed in `before-after.md`; looked at as images (all 6 unique after/before phone shots and the laptop shots of the three views: opened; the before laptop shots are byte-identical to the after ones): no username or home folder. PASS.
15. PR description (as posted): renders (sections, details fold); matches the diff (touch module, pinch, bar, main.js, prpanel css move, docs, script, tests, words); its only gap `**UNVERIFIED:** not tried on a real phone` is stated; no decision invented; no issue line. Review/Verified boxes unchecked, no Review claim. PASS. It carries no screenshots yet: see Wording.

UNVERIFIED (not provable here): a real phone and a real browser toolbar showing/hiding (the `dvh` follow-up); that nothing jumps while a finger is down; `prefers-reduced-motion` behaviour (CSS read only); a pinch's focal point staying in place (only the zoom change measured); the Kanban's tap behaviours and collapsed-CR taps.

Wording: Deliverables: "" -> "Before and after screenshots (702554a and 622ae60): batch-timeline, batch-gantt and batch-kanban, phone and laptop, from the Verifier's evidence/ folder (laptop unchanged)"
Wording: Test plan: "Local gates at `<sha7>`: None: the PR's CI is the pre-push gate" -> "Local gates at 622ae60: none; the PR's CI is the pre-push gate" (when the Driver fills the boxes)

Background tasks: probe boards were started and stopped by the probe script itself (taskkill of its process tree in `finally`), no other; the base worktree was removed.

VERIFIED
