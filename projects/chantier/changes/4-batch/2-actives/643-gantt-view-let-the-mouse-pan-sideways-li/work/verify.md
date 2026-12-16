Head: 75d163e2b7689f75b1c3b35363ecda35eaf3cce6

Judged at 75d163e2b7689f75b1c3b35363ecda35eaf3cce6 (PR's own diff: `git diff --stat HEAD~1 HEAD` = tests/web_pan_drag.mjs +92, tests/test_web_pan_drag.py +37; no behaviour file touched, matching spec Q2).

1. New Node test passes. `node tests/web_pan_drag.mjs <web>` ->
   {"background":500,"svg":500,"bar":500,"mark":500,"cross":500,"axis-label":500,"axis":500,"row":400,"pr-link":400,"fits":400}
   (start 400, drag 100 left: moves from background, bar, end mark, cross, axis label, axis; not from CR row, PR link, fitting box).
2. Python wrapper: `pytest tests/test_web_pan_drag.py -q` -> 1 passed.
3. Test markup matches batch-gantt.js (gt-row data-open, a.gt-pr, rect.seg/circle.mark/g.cross data-part, text.gt-t, gt-axis, gt-area svg.edges).
4. Test would fail if pan-drag.js refused those (mutated copies in work/scratch/mut, removed after; tree untouched, `git status` clean):
   - OWN list extended with [data-part], .gt-t, .gt-axis, .gt-area, .gt-svg -> all ten cases 400 (moved cases fail the assertion).
   - fits forced true -> all 400 (fails).
   - OWN check dropped -> row and pr-link 500 (the "still" assertion fails).
5. CI at head (gh pr checks 673): ubuntu/windows check (4 shards), eval-dry-run ubuntu+windows, scenario ubuntu pass; macos 1/2 pending (never fails the run). Long gate: log shows `driver gate result=pass head=75d163e2... name=scenario`.
6. Review: round note "r1 approved at 5eb5398, committed as 75d163e2" (carried from 5eb5398: only the commit of the approved work).
7. Description: renders; matches diff (two test files, no screenshot); Known gaps keeps the **UNVERIFIED:** wide-window zoom-1 lead, as Q2 expects (no reproduced failure, test only).

Wording: Test plan: "Local gates at `<sha7>`: None: the PR's CI is the pre-push gate." -> "Local gates: none; the PR's CI is the pre-push gate."
Wording: Test plan: "Review: approved at `<sha7>`" -> "Review: approved at 5eb5398, committed as 75d163e"
Wording: Test plan: "Verified at `<sha7>`" -> "Verified at 75d163e"
Wording: Test plan: "CI green at `<sha7>`" -> "CI green at 75d163e"
Wording: Impacts: "None for users." -> "" (remove the section)
Wording: Deliverables: "(`web_pan_drag.mjs`)" -> "(`tests/web_pan_drag.mjs`)"

VERIFIED
