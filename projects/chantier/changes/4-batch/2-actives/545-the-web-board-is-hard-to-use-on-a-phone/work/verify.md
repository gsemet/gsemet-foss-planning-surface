Head: 314ae01c3bdddd1b4cda3bbf7154e79aec17650b

# CR-545 verification

All claims judged at 314ae01c3bdddd1b4cda3bbf7154e79aec17650b (the worktree, clean; `git rev-parse HEAD`
prints that SHA), phone 375x812 touch run of `vprobe.py` (`work/verifier/vprobe.py`) on a temp copy of
the `docs/demo` fictional demo, reusing `scripts/docs_screenshots.py`'s functions. The "before" is
the base 55f9b451. Logs: `work/verifier/runs/`. Pairs: `work/verifier/evidence/before-after.md`.
Command for each: `uv run --script vprobe.py after <phone|short|history|desktop|scan|groups4> <outdir>`.

## 1. Scroll position kept across a redraw (area 1) - at 314ae01
- Triage fold at phone width with `.tri` scrolled to 289 and a column body at 120: after the fold
  (`chantier.triageFolded` = P1): `triage fold kept {"main": true, "tri": true, "bodies": true}`, `tri` 289, bodies [0,120,0].
  Before (55f9b451): `"tri": false`, `.tri` 289 -> 0.
- Batch kanban `.board` scrollLeft across a forced redraw: after `{"before": [629,1014,385], "after": [629,1014,385], "kept": true}`; before `after: [0,...] kept false`.
- Batch graph `.gscroll`: after 799 -> 799 kept true; before 799 -> 0.
- The fold tap needed a retry in the harness (a tap right after a screenshot is swallowed); noted, the fold did register.

## 2. Shell: full height, bar in the flow (area 2) - at 314ae01
- `shell inbox/prs/dashboard ...`: `appH` 739px, `appRect` 0..739, `bar` top 739, bottom 812, h 73, `token` 73px, `barPos` relative, `padB` 0px, so `.bnav` height equals `--bar-height`.
  Before: `appH` 812px, `barPos` fixed, token 62px vs bar 73.
- Last item above the bar after a real touch scroll to the end (by touch, CDP touch events, not by assigning scrollTop): dashboard all-projects `scrollTop 830 atEnd true lastBottom 727 lastAboveBar true` (bar top 739); inbox all-projects `scrollTop 88, lastBottom 727, lastAboveBar true`.
- A short viewport 375x420 was also run (`after-short.log`), same result.
- Caveat: the demo's PRs and shop-api Dashboard do not overflow at 812 (`atEnd true` at `scrollTop 0`); shop-api Inbox overflows by 8 px (747 vs 739) and ends above the bar (727). Before, headless, the last item was also above the bar: the base does not visibly fail this check here. The dynamic toolbar (the cause) is not showable in headless Chromium: UNVERIFIED, named as a Known gap in the PR.
- `toast vs bar {"bottom": 727, "barTop": 739, "gap": 12, "clears": true}`; `selbar vs bar {"bottom": 731, "barTop": 739, "gap": 8, "clears": true}`. Before: gap 1 and -3 (the selection bar overlaps).

## 3. Home: four tiles on one row (area 3) - at 314ae01
- `home tiles`: four tiles, all at top 135, left 12/102/192/281, 82 x 108 each, texts "To review", "Waiting for you", "In grill", "Next batch"; the "Written by the board" tile is gone. Before: five tiles 171 x 109 in two columns. Screenshot `evidence/home-phone.png`.
- `git diff 55f9b451 HEAD -- css/views/home.css js/views/home.js`: `TILES = [reviewTile, waitingTile, grillTile, nextTile]`, `writtenTile` and its `countOf` import removed.
- Desktop Home's page height 1335 -> 1227 (the removed tile; per spec).

## 4. Triage: bounded height, sticky heads, last column's halves (area 4) - at 314ae01
- `triage at load`: `.main` 739 = 739 (no page scroll), `.tri` 448. Before: `mainSh` 1674, `.tri` 1321.
- `sticky heads while column body scrolled 120`: `columnHead pos sticky`, four lane heads `sticky` (P1, P2, P3, P4), `bodyScrollTop` 120. Before: all `static`, `bodyScrollTop` 0. Screenshot `evidence/triage-sticky-heads-phone.png`.
- `last column`: two lanes of 207 px each (Running batch, Next batch), `bodySh` 240 / 366 over `bodyCh` 149 / 76, `overflow auto`; touch scroll: `[{"lane":0,"overflow":91,"scrollTopAfterTouch":45},{"lane":1,"overflow":290,"scrollTopAfterTouch":45}]`. Before: lanes 643 px, overflow 0, no scrolling. Screenshot `evidence/triage-last-column-phone.png`.
- Desktop 1400x860 (`after-desktop.log`): `.main` 860 = 860, `.tri` 642, columns scroll in themselves (bodySh 732/1215/632 over 584/584/632), lane heads stay at the top after a body scroll of 150 (`laneHeads [0, 326, 774, 826]`), a fold keeps `body2` 150. Before the CR the desktop Triage page was 1491 tall with no inner scroll; the spec says one rule serves both widths where it can.
- Desktop Batch kanban (`board [688, 688, 1172]`, `main [1490, 860]`) and graph identical before and after.

## 5. History (area 5) - at 314ae01
- Phone day view chronological: `viewH 673` (before 968), switch `Chronological` pressed / `By state`; by state: `viewH 706`, groups `merged 1`, `PR opened 4`, pref `state`, url `?p=shop-api&v=history`. Screenshots `evidence/history-chronological-phone.png`, `evidence/history-by-state-phone.png`.
- Same for the week and month periods (`hp=week`, `hp=month`): 673/706, groups merged 1, PR opened 4.
- Persistence: after `page.reload`, pressed stays `state`, groups `merged 1`, `PR opened 4`; after a period chip click it stays `state`; switching back sets pref `chronological`, groups 0, days 1 (`historyView` device preference).
- Empty groups not drawn: the demo has only merged and PR opened events, so only those two groups are drawn (`dropped` and `Releases` absent).
- Four groups and order: the demo has no dropped or releases events, so this is shown only by a clearly labelled synthetic WebSocket frame injection in the test page (`after-groups4.log`): `groups [["merged 1",1],["PR opened 4",4],["dropped 1",1],["Releases 1",1]]`, rows time-descending within each; with the PR opened chip filtered off: `["merged 1","dropped 1","Releases 1"]`. The demo itself covers no releases or dropped event: proven on the injected frame only.
- Before: no switch (`"switch": []`), `viewH 968`.

## 6. Tests - at 314ae01
- `uv run --no-sync --project C:/Users/gaeta/Projets/chantier pytest -q -p no:cacheprovider skills/chantier/scripts/cli/tests/test_board_phone.py skills/chantier/scripts/cli/tests/test_board_design.py skills/chantier/scripts/cli/tests/test_board_history_client.py` -> `51 passed in 0.43s`. (Red-before was not run; not required.)

## 7. Gates and CI (cited) - at 314ae01
- Brief facts: `before first push at 314ae01: just check: pass`; `just eval-dry-run: pass`.
- `gh pr checks 524`, run by me: just check macos, ubuntu, windows pass; just eval-dry-run (ubuntu) pass; just scenario (ubuntu) pass. headRefOid 314ae01c3bdddd1b4cda3bbf7154e79aec17650b (brief).
- Long gate waived (O-11, stack; validated by CR-548): no long gate run.

## 8. Screenshots (floor rule 8)
Six images from the fictional demo copy, in `<CR folder>/evidence/`; each opened as an image: no username, home folder, network address or key. Captions (head 314ae01):
- home-phone.png: Home at 375x812, four attention tiles on one row (314ae01)
- triage-sticky-heads-phone.png: Triage, column and lane heads sticky while a column scrolls (314ae01)
- triage-last-column-phone.png: Triage last column in two scrolling halves (314ae01)
- history-chronological-phone.png and history-by-state-phone.png: History day view, both views (314ae01)
- dashboard-bottom-phone.png: Dashboard scrolled to its end, last card above the bar (314ae01)

## Cannot be shown
A real phone's dynamic browser toolbar (the `100vh` jump), so "no jump with `100dvh`" is judged by the computed `.app` height and the bar in flow only. This is the PR's own Known gap and does not change the verdict.

VERIFIED
