# Verifier: CR-648, PR 680 (round 4)

Head: ac7b6fe7e4b62edfdd5804c196cc1e42b25324b2
Base: origin/main f3b9b2b8. Interdiff judged: `git diff c5688835 ac7b6fe7` (card.css, batch-graph.js, DESIGN.md, three tests).
Browser claims judged at the head above, on the demo board served from the worktree (`uv run --script verifier/serve.py`),
Playwright Chromium, probes in `verifier/` (`uv run --script verifier/pN.py`; p20 to p26 are new this round). The demo's
temp surface is throwaway; the board task was stopped and its port is silent.
Verdict: NOT VERIFIED, for the PR description only (below). Every code and browser claim passes.

## Checks cited, not run
- `gh pr checks 680` at ac7b6fe: `just check` macos 1/2, 2/2, ubuntu, windows 1/2, 2/2: pass; `just eval-dry-run` ubuntu and windows: pass;
  `just scenario (ubuntu-latest)`: pass. Local long gate: `chantier log` "gate result=pass head=ac7b6fe7... name=scenario run=20261217-020858-24512";
  log work/gates/20261217-020858.log, `result: pass at ac7b6fe7e4b62edfdd5804c196cc1e42b25324b2`.

## Round 4 claims (head ac7b6fe)
1. Dashed arrows (items 3, 7, 10). `verifier/p20.py` and `p16.py`: DOM class is `met` (not `"met"`), `classList.contains('met')` true,
   stroke-dasharray `3px, 3px`. Live batch (Batches page and Graph tab): CR-141>CR-148 `met` dashed, the seven others `''` / `none`.
   Closed batch (a dependency CR-32 after CR-31 written in the throwaway surface): CR-31>CR-32 `met`, `3px, 3px`.
   Image: evidence/after/r4-batch-closed-dashed.png (a dashed, lighter arrow with its ring). PASS.
2. Narrow columns (item 6, Q17). `p20.py` at 260, 180 and 124 px on the Batches page (13 cards, all 13 with a stage chip):
   CR number, state icon, chip and title inside their card, no card wider than its column, `scrollWidth - clientWidth <= 1`: 0 bad cards at each width;
   titles at most 2 lines. Images: evidence/after/r4-batches-180.png (number, chip, icon on two rows, title on two lines, ellipsis), r4-batches-124.png
   (chip alone on its row, number and icon below, title two lines). One project (`p22.py`): the card is 628, 482, 342, 222 px at `-` presses and back at `+`
   (each press changes the width, `+` grey at the 628 px cap, `-` grey at 280), `‹ ›` hidden, no "Narrow columns". PASS.
   Note, not a failure: at 180 the title breaks "web-/hooks" and "integra-/tion" with a hyphen mark, `hyphens: auto` in card.css; no letter is cut without a hyphen
   mark and no card is cut. I judge it readable.
3. Regression spot-check (head ac7b6fe):
   - Item 1 centring: p1.py delta -0.5 px (Batches 1400x860), p3.py 0.0 at 1100.
   - Item 2 band tops: spread 0 px for finished, progress, coming at load, after a state change, after wheel, drag, Recentre (p1, p2).
   - Item 3: following re-centres on a state change; wheel and vertical drag stop it and show Recentre; a change while stopped keeps the anchor (401 to 401);
     Recentre centres (delta -0.5); a sideways drag keeps following (p2, p3, p4).
   - Item 4: background drag moves both ways; press on a card, link or "Narrow columns" moves nothing (p4).
   - Item 5: shade `end`, `top end`, `top` by scroll position (p4).
   - Item 6 (p21, p23): Batches page `-` 400, 260, 180, 124 then `-` disabled; `+` 180, 260, 400, 540 then disabled; "Narrow columns" 124 with aria-pressed true, again
     400 with false; the width (260) kept after a reload; Ctrl+wheel steps the width (three quick events: 260 to 180, then 260, 400, 540), default prevented, page scale 1;
     a plain wheel scrolls the box.
   - Item 7: hover and focus dim and highlight in the one column only, cleared on leave, no before/after word (p8).
   - Item 8: 375 touch, 900, 1100, 1200 windows: page scroll, PR list below, no fill, no thin bar, centred (delta -0.1 to 0.2), docX 0 (p10); other tab does not scroll the page (p14).
   - Item 9: phone Batches page: snap x mandatory, 349 px columns, no zoom buttons, bands aligned (p14).
   - Item 13: `uv run --script scripts/web_narrow_audit.py --checkout <worktree> --lang en --views batches,batch-graph,batch-closed,batch`
     (default widths 375,600,760,900,1100): "20 page and width pairs measured, 0 with a defect" (verifier/audit-r4.md). PASS.
4. Item 11 (p24, throwaway surface edited then restored): docs-portal's open batch with no CR, state paused: Batches page draws its three bands in the column
   with "Finished 0 / Nothing finished yet", "In progress 0 / Nothing in progress", "Coming 0 / Nothing queued", band tops still spread 0 (image
   evidence/after/r4-batches-empty-column.png); the Batch page shows today's sentence "Paused, no CR yet: order add joins one." and no band (r4-batch-empty.png). PASS.
5. Item 12 Gantt (p25, p26, evidence/after/r4-gantt.png): renders with state badges, 16 arrows, hover gives card-highlight/card-dim, `-`/`+` zoom widens it
   (686 to 1244), a drag of 200 px moves the scroll 130 to 330, Ctrl+wheel zooms it with page scale 1. No file `gantt*` or `timeline*` changes (`git diff origin/main HEAD --stat`);
   `ui/pan.js`, `ui/pan-drag.js` and `card.css` do. No before capture (the base worktree is gone), so "as before" is proved by behaviour and by the diff, not by a pair of pictures. PASS with that limit.

## Failed claim
- PR description (as posted, `gh pr view 680 -R gsemet/chantier`, same as work/pr-body.md): differs from the diff at the head and carries open placeholders.
  - "Known gaps: Under 240px a card title wraps without a two-line clamp, because a design test forbids `line-clamp` on the card title." False at ac7b6fe:
    card.css gives `.card-compact .card-title` `-webkit-line-clamp: 2` under `@container gin (width < 300px)`, and `test_board_design.py` was changed to allow it there.
  - The round's delivered changes are not mentioned: the dashed-arrow class fix, the chip wrapping with an ellipsis, `hyphens: auto` on narrow titles, the narrower card sides under 160 px.
  - "No screenshot yet" while the spec requires before and after pictures in the PR (they are in verifier/evidence and the Driver's `before-after`).
  - Test plan still holds `<sha7>` placeholders and "Local gates at `c568883`: None"; "Review: approved at `351c21c` (code), `c568883` (pictures)" names no pass at the head ac7b6fe7
    (the log's round 4 note: "approved at c5688835, committed as ac7b6fe7").
  Fix: correct the known gap and the changes, attach the images, fill the SHAs with ac7b6fe.

## Wording
- Wording: Known gaps: "Under 240px a card title wraps without a two-line clamp, because a design test forbids `line-clamp` on the card title." -> "Under 300px a card title in the graph takes two lines at most (an ellipsis follows); a break inside a long word shows a hyphen."
- Wording: Test plan: "Local gates at `c568883`: None: the PR's CI is the pre-push gate" -> "Local gates at `ac7b6fe`: none, the PR's CI is the pre-push gate (long gate `scenario` passed locally at `ac7b6fe`)"
- Wording: Test plan: "Evidence: before at `<sha7>`, after at `<sha7>`" -> "Evidence: before at `f3b9b2b`, after at `ac7b6fe`"
- Wording: Test plan: "Verified at `<sha7>`" -> "Verified at `ac7b6fe`" (after a VERIFIED)
- Wording: Test plan: "CI green at `<sha7>`" -> "CI green at `ac7b6fe`"
- Wording: Deliverables: "No screenshot yet: the screenshots are attached at the closing." -> ""
- Wording: Changes: "" -> "The dashed arrows get their `met` class; a narrow card keeps its number, icon and chip inside (top row wraps, chip cut with an ellipsis, title two lines)."

## UNVERIFIED (what stays unproved)
- Item 11, a refused column: the demo cannot make the project subscription fail; a deleted batch file only removes the column. Only the "Loading..." sentence was seen (round 3).
- Item 12: no before picture of the Gantt, see claim 5.
- One-project five-step ladder in a window wider than 2200 px, and "the column under the pointer keeps its place after a width change": not tested.
- `scripts/docs_screenshots.py` settle wait on the "Loading..." sentence (round 3 note): the committed `docs/chantier-web/*.png` were not opened.

## Images
Opened once each, none shows a username or home folder (the sidebar's `/home/demo/...` is the demo's fictional path):
evidence/after/r4-batch-closed-dashed.png, r4-batches-180.png, r4-batches-124.png, r4-batches-empty-column.png, r4-batch-empty.png, r4-gantt.png.
Earlier images of round 3 (batches-width-180-pc.png, batches-narrow-124-pc.png, batch-closed-pc-dashed.png) show the defects fixed here and are superseded.
