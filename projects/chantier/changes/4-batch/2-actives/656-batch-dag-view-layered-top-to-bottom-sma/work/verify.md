# Verify CR-656 (PR 694), NOT VERIFIED
Result: NOT VERIFIED (2 failed claims; the rest proved)
Head: 72f1ff6a33d425d07171452470bfad9aa6baa1ab
Failed: Evidence 4, the card: with the CR number and badge on one row, the title is clipped (see "Card").
Failed: Docs, `just docs-screenshots` cannot produce `batch-dag-pc.png` (see "docs-screenshots").
Wording: 0
open: the two failed claims above; all other Evidence items proved at 72f1ff6.

## Card (FAILED, judged at 72f1ff6)
Command: board over a fixture of the mock's 17 CRs and 10 waits (drive script in `verifier/drive.py`, fixture builder `verifier/fixture.py`, run result `verifier/live-run.json`), Chromium 1400x860, DAG tab; card boxes measured in the page.
Output: card 144x78 as specified, but on every card but the two "waits" ones (15 of 17, as the image shows; measured on CR-634, 653, 649) the badge wraps under the CR number (card-top is `flex-wrap: wrap`; tag 48 px + gap + badge 72 px does not fit the 124 px of inner width). Measured on CR-634: top row two lines, slug at y=54, title box y=70..101 in a card of height 78 with `overflow: hidden`: the title is cut after its first line, half hidden. Only a short badge ("waits", 60 px: CR-649, CR-653) stays on one row. The mock keeps number and badge on one row, then slug, then two title lines. Images: `verifier/evidence/live/after-batch-dag-pc.png`, `after-batch-dag-phone.png`, `mock-pc.png` (look: no username, no home folder; sidebar shows only demo names).
Fix hint: narrower badge or no wrap in `.card-dag .card-top` (the badge may give up its word, as the CSS comment says), so the title keeps its two lines.

## docs-screenshots (FAILED, judged at 72f1ff6)
Command: `uv run --script scripts/docs_screenshots.py --out <out> --checkout . --views batch-dag`
Output (`verifier/docs-screenshots-dag.txt`): `TimeoutError: Page.wait_for_selector: Timeout 30000ms exceeded.` waiting for `.tl .blk, .gt-svg *, .tcards .card, .graph svg.edges path.head, .bkanban .board`. The DAG tab matches none of these (no `.graph` parent), so `"batch-dag": tab("dag")` stops the whole run, `just docs-screenshots` included. The spec's `docs/chantier-web/batch-dag-pc.png` cannot be produced as the script stands; the ready selector of `tab()` needs `.dagnode`. Image not produced in the worktree (none added). A capture of the DAG on made-up data was taken with my own driver instead (`evidence/live/after-batch-dag-pc.png`); with the fix to `tab()` the PR can use `just docs-screenshots-pr`.

## Evidence 1 and 3, layout and hover under Node (proved)
Command: `uv run --no-sync --project . python -m pytest skills/chantier/scripts/cli/tests/test_board_dag_web.py -q -p no:cacheprovider` (the new test of this CR, run as the way out of "never run the suite": the CR adds this check).
Output: `5 passed in 4.96s`. The probe (`web_dag_probe.mjs`) asserts the strip 634,637,641,644,646,647,648, the mixed order done, working, queued, the layers, zero crossings, no overlap, no route through a card, distinct ports, cycle and outside-edge fixtures, the record's same layers, and light(638) = 642, 649, 653 with edges 642>638, 638>649, 638>653.

## Evidence 2 and 7 (proved)
The same test file reads `router.js` (TABS with `dag` after `graph`), `router-keys.js` (ZOOM_TABS has `dag`), both i18n files (`batch.tab_dag` = DAG), index.html (both sheets), DESIGN.md (section and `card-dag` row), and that `batches.js` has no DAG. Batches page in the browser: 0 `.dagnode`/`.dagview` (live-run.json `batches_dag`: [0,0]).

## Evidence 4, against the mock in the browser (proved except the card)
Command: same driver, mock `work/prototypes/dag-mock.html` opened beside, at 1400x860.
Output (live-run.json): strip identical to the mock `634 637 641 644 646 647 648`; layers identical `[642 643 640 650] [638 645 651 654] [649] [653]`; card size 144x78 for 17 of 17 (mock 144x78); 10 rings, 10 heads, 10 paths; met (dashed, opacity 0.5) = 642>638, 642>645, 642>649, 640>651, 640>654, 650>654, 643>653; solid (opacity 1) = 638>649, 638>653, 649>653. Tab bar: kanban, graph, dag, timeline, gantt, cards. The box fills the window height (box 326..818 of 860); PR column present beside it. Hover on CR-638: lit cards 638, 642, 649, 653 (13 others at opacity 0.28), lit arrows 642>638, 638>649, 638>653 in `--accent` (rgb 29,92,99) copied into the top layer, 7 other arrows at 0.15; leaving clears all; focus on CR-649 lights 638, 642, 649, 653; blur clears. Click on CR-638 opens its folder panel (`03-change-spec.md`), Enter on focused CR-645 too. Image `evidence/live/after-batch-dag-hover-pc.png` (look passed).
Tab bar before and after: `evidence/before/batch-graph-pc.png` (base 72eccda) and `evidence/after/batch-graph-pc.png` (72f1ff6): the bar gains "DAG" after Graph, nothing else changes; phone `before/after/batch-kanban-phone.png` identical bar region. All looked at; no username or home folder.

## Evidence 5, closed batch (proved)
`p=mobile-app&v=batch&b=batch-01&t=dag`: 2 cards, 0 openable, 0 links, no PR column, no error. The demo record has no waits; with a wait added to a scratch copy (CR-32 after CR-31) the record draws 1 solid-less dashed arrow (met), ring and head. Image `evidence/live/after-batch-dag-closed-pc.png` (look passed).

## Evidence 6, zoom and full page (proved)
Zoom in: address `...&t=dag&z=150`, history length unchanged (replaceState); reload keeps `z=150` and the stage at 1.5; a fresh browser at that address opens at 1.5; `z=900` is brought to 150; zoom out twice gives `z=67`; change to Graph drops `z`; back to DAG, no `z` in the address, zoom from the kept preference (same as the Kanban: `kanban_zoom_back` shows the same). Full page: `[data-fullpage]` sets the flag, address unchanged, browser full-screen button present; a card click opens the file panel; Escape 1 closes the panel and keeps the full page, Escape 2 leaves the full page. Image `evidence/live/after-batch-dag-fullpage-pc.png` (look passed).

## Evidence 8, CI
Forge check list at 72f1ff6 (from the brief): ubuntu and windows check, scenario, eval-dry-run pass; macos pending. Long gate: `gates/20261217-221616.log` first line `gate CR-656 branch chantier/batch-36/cr-656-... head 72f1ff6a33d425d07171452470bfad9aa6baa1ab`, result pass. `handoff` not run (it writes the handback).

## Not done
PR description not judged (full pass). Phone image of the DAG exists (`after-batch-dag-phone.png`, shows the same clipped titles).
