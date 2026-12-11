# CR-622 verification

Head: c11f0d02b7c67180feb20cfcf7364790bf82e3af

Base: `7fd0c725057a56b5cc6e4219b6a809a6e79ca503` (`origin/main`). `<work>` is the CR's `work/`, `<tests>` is `skills/chantier/scripts/cli/tests`, `<web>` is `skills/chantier/scripts/cli/src/chantier/clients/web`. Images and captions: `verifier/evidence/before-after.md`. Move since the last judgment (`25b2f0a`): one commit, `git diff 25b2f0a..c11f0d0` = a `color: var(--link)` rule on `.batch a.gt-pr` and one legend comment in `batch-head.js`.

Browser probes: `verifier/serve.py` serves the demo on its own port (`--port 0 --stop-idle`) from a scratch copy with no origin; `laptop.py`, `phone.py`, `chip.py`, `redraw.py` drive it with Playwright (Chromium, clock `2026-06-18T10:30:00Z`). No board of the user's was touched.

## Claims proved

### 1. Rows are two lines, shorter, with the four elements
`c11f0d0`. `laptop.py` at 1400x860.
Output: every row 49 to 50 px (the base's card 61 px); line 1 CR chip, state badge, PR link (none for a CR with no PR); line 2 the title with an ellipsis and its full text in `title`; no folder chip, no side border, no card.

### 2. A bar has its Timeline lane's colour
`c11f0d0`. `laptop.py`, computed colours.
Output: l1 `rgb(47,91,181)`, l2 `rgb(138,58,168)`, l3 `rgb(154,74,28)`, l4 `rgb(86,104,15)`, l6 `rgb(23,103,127)`; CR-141, 142, 143, 144, 145, 146 and 149 have the same ink on both tabs. Closed segment: tint fill; open segment: `hatch-lN`. End mark `rgb(42,122,85)` (`--state-merged`), crosses `rgb(163,167,175)` (`--state-queued`).

### 3. A started CR with no lane takes the neutral ink
`c11f0d0`. `laptop.py`, snapshot with CR-142 and CR-145 removed from `timeline.lanes`, then with no `timeline`.
Output: class `nolane`, ink `rgb(134,138,148)` (`--ink3`), fill `rgb(236,236,239)` (`--line`), `hatch-nolane`.

### 4. The PR link takes the link token
`c11f0d0`. `laptop.py`.
Output: every PR link `rgb(29,92,99)` (`--link`), `target=_blank`, `rel` with `noopener`. The defect of the last judgment is fixed.

### 5. The tooltip on a laptop
`c11f0d0`. `laptop.py`.
Output: 0 SVG `<title>`; one `role=tooltip` element. Hover on all 17 parts shows the CR, the state's word, the span and "Lasted X" on a segment; the end mark "CR-141 merged", "Ended 09:12", no length; the cross "Not started". Always inside the window and the Gantt's box. It closes on a move to an empty area, out of the Gantt, and on a click elsewhere; a click on a part opens it and no panel; it stays on the same part across a resize redraw; it works zoomed.

### 6. Rows, PR links, keyboard
`c11f0d0`. `laptop.py`.
Output: a click on the title, badge or chip, Enter and Space open the CR's panel and no tab; a click on the PR number, Enter on it, and Tab to it then Enter open a new tab and no panel. The SVG is `aria-hidden` with nothing focusable; the tab order holds rows and PR links only.

### 7. The tooltip on a phone
`c11f0d0`. `phone.py` and `chip.py`, 375x812, touch.
Output: column 220 px, no page overflow, rows two lines; a tap on a segment, the end mark and a cross opens the right tooltip inside the window and the box, no panel; a tap on the hint line or an empty time area closes it; it follows the box's scroll and closes when its part goes under the labels. The hint says hover or tap, in English and French. French tooltip words: "Durée : 1 h 53", "09:58 – maintenant", "Terminé à 09:12", "Pas commencé".

### 8. A live redraw never leaves the tooltip on a part that is gone
`c11f0d0`. `redraw.py`, the scratch project's `batch.json` and `events.jsonl` changed under the page.
Output: pointer on CR-147's cross when it goes: the tooltip shows the new part under the pointer ("CR-147 working", "10:20 – now", "Lasted 10 min"); on the touch page it closes; a tooltip on another part stays; CR-148 starting away from the pointer closes it.

### 9. Tests and gates
`c11f0d0`. `uv run --locked --project <worktree> python -m pytest <tests>/{test_board_gantt_web,test_board_design,test_board_graph_arrows,test_board_pan_web}.py -q`: `81 passed`. `<work>/gates/20261211-133510.log`: first line names `head c11f0d02...`, last line `result: pass at c11f0d02...` (`just scenario`, Windows). Review approved and committed as `c11f0d02` (`log CR-622`).

### 10. The new test fails on the base's files
carried from `25b2f0a`: `test_board_gantt_web.py` and the files it reads are unchanged by `25b2f0a..c11f0d0` but for the link rule, which no assertion reads. Base `11 failed`, head then `11 passed`.

### 11. CI, as read for this judgment
`c11f0d0`. `gh pr checks 648`: `just check (ubuntu-latest)` and both `just eval-dry-run` jobs `pass`; the two Windows and two macOS `just check` jobs and `just scenario (ubuntu-latest)` still `pending`. Green CI is not proved at this head.

## Failed

### A. On a phone the CR's id is cut off
`c11f0d0`. `chip.py` and `redraw.py`, 375x812 (220 px column): the width the chip shows against the width its text needs.
Output: with the snapshot's own CR renamed CR-622, PR #648, "ready to merge", the chip shows 44 of 48 px: "CR-62", cut in the middle of the last digit (`evidence/after/batch-gantt-phone-cut-id.png`). With CR-622 and #648: "ready to merge" cuts 4 px, French "prête localement" 12 px ("CR-6"), "prête à merger" 1 px; with CR-1234 and #1234: 16, 27 ("prête localement") and 14 px ("constats prêts"). At 240 px (laptop) no cut for 3-digit ids. The demo's ids and words do not reach it.
Cause: `<web>/css/views/batch-gantt.css`, `.batch .gt-head .tag { min-width: 0; overflow: hidden }`, on a `.tag.cr` with `padding: 0` and no ellipsis (`css/components/chip.css`), so any shrink clips the text itself.
Why it fails: spec section 1 keeps the CR, state, PR and title on the row and lets the column narrow only when the row stays readable.

### B. The PR description as posted
`headRefOid` is `c11f0d0`, the body is still the one written at `25b2f0a`. It has no before and after screenshot and no `No screenshot:` line for a visible change; two Known gaps are no longer true; its Test plan is stale; Changes names no tests; it does not state defect A. The draft `<work>/pr-body.md` differs, is not posted, and was not judged as the claim.

Wording: Known gaps: "**UNVERIFIED:** not yet checked in a browser." -> "On a phone, a row with a long state word cuts the end of the CR's identifier."
Wording: Known gaps: "A source comment on the page's legend still says the Gantt's segments use the state colours." -> remove (fixed at `c11f0d0`)
Wording: Changes: "`css/views/batch-gantt.css`, `DESIGN.md`, `docs/web-board.md`, the English and French words." -> "`css/views/batch-gantt.css`, `DESIGN.md`, `docs/web-board.md`, the English and French words. Tests: `test_board_gantt_web.py` (new), `test_board_design.py`, `test_board_pan_web.py`."
Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code)" -> "- [x] New or changed tests (11 fail on the files of `7fd0c72`, 11 pass at `25b2f0a`)"
Wording: Test plan: "- [x] Local gates at `25b2f0a`: `just scenario` passed (Windows); the PR's CI is the pre-push gate" -> "- [x] Local gates at `c11f0d0`: `just scenario` passed (Windows); the PR's CI is the pre-push gate"
Wording: Test plan: "- [ ] Evidence: before at `<sha7>`, after at `<sha7>`" -> "- [x] Evidence: before at `7fd0c72`, after at `c11f0d0` (laptop, phone, tooltip)"
Wording: Test plan: "- [x] Review: approved at `25b2f0a` (carried from `81604c1`)" -> "- [x] Review: approved at `c11f0d0`"
Wording: Test plan: "- [ ] Verified at `<sha7>`" -> "- [ ] Verified at `<sha7>` (not verified at `c11f0d0`)"
Wording: Test plan: "- [ ] CI green at `<sha7>`" -> "- [ ] CI green at `<sha7>` (pending at `c11f0d0`)"

## My scratch boards

Both stopped with `POST /api/v1/call/server.stop` (header `X-Chantier-Board-Key: <key>`). The base board ended. The head board (`http://127.0.0.1:63731`, PID 41444) answered `200 {"ok":true,"status":200,"data":{"stopping":true,"pid":41444}}` and closed its port, but its process stayed and its `server` entry stayed in `server.json`; I then ended my own background task with `TaskStop`: PID 41444 is gone, port silent. Because that entry is still there, `work/scratch/a` is left in place (a throwaway, safe to delete); the base worktree and the other scratch folder are removed. CR-622 changes no server code.

NOT VERIFIED
