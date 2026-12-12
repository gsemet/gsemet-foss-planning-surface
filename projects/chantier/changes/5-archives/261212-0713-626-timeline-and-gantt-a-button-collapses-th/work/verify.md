Head: 702554a663ceaa4e03887f717a87e8eb0ea7e0dd

PR 652 (draft), CI list at that head: 8 of 8 pass (`gh pr checks 652`: check macos 1/2 2/2, ubuntu, windows 1/2 2/2, eval-dry-run ubuntu + windows, scenario ubuntu). Driver note: "CI: gh pr checks 652 at 702554a: 8 of 8 pass". Long gate: pipeline `just scenario (ubuntu-latest)` pass at 702554a663ceaa4e03887f717a87e8eb0ea7e0dd. Local Windows `chantier gate scenario`: not run by me; AGENTS.md owes it only to the top CR of a stack part and CR-626 is the first of two (phone-views follows): for the Driver/steering.

Local short check at 702554a663ceaa4e03887f717a87e8eb0ea7e0dd: `just check-changed origin/main`: Biome "Checked 209 files ... No fixes applied", 297 passed in 13.05s, release-notes ok.

Probe: Chromium (Playwright) on docs/demo copy, clock 2026-06-18T10:30:00Z, board of the worktree at 702554a663ceaa4e03887f717a87e8eb0ea7e0dd, script work/scratch/probe.py, log verifier/probe-run2.log: 50 PASS, `FAILS: []`. (Run 1, verifier/probe-run1.log, had one FAIL that was my probe's own flaw: the mouse was parked over a Gantt bar so the bar's own tip showed; the rerun parks it on the header; no code changed between.)

Claims, all judged at 702554a663ceaa4e03887f717a87e8eb0ea7e0dd:
(a) phone 375x812 touch emulation, no kept choice (localStorage has no crColumn key):
 - both views open collapsed: PASS "a/timeline: CR heads collapsed" heads text ['CR-141', ...] chip only; "a/timeline: agent lanes square only" (2 lanes, empty text); "a/gantt: head text chip only" 9 rows; button aria-pressed=true "Expand the CR column".
 - first tap shows title, opens no panel: PASS "first tap shows tooltip" ['CR-141Order totals use the tax rules of the delivery country'], "first tap opens no panel" (timeline and gantt).
 - tap on another CR moves tooltip: PASS ['CR-142The cart keeps its items across sessions'], still no panel.
 - tap elsewhere closes: PASS tooltip list [] (both views).
 - tap on agent lane shows full name: PASS [['Foreman'], ['Stack driver']], opens nothing.
 - second tap on same CR opens the folder: PASS (both views).
 - Gantt collapsed column 92px, chips not clipped (4-digit id risk): PASS colW 92, chip right edge <= row right edge for 9 rows (chip 48px in 75px row; ids in the demo are 3 digits: a 4-digit id, ~8px wider, still fits 75px).
(b) laptop 1400x860, mouse, no kept choice: both views open (aria-pressed=false, .nm / .gt-name present); button collapses Timeline then Gantt opens collapsed (sharing PASS "b/gantt: shared collapse"); hover shows title PASS (both), leaving closes PASS (both); click opens folder at once PASS (both); Enter on focused head/row opens PASS (both).
(c) choice survives reload: PASS phone (expanded stays expanded, pref stored) and laptop (collapsed stays collapsed); on an open column one tap opens folder at once: PASS phone gantt, phone timeline, laptop touch gantt. Shared across views: PASS "c/phone: shared: timeline open too".
(d) Gantt bars aligned after each switch: PASS, measured as every SVG guide line and every bar segment centre vs the row centre: maxGuideOff 0.00, maxSegOff 0.00 px, collapsed phone, expanded phone, collapsed laptop, expand then collapse again on laptop.
Width default follows window live (PR claim): PASS live.py: 1400 -> aria-pressed false, 0 slim; 700 -> true, 1 slim; 1400 -> false.
Kanban has none: not probed; diff touches only panControls column option used by Timeline and Gantt (pan.js diff `column = false` default).
Pointer fallback: real touch taps (Playwright tap) passed the two-tap rule on this build, i.e. click's pointerType/last pointerdown path works in Chromium; not tried on a real phone (PR says so).
Observation (not a fault): on the phone the tooltip sits over the right part of the tapped chip (see evidence/v-phone-gantt-tip1.png).

Screenshots: before/ and after/ batch-timeline and batch-gantt, pc and phone (verifier/evidence, pairs in verifier/before-after.md); each opened as an image: no username, no home folder, paths made up.

PR description at 652 as posted: renders; matches diff (12 files; module, pan, two views, CSS, i18n, DESIGN.md, test file); gap line "**UNVERIFIED:** real phone" matches. Faults: placeholders `<sha7>` left in Test plan, boxes unchecked with proof now recorded, and the screenshots the specification puts in Deliverables are not yet in the PR (the Driver attaches those in evidence/; not a failed claim: images exist). Review box is unchecked, and the log has "r1 approved at 3c727355, committed as 702554a6".
Wording: Test plan: "- [ ] Local gates at `<sha7>`: None: the PR's CI is the pre-push gate" -> "- [x] Local gates at 702554a: none; the PR's CI is the pre-push gate (8 of 8 green)"
Wording: Test plan: "- [ ] Evidence: before at `<sha7>`, after at `<sha7>`" -> "- [x] Evidence: before at 3c72735, after at 702554a"
Wording: Test plan: "- [ ] Review: approved at `<sha7>`" -> "- [x] Review: approved at 3c72735, committed as 702554a"
Wording: Test plan: "- [ ] Verified at `<sha7>`" -> "- [x] Verified at 702554a"
Wording: Test plan: "- [ ] CI green at `<sha7>`" -> "- [x] CI green at 702554a"
Wording: Deliverables: "- Not tried on a real phone." -> "- Before and after screenshots of the Timeline and the Gantt, phone and laptop (captioned 3c72735 and 702554a).\n- Not tried on a real phone."

VERIFIED
