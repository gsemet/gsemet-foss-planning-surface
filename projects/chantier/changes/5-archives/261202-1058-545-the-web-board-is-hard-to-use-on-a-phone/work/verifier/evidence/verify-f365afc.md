Head: f365afcc68dd0ed93a936f6917d83c0e72eab065

# CR-545 verification (second judgment, after the restack move)

Judged at f365afcc68dd0ed93a936f6917d83c0e72eab065 (worktree clean, `git rev-parse HEAD` prints it). The
first judgment (VERIFIED at 314ae01c) was of the head before the restack. The move is a conflict-resolved rebase onto a new base
(CR-544's Home project block, CR-540's config work, and a redone Batch graph: one vertical column in
bands, no sideways scroll, a phone default tab, a first-view scroll to the In progress band).
`git range-diff 314ae01~1..314ae01 f365afcc~1..f365afcc` shows the CR's own patch changed in one hunk
only: `js/views/home.js`'s `render` (`projectBlock(state)` now first in `.blocks`, from CR-544). The base
brought changes to what the proofs run: `css/views/batch.css`, `js/views/batch-graph.js`,
`js/views/batch.js`, `js/core/router.js`, `js/core/store.js`, `js/ui/card.js`, `css/views/home.css`,
`DESIGN.md` (`git diff --stat 314ae01~1 f365afcc~1 -- <web client>`: 27 files). Every probe was therefore
run again at the new head.

Probe: `work/verifier/vprobe2.py after <kind> <outdir>` (a copy of `vprobe.py` with its JS regexes
escaped for the current Python, a wait on the History rows, and a new kind `batchmain`), phone 375x812
touch, temp copy of the fictional demo, `scripts/docs_screenshots.py`'s functions reused. Logs:
`work/verifier/runs2/`. Four screenshots kept there (opened, no user name, home folder, address or key); the
Home screenshot of the head was deleted: its new Project block shows the plan's path with the user name.

## 1. Scroll kept across a redraw (area 1) - at f365afc
- `phone` run, Triage fold at phone width, `.tri` scrolled to 289, a column body at 120: `triage fold kept {"main": true, "tri": true, "bodies": true}`, `tri` 289 -> 289, bodies [0,120,0] -> [0,120,0] (`chantier.triageFolded` = P1). The tap needed one retry in the harness (`fold tap did not register, attempt 1`), the fold registered at attempt 2.
- Batch kanban `.board` scrollLeft across a forced redraw: `{"before": [575,926,351], "after": [575,926,351,false], "kept": true}`.
- Batch Graph, the new base: it no longer scrolls sideways (`.gscroll` 349 = 349, `kept: true` at 0), so the page's own scroller is the one that matters. `batchmain` run: graph `.main` scrollHeight 1845 / client 739, first view opened by the base's own scroll to 389; I set 120, forced a redraw (`paint.forget` + store update): `{"before": 120, "after": 120, "kept": true, "scrollable": true}`; kanban `{"before": 120, "after": 120, "kept": true}`; cards `{"before": 120, "after": 120, "kept": true}`. Screenshot `runs2/f365afc-batchmain/batch-graph-phone.png`.
- Before-the-change pairs (jump to 0 at the base): carried from 314ae01 (base 55f9b451, `work/verifier/evidence/before-after.md`): the fix's "before" cannot be taken again on the new base without a worktree.

## 2. Shell: full height, bar in the flow (area 2) - at f365afc
- `phone` run: every page `appH` 739px, `appRect` 0..739, `bar` top 739 bottom 812 h 73, `token` 73px, `barPos` relative, `padB` 0px.
- Real touch scroll to the end (CDP touch events): dashboard all-projects `scrollTop 830 atEnd true lastBottom 727 lastAboveBar true` (bar top 739); inbox all-projects `scrollTop 88 atEnd true lastBottom 727 lastAboveBar true`; inbox shop-api `mainSh 747` over 739, the first touch run printed `scrollTop 0 atEnd false lastBottom 735 lastAboveBar true` (the swipe did not move it by 8 px in that run; the item is above the bar either way, `lastBottom` 735 < 739; the same page read `scrollTop 8 atEnd true lastBottom 727` at 314ae01).
- PRs and shop-api Dashboard do not overflow on the demo at 812 (`atEnd true` at scrollTop 0, last item above the bar).
- `toast vs bar {"bottom": 727, "barTop": 739, "gap": 12, "clears": true}`; `selbar vs bar {"bottom": 731, "barTop": 739, "gap": 8, "clears": true}`.
- The short 375x420 run and the real dynamic toolbar: not rerun, not showable headless; the first is carried from 314ae01 (`after-short.log`: `css/shell.css` unchanged by the move: `git diff --stat 314ae01 f365afc -- css/shell.css` empty), the second UNVERIFIED, named as a Known gap in the PR.
- `grep -n dvh css/shell.css`: `height: 100dvh;` lines 7 and 122.

## 3. Home: four tiles on one row (area 3) - at f365afc
- `home tiles`: four tiles at top 135, left 12/102/192/281, 82 x 108, texts "To review", "Waiting for you", "In grill", "Next batch"; none for "Written by the board". The Project block (CR-544) comes after the tiles, as the first of `.blocks`.
- `grep -rn "writtenTile\|home.written" js/`: no match. `home.js:65`: `export const TILES = [reviewTile, waitingTile, grillTile, nextTile];`.

## 4. Triage (area 4) - at f365afc
- `triage at load`: `.main` 739 = 739 (no page scroll), `.tri` 448; `sticky heads while column body scrolled 120`: column head `sticky`, lane heads P1..P4 `sticky`, `bodyScrollTop` 120; last column: two lanes of 207 px, `ovf auto`, touch scroll `[{"lane":0,"overflow":91,"scrollTopAfterTouch":45},{"lane":1,"overflow":290,"scrollTopAfterTouch":45}]`. Screenshots `runs2/f365afc-phone/triage-scrolled-phone.png`, `triage-last-column-phone.png`.
- Desktop 1400x860 (`desktop` run): `.main` 860 = 860, `.tri` 642, columns scroll in themselves, lane heads at the top after a body scroll of 150 (`laneHeads [0,326,774,826]`), fold keeps `body2` 150, `main` 0.

## 5. History (area 5) - at f365afc
- Phone, day / week / month: chronological `viewH 673` (base 968), switch `Chronological` pressed + `By state`; by state `viewH 706`, groups `merged 1`, `PR opened 4`, `pref state`, `url ?p=shop-api&v=history`; after `page.reload` pressed stays `state`; after a period chip stays `state`; switched back: pref `chronological`, groups 0, days 1. Screenshot `runs2/f365afc-history/history-by-state-phone.png`.
- Note: the first load of History on a cold board painted `Loading...` for the run's first page (harness read the page before the answer came: `history day chronological {"viewH": 645, "title": null, "kinds": 0, "switch": []}`, twice in `f365afc-history-r1.log`/`-r2.log`); with a wait on the rows it came in 0.2 s and every number above is the second run (`f365afc-history.log`). The same first-load read had not stuck at 314ae01; not a defect of this CR's code that I could show (history.js, history-view.js, the i18n files are unchanged by the move), recorded here for the Driver.
- Four groups and order, on the labelled synthetic frame only (`groups4` run): `groups [["merged 1",1],["PR opened 4",4],["dropped 1",1],["Releases 1",1]]`, rows time-descending in each; with the PR opened chip off `["merged 1","dropped 1","Releases 1"]`; row attributes `h-open-c:CR-141`, `h-open-h:CR-900`, `h-open-h:v1.4.0`. The demo holds no dropped or release event: proven on the injected frame only.

## 6. Tests and checks - at f365afc
- `uv run --no-sync --project C:/Users/gaeta/Projets/chantier pytest -q -p no:cacheprovider skills/chantier/scripts/cli/tests/test_board_phone.py skills/chantier/scripts/cli/tests/test_board_design.py skills/chantier/scripts/cli/tests/test_board_history_client.py` -> `51 passed in 1.21s`.
- `just check` in the worktree: `3310 passed, 39 skipped in 163.00s (0:02:43)`, `release-notes ... ok`, exit 0 (`work/verifier/runs2/just-check-f365afc.log`).
- DESIGN.md at the head holds the CR's rules: "A redraw keeps the place" (line 51), "The shell's height" (line 59), sticky heads and two halves (line 81), History switch, groups, `historyView` preference and phone layout (lines 519-528), and the base's graph sections beside them (`grep -n` on the file).

## 7. CI and gates (cited) - at f365afc
- `gh pr checks 524` at headRefOid f365afcc68dd0ed93a936f6917d83c0e72eab065: just check ubuntu SUCCESS, windows SUCCESS, just eval-dry-run ubuntu SUCCESS, just scenario ubuntu SUCCESS; just check macos IN_PROGRESS when I read it (not a claim of mine).
- Long gate waived (O-11, stack; validated by CR-548, `gate:` line of the brief): none run.

## 8. The PR's description at the head - FAILS
`gh pr view 524 --json body`:
- Its screenshots are captioned `314ae01` ("Screenshots after the change ... at `314ae01`", seven captions), and no line says they are carried from 314ae01 with a reason; the head is f365afc, after a conflict-resolved move, not a clean rebase. The spec's evidence requires the captions to carry the head's SHA.
- Its Deliverables row "Batch graph, a data redraw | graph scroll 150 -> 0 | 799 -> 799 (kept)" claims a horizontal graph scroll that the base's new graph no longer has (`.gscroll` 349 = 349 at the head; the graph is one vertical column). The row is not true at this head. Measured at the head: `.main` 120 -> 120 on the graph, kanban and cards tabs (section 1).
- Its Home screenshot is of Home before CR-544's Project block; at the head Home shows that block under the tiles (and the plan's path, with the user name, in a screenshot taken here), so a new Home image has to be made with the path not shown.
These are fixable in the description; the code and tests at the head hold (sections 1 to 7).

## Cannot be shown
A real phone's dynamic browser toolbar (`100vh` against the visible height): the Known gap of the PR.

NOT VERIFIED
