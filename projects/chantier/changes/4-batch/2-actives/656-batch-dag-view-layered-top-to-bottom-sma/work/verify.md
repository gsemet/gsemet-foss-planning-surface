# Verify CR-656 (PR 694), third pass (delta): VERIFIED
Result: VERIFIED (delta 6335606..4882e3e: screenshot and one docs line only; the rest carried)
Head: 4882e3ea136dd526dce80cad3cf118fd60d16725
open: none
Wording: 0

## Delta 6335606..4882e3e (proved at 4882e3e)
Command: `git diff 6335606 4882e3e --stat`; `git ls-files docs/chantier-web/batch-dag-pc.png`; `grep -n batch-dag docs/chantier-web.md`.
Output: 2 files changed, 2 insertions: docs/chantier-web.md (+2) and docs/chantier-web/batch-dag-pc.png (new, 204909 bytes); no code touched. File committed; docs line 56 `![...](chantier-web/batch-dag-pc.png)` resolves to it (docs/chantier-web/). Image look passed: demo project shop-api, demo CRs only; no username, no home folder.
Everything below: carried from 6335606 (code unchanged since).

## Card, number and badge on one row (proved at 6335606)
Command: board over the 17-CR fixture of the mock (`verifier/fixture.py`, `verifier/measure.py`), Chromium 1400x860, DAG tab, default zoom; boxes measured in the page (`verifier/live-run-2.json`).
Output: 17 of 17 cards 144x78; number and badge on one row (centres within 3 px) on all 17, including "merged", "working", "queued" and "waits"; badge inside the card; slug at y=27, title at y=43 and inside the card (bottom 74 of 78). Titles of 2 lines on 12 cards, 1 line on 3 (short titles), CR-634 and CR-646 have a 3-line title clamped to the box (ellipsis). Image `evidence/after-r2/after-batch-dag-pc.png` and `after-batch-dag-phone.png` (look passed: no username, no home folder; sidebar shows only demo names). The docs image shows a long badge ("PR in ...") give up its word on one row: as the spec's CSS comment says.

## docs-screenshots (proved at 6335606)
Command: `uv run --script scripts/docs_screenshots.py --out <scratch> --checkout . --views batch-dag`; then the whole script the `docs-screenshots` recipe runs, with `--out` in the scratch (so no file lands in docs/).
Output: step alone `wrote batch-dag-pc.png`, exit 0, 7.8 s (`verifier/docs-screenshots-dag-2.txt`); the whole run exit 0, 38 files incl. `batch-dag-pc.png` (`verifier/docs-screenshots-all.txt`). `git status` of the worktree clean afterwards. `docs/chantier-web/batch-dag-pc.png` can be produced; copy `evidence/after-r2/docs-batch-dag-pc.png` (look passed: demo names only, `/home/demo` not shown).

## Re-check at 6335606 of the points proved at 72f1ff6 (same driver `verifier/drive.py`, `live-run-2.json`)
Interdiff 72f1ff6..6335606: `scripts/docs_screenshots.py` (ready selector), `card-dag.css`, `batch-dag.js` (card top markup).
- Layout against the mock: strip 634 637 641 644 646 647 648 and layers `[642 643 640 650] [638 645 651 654] [649] [653]` identical to the mock; 10 rings, 10 heads; met edges dashed at 0.5, open ones solid at 1; box fills window height (326..818 of 860); PR column present; tabs kanban, graph, dag, timeline, gantt, cards.
- Hover CR-638: lit 638, 642, 649, 653, 13 others dim (0.28), lit arrows 642>638, 638>649, 638>653 in accent, 7 other arrows 0.15; cleared on leave; focus CR-649 lights the same set, blur clears. Image `after-batch-dag-hover-pc.png` (look passed).
- Click CR-638 opens `03-change-spec.md`; Enter on focused CR-645 too.
- Zoom: `z=150` in the address, history unchanged, kept on reload and in a fresh browser; `z=900` brought to 150; zoom out twice `z=67`; Graph drops `z`.
- Full page: flag set, address unchanged, browser full-screen button; card click opens the panel; Escape 1 keeps full page, Escape 2 leaves it.
- Closed batch `batch-01`: 2 cards, 0 openable, 0 links, no PR column, no arrows (no waits in the record), no error; image `after-batch-dag-closed-pc.png` (look passed). Batches page: 0 DAG elements. Page errors: none.
- Tab bar images (before/after of 72f1ff6) unchanged by this diff, carried from 72f1ff6.

## CI and gates
Forge check list at 6335606 (from the brief): ubuntu and windows check green; scenario passed locally at this head (`work/gates/20261218-001550.log`, the brief's note); the new test file `test_board_dag_web.py` was run at 72f1ff6 (5 passed), the diff since touches only CSS, the card's top markup and the screenshot script, not what it asserts.

## Not done
PR description not judged (second pass of a full pass). `handoff` not run. Probe apps: started and stopped inside each driver run (the board by `D.stop`); no background task left.
