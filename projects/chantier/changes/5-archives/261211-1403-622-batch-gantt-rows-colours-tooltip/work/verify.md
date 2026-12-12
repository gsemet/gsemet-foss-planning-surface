# CR-622 verification

Head: a8be038ac9e78d14662327e11a06cb93ce1030b5

Base: `d7c924c74cb9e6f9612e9c2021f935513447e8dc` (`origin/main`). `<work>` is the CR's `work/`, `<tests>` is `skills/chantier/scripts/cli/tests`, `<web>` is `skills/chantier/scripts/cli/src/chantier/clients/web`. Images and captions: `verifier/evidence/before-after.md`.

Move since the last judgment (`c11f0d0`, base `7fd0c72`): `git range-diff 7fd0c725..c11f0d02 d7c924c7..HEAD` shows the first commit changed in diff context only (`DESIGN.md`), the second identical, and one new commit `a8be038` (round 3: `batch-gantt.css` line 1 rules, one `DESIGN.md` sentence, one test). The base brought a merged change that lets a study end with a PR: in the web client, study words, the time card's and the Timeline's step names, and a "study" step kind in `board/times.py`; no Gantt file.

Browser probes at `a8be038`: `verifier/serve.py` served the demo on its own port (`--port 0 --stop-idle`) from a scratch copy with no origin; `narrow.py`, `laptop.py`, `phone.py`, `chip.py` drove it with Playwright (Chromium, clock `2026-06-18T10:30:00Z`). No board of the user's was touched.

## Claims proved

### A. The CR chip and the PR number always show whole (failed at `c11f0d0`, now fixed)
`a8be038`. `uv run --script verifier/narrow.py <url> evidence`: ids CR-622/#648 and CR-1234/#1234, all 13 state words, EN and FR, on the 5 rows with a PR, at 375x812 (220 px column) and 1400x860 (240 px), 130 cases each.
Output, in all four runs: `max chipCut 0 max prCut 0 max overlap 0 max wordOver 0 max prPast 0 max headOver 0 page overflow 0`; line 1 16 px, rows 49 to 50 px; state icon 14 px before and after. The state word gives way: ellipsised (`text-overflow: ellipsis`) by up to 19 px (EN phone, "ready to merge"), 27 px (FR phone, "prête localement"), 0 (EN laptop), 7 px (FR laptop). Real render from an edited snapshot (CR-1234, #1234, ready locally): `chipCut=0`, `pr=#1234 cut=0`, badge `title` equal to the full word. Image: `evidence/after/batch-gantt-phone-long-id-fr.png` ("CR-1234", "prête loc...", "#1234", all inside the column). `chip.py`: CR-622 with #648, "ready to merge" and "prête localement": chip 48 px of 48 needed, text past its box 0.

### 1. Rows are two lines, shorter, with the four elements
`a8be038`. `laptop.py` at 1400x860.
Output: every row 49 to 50 px (the base's card 61 px, carried from `c11f0d0`: the base's Gantt files are unchanged); line 1 CR chip, state badge, PR link (none for a CR with no PR); line 2 the title with an ellipsis and its full text in `title`; no folder chip, no side border, no card.

### 2 and 4. A bar has its Timeline lane's colour; the PR link takes the link token
`a8be038`. `laptop.py`, computed colours, Gantt against Timeline lanes.
Output: CR-141, 142, 143, 144, 145, 146 and 149 `SAME` ink on both tabs. Closed segment: tint fill; open segment: `hatch-lN`. End mark `rgb(42,122,85)` (`--state-merged`), crosses `rgb(163,167,175)` (`--state-queued`). Every PR link `rgb(29,92,99)` (`--link`), `target=_blank`, `rel=noopener`.

### 3. A started CR with no lane takes the neutral ink
`a8be038`. `laptop.py`, snapshot with CR-142 and CR-145 removed from `timeline.lanes`, then with no `timeline`.
Output: class `nolane`, ink `rgb(134,138,148)` (`--ink3`), fill `rgb(236,236,239)` (`--line`), `hatch-nolane`.

### 5. The tooltip on a laptop
`a8be038`. `laptop.py`.
Output: 0 SVG `<title>`; one `role=tooltip` element. Hover on all 17 parts: `OK` (CR, state word, span, "Lasted X"; the end mark "CR-141 merged", "Ended 09:12", no length; the cross "Not started"), inside the window and the Gantt's box. It closes on a move to an empty area, out of the Gantt, and on a click elsewhere; a click on a part opens it and no panel; it stays on the same part across a resize redraw; it works zoomed.

### 6. Rows, PR links, keyboard
`a8be038`. `laptop.py` and `narrow.py`.
Output: a click on the title, badge or chip, Enter and Space open the CR's panel and no tab; a click on the PR number, Enter on it, and Tab to it then Enter open a new tab and no panel. At 375x812 a tap on the title, state word or chip opens the panel; a tap on the PR number opens a tab and no panel. The SVG is `aria-hidden` with nothing focusable; the tab order holds rows and PR links only.

### 7. The tooltip on a phone, and the French words
`a8be038`. `phone.py` and `chip.py`, 375x812, touch.
Output: column 220 px, no page overflow; a tap on a segment, the end mark and a cross opens the right tooltip inside the window and the box, no panel; a tap on the hint line or an empty time area closes it; it closes when its part goes under the labels (`chip.py`: `part right 152 labels right 233 tooltip None`). The hint says hover or tap, in English and French. French tooltip words: "Durée : 1 h 53", "09:58 – maintenant", "Terminé à 09:12", "Pas commencé".

### 8. A live redraw never leaves the tooltip on a part that is gone
carried from `c11f0d0`: round 3 and the rebase change neither `batch-gantt.js` nor `batch-gantt-tip.js`, and the base's `board/times.py` change touches round and step names, not segments or lane units. `redraw.py`: the tooltip shows the new part under the pointer, closes on a touch page, or stays on another part.

### 9. Tests, gate, CI, review
`a8be038`.
- `uv run --locked --project <worktree> python -m pytest <tests>/{test_board_gantt_web,test_board_design,test_board_graph_arrows,test_board_pan_web,test_board_timeline_web}.py -q`: `94 passed`.
- The round 3 test run on `c11f0d0`'s sheet (`git show c11f0d0:<web>/css/views/batch-gantt.css`): `FAIL {'min-width': '0', 'overflow': 'hidden'}`; on `a8be038`'s: `pass`.
- Long gate: `<work>/gates/20261211-141935.log`, first line `... head a8be038ac9e78d14662327e11a06cb93ce1030b5`, last `result: pass at a8be038...` (`just scenario`, Windows); `handoff CR-622` shows `[x] long gate passed`.
- `gh pr checks 648` at head `a8be038` (`gh pr view` `headRefOid`): all eight `pass` (`just check` ubuntu, windows 1/2 and 2/2, macos 1/2 and 2/2; `just eval-dry-run` ubuntu and windows; `just scenario (ubuntu-latest)`).
- Review: `log CR-622` has "r3 approved at c11f0d0, committed as 2419398"; `git patch-id --stable` of `2419398` and `a8be038` is the same (`a1c80a48...`), so the rebase carried the approved patch.

### 10. The new test file fails on the base's files
carried from `25b2f0a` (base `7fd0c72`: `11 failed`): the merged base change adds nothing to the Gantt that those assertions read.

### B. The description's claims about the code
`a8be038`. Summary, Deliverables, Blast radius, Autonomous decisions, Human decisions, Changes and Impacts hold against `git diff d7c924c7..a8be038` and claims 1 to 7 and A. "No server, protocol, record or CLI change": `git diff --stat` lists only the web client, `docs/web-board.md` and tests. "passed the linter's file size limit": `biome.json` `noExcessiveLinesPerFile` 300, `wc -l` 269 + 107. The end mark, cross, hover and tap decisions are the Chief of Staff's in `02-answers.md`, the row layout and colours the user's. `docs/web-board/batch-gantt-pc.png` is unchanged by the diff.

### C. The description as posted (description pass, no browser run, no tests, no new capture)
`a8be038`.
- `gh pr view 648 --json body,headRefOid,title`: `headRefOid` `a8be038ac9e78d14662327e11a06cb93ce1030b5`, equal to the worktree's `git rev-parse HEAD`. Title matches the diff. `diff` of the posted body and `work/pr-body.md` (CR stripped): one trailing empty line only.
- Renders: `gh api ... pulls/648` with `Accept: application/vnd.github.full+json`, `body_html`: all sections, the fold, six task boxes and six images; no empty section.
- Images: `curl -sSL <attachment> | sha256sum` for the six: each `200 image/png`, and the first 16 hex digits equal those of `evidence/before/batch-gantt-pc.png`, `after/batch-gantt-pc.png`, `before/batch-gantt-phone.png`, `after/batch-gantt-phone.png`, `after/batch-gantt-tooltip-frame.png`, `after/batch-gantt-phone-tooltip.png`, in the body's order.
- The look: the six files opened: fictional `shop-api` demo, no username, no home folder. Pairs captioned with both SHAs, in Deliverables.
- Facts: no `UNVERIFIED` claim and no pair left uncaptured (`before-after.md`); the three Known gaps hold (claims A, 1 to 7, B); no `issue:` line in `STATUS.md` or `01-intent.md` (`grep -i issue`: nothing); decisions match `02-answers.md`.
- Test plan: tests (claims 9 and 10), local gate (claim 9), evidence, Verified (`log CR-622`: `verdict result=VERIFIED head=a8be038...`), CI (`gh pr checks 648`: all eight `pass`), Review (`log CR-622`: `r3 approved at c11f0d0, committed as 2419398`, then `r3 head a8be038`; same patch id, claim 9).

Wording: Test plan: "(carried from `2419398`)" -> "(carried from `2419398`: the rebase kept the same patch)"
Wording: Test plan: "seen at `25b2f0a`; it passes at `a8be038`" -> "seen at `25b2f0a`, carried since the later base change adds nothing these assertions read; it passes at `a8be038`"

## My scratch board

Stopped with `POST /api/v1/call/server.stop` (header `X-Chantier-Board-Key: <key>`) at `http://127.0.0.1:62793`: `200 {"ok":true,"status":200,"data":{"stopping":true,"pid":50028}}`. The port closed but the process stayed and its `server` entry stayed in the scratch `server.json` (as at the last judgment, PID 41444 then); I ended my own background task with `TaskStop`: PID 50028 gone, port silent. `work/scratch/b` and the earlier `work/scratch/a` are removed (both PIDs gone). CR-622 changes no server code.

VERIFIED
