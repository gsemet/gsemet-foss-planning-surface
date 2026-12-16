# CR-646 verify

Head: f064ee8e129e5a3547bf4e90ce83a575a473b19c

Judged at 2378f8e (PR 676 head, worktree clean). Probe: `work/verifier/probe.py` with `checks_more.py`
and `checks_x.py` (Playwright Chromium, the board served from the worktree on a copy of docs/demo,
clock fixed, loopback, stopped by the script; `uv run --script probe.py <checkout> checks|x|shots`).
Each state is judged by an independent oracle in the page: expected top/bottom shadow from
scrollTop/clientHeight/scrollHeight (1 px tolerance) against the computed opacity of the body's
`::before`/`::after`. Output lines "OK" below; no "FAIL" line anywhere.

## Browser checks (spec section 7)

1. @2378f8e `probe.py . checks`: demo `2-actives` (468 px body, 1106 px long): top -> off/end shadow only
   (gotTop false, gotEnd true); middle (319) -> both; end (638) -> top only; 1 px from end -> no end shadow,
   2 px from end -> end shadow; 1 px from top -> no top, 2 px -> top; `1-pending` and `3-done` (fit) -> off,
   no shadow. PASS.
2. @2378f8e: window 3000 tall -> body 1106 = length, off; back to 860 with no scroll -> `end` returns; 500 tall -> all
   three `end` (they overflow at 108 px). PASS.
3. @2378f8e: 700 px wide, `.prtoggle` clicked open then closed: open -> three bodies 102 px, all `end` shadow; closed -> `1-pending` and
   `3-done` off again, `2-actives` end. PASS.
4. @2378f8e: zoom 50 % (all fit, off, none left), 150 % (top/mid/end right; end scrollTop 904 = max), every zoom step 0.5..1.5 with the column at
   its end: top only, never an end shadow (`4b` lines); small cards on/off at 150 % and 50 %: right at once. PASS.
5. @2378f8e: batch.json edited under the running board (CR-149 title made long and round changed, a CR-150 card added, then reverted): column
   body replaced (redraw proven by a marker lost), cards 6 -> 7, length 1199 -> 1388, scrollTop kept 452, `top end`
   both shadows still there; after revert 6 cards, right. PASS.
6. @2378f8e: card lying under the bottom band: `elementFromPoint` there is the card, click opens the folder panel ("panel open");
   wheel with the pointer on the bottom band 452 -> 532, on the top band 532 -> 452; background drag at 150 % scrollLeft 172 -> 236 and
   shadows right. The headless Chromium has overlay scroll bars (scrollbar width 0), so the scroll bar itself was not
   exercised: UNVERIFIED in the browser for a classic scroll bar; the pseudo-elements have `pointer-events: none` (computed `none`, and the shipped
   test pins it) and sit inside the content box, so they cannot cover a bar.
7. @2378f8e: 375x812 touch (is_mobile, has_touch), board scrolled to the column, touch swipes by CDP: scrollTop 0 -> 125 -> 250 -> 374 -> 395 (end),
   shadows `end` -> `top end` -> `top`, back to 0 -> `end`; oracle OK every step. PASS.
8. @2378f8e: with `data-shade` set (shadows drawn) and removed: scrollHeight 1199 = 1199, clientHeight 295 = 295, all six cards' tops
   identical (`same: true`). PASS.
9. @2378f8e: Triage at 860 and 450 tall, columns overflowing (e.g. 732 > 584, 1215 > 174): `data-shade` null, `::before`/`::after` computed content `none`. PASS.
10. @2378f8e: tabs Graph, Timeline, Gantt, Time cards, Kanban clicked in turn: Kanban right at top, at 300, at end, and when the window is made
   3000 tall; console errors and page errors: none (list empty) through the whole run. PASS. (Listener/observer removal read in
   code: `mount` returns `shade.stop()`, which removes the capture listener and disconnects the observer.)

## Shipped tests
@2378f8e `uv run --locked pytest tests/test_web_shade.py tests/test_board_design.py tests/test_board_pan_web.py tests/test_web_triage.py -q`:
`124 passed in 11.27s`.

## Gates
- Long gate: `work/gates/20261216-153604.log` first line `gate CR-646 branch chantier/batch-36/cr-646-batch-kanban-a-soft-shadow-where-a-colum head 2378f8ee321f4d8fceec49e193dc4e21ac2c85c6`; `$CHANTIER log` at 14:55:14Z: `gate result=pass head=2378f8ee... name=scenario` (run on this Windows machine; head matches).
- Forge at 2378f8e (`gh pr checks 676`): `just check` ubuntu, windows 1/2 and 2/2, macOS 1/2 and 2/2, `eval-dry-run` ubuntu and windows, `just scenario (ubuntu-latest)` all pass.
- Review: notes `r1 approved at 75d163e2, committed as 186ab53e`; `r2 approved at 186ab53e, committed as 2378f8ee`.

## Screenshots
Pairs in `work/verifier/evidence/` (before/after, kanban-top.png and kanban-middle.png), listed in `before-after.md`, captioned 75d163e and 2378f8e.
Opened each of the four: demo "shop-api" only, no username, no home folder. The after pair shows the bottom shade on `2-actives` at top and a top and bottom shade in the middle; the before pair shows none.

## Spec versus diff
Files changed: shade.js (new), batch-kanban.js (mount/after/cleanup), column.css, tokens.css + DESIGN.md token rows and rule, docs/web-board.md (the tree's file for the spec's `docs/chantier-web.md`, accepted), docs/web-board/batch-pc.png retaken, two tests. No change in pan.js, pan-drag.js, batch-views.css (spec section 6). No i18n change.

## PR description (as posted, head 2378f8e)
Renders; matches the diff. Two lines are stale now that this proof exists, for the Driver to settle after this verdict:
- Wording: Deliverables: "- Screenshots: pending." -> "- Screenshots, `2-actives` at the top and scrolled to the middle (before at 75d163e, after at 2378f8e): <the four images of verifier/evidence, attached with `gh pr edit --attach`>"
- Wording: Known gaps: "- **UNVERIFIED:** the look in a real browser (size, equal scroll length, zoom, touch) is not yet proved." -> "" (proved: see above; leave only "- A classic (non-overlay) scroll bar was not exercised in the browser.")
- Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code)" -> checked, with the proof "124 passed at 2378f8e"
- Wording: Test plan: "- [ ] Local gates at `<sha7>`:" -> "- [x] Local gates at `2378f8e`: just scenario pass"
- Wording: Test plan: "- [ ] Evidence: before at `<sha7>`, after at `<sha7>`" -> "- [x] Evidence: before at `75d163e`, after at `2378f8e`"
- Wording: Test plan: "- [ ] Verified at `<sha7>`" -> "- [x] Verified at `2378f8e`"
- Wording: Test plan: "- [ ] CI green at `<sha7>`" -> "- [x] CI green at `2378f8e`" (macOS jobs pass now)
- Wording: Test plan: "- [ ] Review: approved at `<sha7>`" -> "- [x] Review: approved at `186ab53`, committed as `2378f8e`"
- Wording: Autonomous decisions: "16 px high, smaller than the Graph view's fades" -> keep (the shadow reads as a fade in the pictures; the user judges size on them)

Process: the base worktree for the before was detached at 75d163e and removed; no board or browser process of mine is left (the probe stops its board in a `finally`).

VERIFIED

## PR description, short pass (posted text at 2378f8ee321f4d8fceec49e193dc4e21ac2c85c6)
Read with `gh pr view 676 --json body,headRefOid`: head 2378f8ee..., the stale lines above are settled (screenshots section with four images captioned 75d163e / 2378f8e, boxes checked with the SHAs this proof records, no UNVERIFIED mark, only the classic scroll bar gap kept as Known gaps, matching check 6). Facts match checks 1-10, the 124-passed run, the gate and review notes. Four image URLs fetched: see the run's status lines. Internal references only under Internal references.
Wording: Changes: "- `docs/web-board.md`: one sentence for the user." -> "- `docs/web-board.md`: one sentence for the user, and `docs/web-board/batch-pc.png` retaken with the shadow."
VERIFIED

## Restack pass at f064ee8e129e5a3547bf4e90ce83a575a473b19c (restack cdc16d3..f064ee8, base CR-643 dc4a3d7 -> e6de946)
- Patch equality: `git range-diff e6de946 cdc16d3 f064ee8`: the CR's two commits `912e72e8 = 16102a91` and `cdc16d37 = f064ee8e`; only the two CR-643 base commits drop out. Checks 1-10 and the screenshots carried from 2378f8e (same patches): carried from 2378f8e: restack, patch equal by range-diff.
- Shipped tests at f064ee8: `uv run --locked pytest tests/test_web_shade.py tests/test_board_design.py tests/test_board_pan_web.py tests/test_web_triage.py -q`: `125 passed in 2.62s`.
- Long gate (Windows, local) at f064ee8: `gate CR-646 scenario` -> `pass just scenario at f064ee8`; log `work/gates/20261216-193255.log` first line `gate CR-646 branch chantier/batch-36/cr-646-batch-kanban-a-soft-shadow-where-a-colum head f064ee8e129e5a3547bf4e90ce83a575a473b19c`.
- Forge at f064ee8 (`gh pr checks 676`): all jobs pending at my read; CI is the pipeline's, not rerun here. Not a fault of the CR.
- Review: `inspector approved at cdc16d3`, restack on e6de946 approved by range-diff equal (record note).
- PR description: carried from 2378f8e (patches equal).
No background task of mine left.

VERIFIED
