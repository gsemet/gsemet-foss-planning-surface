# Verify CR-644 (PR 672)

Head: f4205e88bc82d4e09052b730183265fa5864fd6a

All claims judged at f4205e88 (7: f4205e8). Probe: `verifier/probe_batches.py` (Playwright Chromium on the capture script's own copy of the demo, a temp folder, docs/demo untouched; log `verifier/probe_batches.last.log`, 29 lines PASS, `ALL PASS`). Windows were 1160x520 (two columns overflow the row, page width above 760 so no snap) and 375x812 phone; the demo copy is `docs_screenshots.make_surface` (shop-api batch-03 and docs-portal batch-02).

- Spec 5.1, each column opens centred on In progress, f4205e8: `uv run --script verifier/probe_batches.py <worktree>`: `PASS [5.1] docs-portal centred on In progress :: off=-0.0 top=226 max=305`, `PASS [5.1] shop-api centred ... off=0 top=393 max=887`. Recentre hidden at start: PASS.
- 5.2, a state change moves a following column and leaves a dragged one, f4205e8: CR-142 set merged in both batch.json files while shop-api was dragged: `PASS dragged column unmoved after live state change :: 273->273`; `PASS following column re-centred :: finished ['CR-141'] -> ['CR-141','CR-142']`; `PASS ... centred on its target after the change :: off=-0.0 top=279 (was 42)`. A change of spend only (panel step) moved nothing.
- 5.3, one diagonal drag on the background moves column and row and opens nothing, f4205e8: `row during drag {'left': 0...}` `PASS diagonal drag moved the column (vertical) :: 393->273`, `PASS diagonal drag moved the row (horizontal) :: 28->0 max=48`, `PASS drag opens nothing (panel inert, url same)`, `PASS other column unmoved :: 42->42`, `PASS dragged column suspended (Recentre shown)`.
- 5.4, a drag started on a card moves nothing, f4205e8: `PASS drag started on a card moves nothing :: top 42->42` (row unchanged too).
- 5.5, Recentre brings it back, f4205e8: `PASS Recentre centres the column again :: top 273->446 off=-0.0`; `PASS Recentre hidden again`.
- 5.6, title opens that project's Batch page, f4205e8: href `?p=shop-api&v=batch`; `PASS title opens the project's Batch page :: .../?p=shop-api&v=batch&t=kanban` (the kanban tab is the Batch page's remembered tab).
- 5.6, a card opens its panel, of the column's project, and it stays open through a live update, f4205e8: `PASS card opens its panel :: CR-141 in panel of shop-api` (panel shows shop-api's CR-141 folder `4-batch/3-done/141-order-tax-rules`, its $6.82, #12); `PASS panel stays open through a live update` (spend of the project's record changed by +1.11 while open).
- 5.7, phone 375: one column fills the screen, the row snaps, the page does not scroll sideways, f4205e8: `phone geo {'snap': 'x mandatory', 'cw': 351, 'cols': [351, 351], 'doc': 375, 'win': 375}`; after scrolling the row to 60 %: `left=367 cols=[-355, 12]` (settled with the second column at the left margin, 12 px): all PASS.
- Wheel and keyboard also suspend, f4205e8: `PASS wheel suspends the column :: top 446->566`, `PASS keyboard suspends the column :: top 566->683` (PageDown on the focused box).
- A finger suspends (PR description's claim, not in the spec's list), f4205e8: touch events through CDP on the 375 page: `PASS finger scroll moved the column and suspended it :: top 50->41 max=50`.
- No page error in the browser console during the run: `PASS no page errors`.
- 6, narrow widths, f4205e8: `uv run --script scripts/web_narrow_audit.py --widths 375,600,760,900,1100` exit 0 (`exit=0`); table rows `| batches | 375/600/760/900/1100 | none | none | none |` (log in the scratch folder `audit.log`).
- Spec 1 to 4 (tests) and the existing tests, f4205e8: `python -m pytest -q tests/test_board_web_menu.py tests/test_board_graph_arrows.py tests/test_board_pan_web.py tests/test_board_design.py tests/test_board_layout_steps.py` in skills/chantier/scripts/cli: 100 % green, no failure (output ended `[100%]`). The new menu/column/centring/keys cases are in test_board_web_menu.py with `tests/web_batches_probe.mjs`.
- 7, screenshots, f4205e8 vs base 4b4ddd2: see `verifier/before-after.md`; images under `verifier/evidence/{before,after}/`; I looked at all six: no username, no home folder (paths are `/home/demo/...`). Menu before: Home, Notifications, History, Dashboard, Help; after: Notifications, Batches, History. The committed `docs/web-board/batches-pc.png` and `batches-phone.png` are byte-identical to my capture at head (sha256 a082bead..., cd7f3bc5...).
- 8, gates: `gh pr checks 672` at f4205e8: all 8 jobs pass, including `just scenario (ubuntu-latest)`. Local long gate: `work/gates/20261216-092554.log` first line `gate CR-644 branch chantier/batch-36/cr-644-... head f4205e88bc82d4e09052b730183265fa5864fd6a`; `handoff CR-644`: `result: pass at f4205e88bc82d4e09052b730183265fa5864fd6a`.
- Review: `handoff` notes `r2 inspector approved at 4b4ddd2`, `r2 approved at 4b4ddd2, committed as f4205e88`; the PR's Review box is unchecked, so no approval is claimed past that.

UNVERIFIED: none of the spec's claims. Limits stated, not failures: the real-browser run used a 1160x520 window (not the 1400x860 of the captures) so that the row overflows with two columns; the second demo batch (docs-portal) exists only in the script's own copy, as the description says.

PR description (as posted): renders (sections, details fold); text matches the diff list (29 files, the delivered pieces named); the "Known gaps" proofs are now here.

Wording: Test plan: "- [ ] Evidence: before at `<sha7>`, after at `<sha7>`" -> "- [x] Evidence: before at `4b4ddd2`, after at `f4205e8`"
Wording: Test plan: "- [ ] Local gates at `f4205e8`: `just check-changed origin/main` pass; long gate `scenario` pass" -> "- [x] Local gates at `f4205e8`: `just check-changed origin/main` pass; long gate `scenario` pass"
Wording: Test plan: "- [ ] Verified at `<sha7>`" -> "- [x] Verified at `f4205e8`"
Wording: Test plan: "- [ ] CI green at `<sha7>`" -> "- [x] CI green at `f4205e8`"
Wording: Test plan: "- [ ] Review: approved at `4b4ddd2`, committed as `f4205e8`" -> "- [x] Review: approved at `4b4ddd2`, committed as `f4205e8`"
Wording: Deliverables: "Pictures of the page, wide and at a phone's width, are added to `docs/web-board/` (`batches-pc.png`, `batches-phone.png`), made at f4205e8 ... The menu before this change simply has no such entry." -> attach the pair per the screenshots guideline: before (`verifier/evidence/before/home-pc.png`, `home-phone.png`, base 4b4ddd2) and after (`batches-pc.png`, `batches-phone.png`, f4205e8), each captioned with its SHA
Wording: Known gaps: "Drag, centring on a live update, suspension and the phone snap are shown only in a real browser run by the Verifier, not by a still." -> "Drag, centring on a live update, suspension and the phone snap are proved in a real browser run by the Verifier (see verify.md), not by a still."

VERIFIED

## Description pass at f4205e88 (body read with `gh pr view 672 --json body`, headRefOid f4205e88bc82d4e09052b730183265fa5864fd6a)

The Wording lines above belong to an earlier body (boxes were unchecked); they are superseded by this section.
- Renders: Summary, Deliverables, Blast radius, Autonomous decisions, Known gaps, a `<details>` fold, Internal references; no embedded image (none to resolve).
- Deliverables vs diff (`git diff --stat origin/main...HEAD`, 29 files): batches.js/css, centring.js, batch-records.js, batch-graph.js, pan-drag.js/pan.js, registry/sidebar/router/main, panel.js, en/fr words, tokens.css, DESIGN.md, docs/web-board.md, docs_screenshots.py, the two PNGs: all present and named. Unmentioned: shell.css, index.html, test files (minor).
- Behaviour claims (menu place, columns, head, centring, drag, snap, per-column Recentre, wheel/keyboard/finger suspend): each proven above (5.1 to 5.7, wheel/keyboard, finger).
- Dark theme claim: `index.html` has `<meta name="color-scheme" content="light">`, `screenshots.guidelines.md` says the board has none.
- Boxes: tests (existing pytest run above); local gates (coder r1/r2 `check-changed origin/main` pass, long gate log first line and handoff `result: pass at f4205e88`); evidence pair (before-after.md, "All pairs captured"); Review (handoff notes `r2 approved at 4b4ddd2, committed as f4205e88`); Verified (this file, Head f4205e88); CI (`gh pr checks 672`, 8 pass).
- No STALE mark, no UNVERIFIED claim, no decision invented, no issue line.
- Internal references: only in "Internal references".

Wording: Known gaps: "are proved in a real browser run by the Verifier, not by a still" -> "are proved in a real browser run, not by a still"
Wording: Deliverables: "Before, at `4b4ddd2`, the menu of \"All projects\" has no such entry." -> add the before picture (`home-pc.png`, base 4b4ddd2) to the PR, captioned with its SHA
Wording: Changes: "`js/views/batch-graph.js`: ..." -> add `css/shell.css`, `css/tokens.css`, `index.html` and the tests to the list

VERIFIED
