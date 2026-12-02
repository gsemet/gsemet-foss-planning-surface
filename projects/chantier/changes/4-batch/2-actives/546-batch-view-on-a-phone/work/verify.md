# CR-546 verification

Head: 0c1d4ee819f82c49a9f575cc7b97180869a90f31

Base compared: fd348eb2a5b5ca688bc0654aae5ed4f11c8a0777 (origin/main, a detached worktree `batch-33-CR-546-base`, left in place: it holds an untracked `.venv`).

How: `work/verifier/shoot.py` (mine; it imports the helpers of the worktree's own `scripts/docs_screenshots.py`: demo copy in a temp folder, `chantier serve` on loopback, clock fixed, surface path faked), Chromium via Playwright, a fresh context per case, the demo's `shop-api` batch patched in the temp copy only (CR-142 made merged, CR-147 made a queued CR that waits for nobody so the batch's "next" tag shows). The batch then holds: Finished CR-141 CR-142; In progress CR-144 CR-145 (burst) CR-143 CR-149 CR-146 (blocked); Coming CR-147 (next) CR-148. Never aimed at the live planning folder.
Commands (output kept in `work/verifier/after-run.txt` and `before-run.txt`; every number below is quoted from them):
`uv run --script work/verifier/shoot.py C:/Users/gaeta/Projets/chantier.worktrees/batch-33-CR-546 after 0c1d4ee evidence`
`uv run --script work/verifier/shoot.py C:/Users/gaeta/Projets/chantier.worktrees/batch-33-CR-546-base before fd348eb evidence`
Images: `evidence/` of the CR folder (copy in `work/verifier/evidence/`), named `<before|after>-<sha7>-<width>-<state>.png`. Captions: files named `before-fd348eb-*` are the base build at fd348eb; `after-0c1d4ee-*` the head at 0c1d4ee. All opened and checked: demo data only, no user name, home folder, network address or key (the board's surface path is the faked `/home/demo/...`; no address bar is captured).

## Structure tests, at 0c1d4ee

Claim: the two test files pass. Judged at 0c1d4ee.
`uv run --locked --group dev pytest -q skills/chantier/scripts/cli/tests/test_board_graph_arrows.py skills/chantier/scripts/cli/tests/test_board_design.py` -> `43 passed in 1.98s`.

Claim: the old machinery is gone and the new keys exist. Judged at 0c1d4ee.
`grep -rnE "orderLevels|gbar|\.lvl|lvlh|toggleFold|fold_merged|fold_cancelled|fold_show|fold_hide|batch\.no_dep|batch\.level|graph-level"` over the web client: the only hits are the Griller's own `.gbar` (css/griller.css, js/panel/griller.js) and the Triage's own `toggleFold` (js/triage/fold.js), other features; none in the batch graph, `semantics.js`, `chip.css`, the i18n files. `batch.fold_abandoned` kept (`en-batch.js`, `fr-batch.js`, used by `batch.js` `droppedSub`). `en.js`/`fr.js` lines 203-205: `batch.band_finished` Finished/Terminés, `band_progress` In progress/En cours, `band_coming` Coming/À venir. `TABS[0]` is no longer used as a default tab (only `DASH_TABS[0]` remains).

Claim: CI at the head. Judged at 0c1d4ee.
`gh pr checks 525`: just check macos/ubuntu/windows pass, just eval-dry-run pass, just scenario (ubuntu-latest) pass (run 46815205178); `gh pr view 525` headRefOid 0c1d4ee819f82c49a9f575cc7b97180869a90f31, OPEN, draft=true. I did not rerun `just check` or `just eval-dry-run` (the Driver's pass is in the brief's notes and CI is green; the macos run was a re-run after the order-dependent `test_reload_rules.py` flake the notes name, not this CR's). Long gate waived (O-11, stack): none run.

Claim (7): the diff touches only the web client, its tests, docs/web-board.md and scripts/docs_screenshots.py. Judged at 0c1d4ee.
`git diff --name-only origin/main`: docs/web-board.md, scripts/docs_screenshots.py, and under `skills/chantier/scripts/cli/src/chantier/clients/web/`: DESIGN.md, css/components.css, css/components/card.css, css/components/chip.css, css/tokens.css, css/views/batch-gantt.css, batch-graph.css, batch-prs.css, batch.css, js/core/router.js, js/core/store.js, js/i18n/en.js, fr.js, js/model/semantics.js, js/ui/card.js, js/ui/parts.js, js/views/batch-graph.js, js/views/batch.js; and `skills/chantier/scripts/cli/tests/test_board_graph_arrows.py`. Nothing else (21 files under the CLI, plus the two others). `origin/main` is still fd348eb, the merge base.

## Phone, 375x812, fresh context, no `t=` (claim 1). Judged at 0c1d4ee

Images: `after-0c1d4ee-phone-open.png` (the opening view), `after-0c1d4ee-phone-top.png` (scrolled to the top), `after-0c1d4ee-phone-full.png` (window made 2600 tall: the whole page). Before: `before-fd348eb-phone-open.png` (title row, 2x2 tiles with sub-lines and meter, PR column first), `before-fd348eb-phone-full.png`, `before-fd348eb-phone-graph-tab.png`.
- Graph tab open with nothing kept: `[phone] opening STATE ... "tab": "graph"` (before: `"tab": "kanban"`, `tops [176, 297]`, i.e. two rows of tiles; `docOverflowX: true`).
- Four tiles in one row: `4 tiles, tops [-321]` (one `top` for the four; the page is scrolled by 493 when measured); tile boxes 12-94, 102-184, 192-273, 281-363.
- No sub-line or meter: `tiles with sub-line visible: []; with meter visible: []` (before: sub-lines visible on all four, the Spent meter visible).
- Open tab right below the tiles: `tab bar top -243 vs tiles bottom -255` (12px gap).
- Page opened on In progress, fully visible: `scrollTop 493, headBottom 50, navTop 739, progressHeadingTop 70, progressHeadingBottom 85` and `In progress heading fully visible below the sticky bar and above the bottom bar: True`.
- PR column below the graph: `gcol [12, -243, 363, 750]`, `prs [12, 770, 363, 1249]` (its top is under the graph column's bottom; before, `prs` was above `gcol`).
- Card without folder chip and footer, with the rest: per node, `chipVisible false` on all nine (the `.card-drop` chip, text 3-done / 2-actives / 1-pending, hidden); `metaVisible false` for the open CRs (CR-144 r2/3 PR $11.60 hidden), while the merged CR-141 keeps `["merged 1 h ago", "Long gate: passed a1f03c9"]` and CR-142 `["merged 50 min ago"]` and loses `r2/3 PR $` (the rounds, PR, cost items); `next: "next to start"` on CR-147; `folderLabel` set on all nine (shown, truncated by the row when the next tag shares it: "ad..." on CR-147, see `after-0c1d4ee-phone-open.png`); `burst: true` on CR-144 and CR-145; badge, title true, `step: true` where a step exists (CR-144, 146, 145). Card heights 60-111px.
- No horizontal scroll: `gscrollOverflowsX false`, `docOverflowX false`; graph width 349 (the phone's column).

## Both widths: bands, arrows, light (claim 2). Judged at 0c1d4ee

- Bands in order, Finished unfolded, no fold chip and no levels, phone: `bands: finished (Finished): CR-141, CR-142 | progress (In progress): CR-144, CR-146, CR-149, CR-143, CR-145 | coming (Coming): CR-147, CR-148`, tops -195, 70, 525; `gbar false, lvl false`. Desktop `node` list has the same bands.
- Arrows only between unfinished CRs, same on phone and desktop: `arrows: CR-143>CR-145, CR-145>CR-148, CR-146>CR-148` (the reduction; CR-141 and CR-142 are waited for by CR-148 but no arrow touches them); `arrows leaving a finished CR: []; arrows entering a finished CR: []`; `heads (data-to): ["CR-145", "CR-148"]`.
- Lane beside the column, non-neighbour arrows crossing no card: CR-145>CR-148 (CR-147 between) and CR-146>CR-148 (several between); `arrows crossing a card: []` (200 points per path tested against every other card's rectangle, both widths); `laneRightOfCards: true` for each.
- A tap lights all the waits of CR-148 (waits for CR-141, 142, 143, 145, 146), the finished ones as cards, no arrow to them. Phone, a real touch tap, the light read at each event: `pointerdown` and `mouseover`: nothing lit; `click`: `CR-141:hl CR-142:hl CR-144:dim CR-146:hl CR-149:dim CR-143:hl CR-145:hl CR-147:dim CR-148:-`, `arrowsLit ["CR-145>CR-148","CR-146>CR-148"]`. The tap then opens the CR's file panel (`after-0c1d4ee-phone-tap-panel.png`) and the light clears with it, as before; so the lit pictures use a hover (the same light, `lit after a hover` prints the same cards and arrows): `after-0c1d4ee-phone-lit-tall.png` (375x1300, so the Finished band is in view) and `after-0c1d4ee-phone-lit.png`. Desktop hover: same cards and arrows, `after-0c1d4ee-pc-lit-tall.png` (1400x1500) and `after-0c1d4ee-pc-lit.png`.

## Desktop, 1400x860 (claim 3). Judged at 0c1d4ee

Images: `after-0c1d4ee-pc-kanban-default.png`, `after-0c1d4ee-pc-graph.png`, `after-0c1d4ee-pc-graph-full.png`, `after-0c1d4ee-pc-lit-tall.png`, `after-0c1d4ee-w1800-graph.png`, `after-0c1d4ee-w1024-graph.png`. Before: `before-fd348eb-pc-kanban-default.png`, `before-fd348eb-pc-graph.png` (levels left to right, "2 merged" chip, cut cards), `before-fd348eb-pc-graph-full.png`, `before-fd348eb-w1800-graph.png`, `before-fd348eb-w1024-graph.png`.
- Kanban is the default: `[pc] default tab with no t= and nothing kept: kanban`.
- Four tiles with sub-lines and meter, PR column on the right: `kpi tiles 4, sub-lines visible ['Slots','Working','Handed back ready','Spent'], meters visible ['Spent']`; `PR column box [988, ..., 1368] (right of the graph column: True)` (graph column 280-968).
- Full card: desktop `node` lines: `chipVisible true` (folder chip), `metaItemsVisible ["r2/3","PR","$11.60"]` and the merged CR's `["r2/3","PR","$6.82","merged 1 h ago","Long gate: passed a1f03c9"]`, `next` tag, burst.
- Column width: at 1400 the graph is 686px wide (`graph width 686`), filling its grid column beside the 380px PR column, under the cap. The cap is seen at 1800x900: `graph box [464, 1184] width 720; gcol-centre 824.0 graph-centre 824.0` (centred in its column, 720px). At 1024x768: width 710, centred (636.0 both).
- Non-neighbour arrows in the lane, crossing no card: see the previous section (`[pc] arrows crossing a card: []`), `after-0c1d4ee-pc-graph-full.png`.
- Note (the PR text says it): at 1100px or less the PR column goes below the open tab (1024x768: PR column `[280, 986, 992, 1408]` under the graph column; before, at 1024 it was on the right). The spec says the layout is phone-only (760px); this is a stated deviation of the PR (its description names it, with its reason: the graph column beside the 380px column shrank to 100-150px). At 1400 the column is on the right as required.

## Scroll behaviour (claim 4). Judged at 0c1d4ee

Printed `scrollTop` of `.main`, the scroller; `Element.prototype.scrollIntoView` counted after the opening; phone and desktop (desktop opened on `t=graph`).
- Opening: `[phone] after the first show of the Graph: scrollTop 493 (nonzero: True)`; `[pc] ... scrollTop 507`.
- The user scrolls to 40, then (phone / desktop):
  - (a1) data refresh (batch.json heartbeat and spent, `$63.50` shown): `40 -> 40` / `40 -> 40`.
  - (a2) a CR changing state, CR-147 (phone queued -> working; desktop working -> queued, the band changed each time: `bands before ... coming:CR-147,CR-148`, `bands after ... progress:...CR-147...| coming:CR-148`, and the reverse): `40 -> 40` / `40 -> 40`.
  - (b1) resize height: `40 -> 40` / `40 -> 40`; (b2) rotation 375x812 -> 812x375 / 1400x860 -> 860x1400: `40 -> 40` / `40 -> 40`; (b3) back: `40 -> 40` / `40 -> 40`; same with `overflow-anchor: none` (b4): `40 -> 40` / `40 -> 40`.
  - (c) Kanban then Graph again: `(c1) on Kanban ... scrollTop 40`, `(c2) back on Graph ... scrollTop 40` (no second scroll to In progress; the heading sits at 523 / 537, out of the user's place).
  - `scrollIntoView calls since the opening: 0` on both.
- From the opening position (the Chromium scroll anchoring case the coder saw): phone 493, rotated to 812x375: 493, back: 493. Desktop 507, rotated to 860x1400: **587**, back: 507. With `overflow-anchor: none` on `.main` the same desktop rotation stays at 507 while rotated (`while rotated to 860x1400: scrollTop 507`) and after. So the +80 while rotated is the browser's scroll anchoring (the layout above the anchor changes: the PR column moves under the tab at 1100px or less), not the page, which called `scrollIntoView` 0 times after the opening and has no other scroll code; scrollTop returns to 507 on rotating back. On the phone it did not appear in this run.
- No CR in progress: bands `["finished", "coming"]`, `STATE scrollTop 0` on a phone (no scroll).
- Opening scroll once: it called `scrollIntoView` once at the opening (code in `js/views/batch.js` `openOnProgress`, guarded by `opened`, a no-op when the band is already in view).

## Gantt tab and a closed batch's record (claim 5). Judged at 0c1d4ee

- Gantt, both widths: `Gantt: {"svgChildren": 52, "rows": 10, "segments": 47, "arrowPaths": 7, "tab": "gantt"}` (the Gantt keeps every declared wait: 7 arrows, including CR-142>CR-143 whose CR is finished); `after-0c1d4ee-pc-gantt.png`, `after-0c1d4ee-phone-gantt.png`.
- Closed record, the demo's `mobile-app` batch-01, `t=graph`, both widths: `closed record batch-01 (mobile-app): {"tab":"graph","bands":["finished:CR-31,CR-32"],"nodes":2,"arrows":0,"figures":4}`; `after-0c1d4ee-phone-record.png`, `after-0c1d4ee-pc-record.png` (Finished band, two merged cards, no arrows).

## Default-tab rule (claim 6). Judged at 0c1d4ee

`[phone, kept tab kanban]` -> kanban; `[phone, kept tab gantt, address t=graph]` -> graph; `[phone, kept kanban, address t=gantt]` -> gantt; `[phone, nothing kept, address t=gantt]` -> gantt; `[phone, nothing kept, no t=]` -> graph; `[pc, nothing kept, no t=]` -> kanban; `[pc, kept tab graph, no t=]` -> graph; `[pc, kept tab gantt, address t=cards]` -> cards. The kept tab wins over the width's default and `t=` wins over both. (Known gap, in the brief: a device that already kept kanban stays on it.)

## Not judged / limits

Chromium emulation only (no real touch device or browser rotation); `just check` and `just eval-dry-run` not rerun by me (CI green at the head); long gate waived (O-11). The PR is a draft (`isDraft: true`). Windows Proactor "connection reset" lines in `after-run.txt` are Playwright's teardown noise on this machine, not the board's.

VERIFIED
