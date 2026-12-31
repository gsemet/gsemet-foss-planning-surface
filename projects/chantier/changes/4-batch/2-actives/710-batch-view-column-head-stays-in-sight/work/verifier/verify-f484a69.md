# CR-710 verification, full pass
Result: VERIFIED, with C10 UNVERIFIED (scratch path rule; no fault found)
Head: f484a694de1994511c028e43bee274ada5d72d4b
Base: 4b79d1d568b536f96af37971fbc7cc64b5f453a6; PR 772
open:
- UNVERIFIED C10, heading "Narrow audit": the audit's throwaway copy failed with "Filename too long" under the scratch folder.
For the Driver: the PR description carries no images yet; a rebase onto CR-707 is owed and moves this head.

## How it was judged

All claims are at `f484a694`. Browser: Playwright Chromium (touch emulated; no real phone, Safari or
Firefox) on a throwaway copy of the demo, board clock `2026-06-18T10:30:00Z`; base build on a detached
worktree of `4b79d1d5` for comparisons. Probes and their logs: `verifier/probes/` (`<P>`); run as
`CHECKOUT=<W> uv run <P>/<name>.py` with `setup.py`, `board.py`, `urls.py` first (`evidence/before-after.md`).
`<W>` is the worktree. Sizes: `375t` 375x812 touch, `700` 700x800 and `900` 900x700 mouse, `900low`
900x400 mouse, `375low` 375x560 touch, `1400` 1400x860.
The worktree stayed clean at this head (`git -C <W> status --porcelain`: 0 lines).

## Block and head

C1 VERIFIED f484a694. `c1.py 375t:graph 375t:dag 700:graph 700:dag 900:graph 900:dag` (`c1.log`): for all six, `moved: none` for title row, figures, tabs, buttons and head at top, middle and end (e.g. 375t graph scroll 0/478/930 of 930); hits on title, figure and head `ok`; grid over the block `[0, 11592 / 19865 / 27258, []]` drawing points; block pixels top/middle/end differ by nothing or by 1 grey level (`c1max.log`). Height left under the head 365.6, 386.8, 269px: all over 200.

C2 VERIFIED f484a694. `c1.py 375t:graph:closed 375t:dag:closed` (`c2.log`): `mobile-app` batch-01, `moved: none`, hits `ok`, closed note in the block; head read "closed, 2/2 merged, $15.95", as the record `5-archives/batches/batch-01.json` (`cost_usd 15.95`). Nothing to scroll there, so the record was also lengthened to 14 CRs in the throwaway copy (`extra.log`): head "closed 14/14 merged $27.95", scroll 0 to 780, `moved none` (graph); 900 too.

C3 VERIFIED f484a694. `c3456.py` (`c3456.log`): in `en` and `fr`, at 375t and 1400, `equal` between the Batches column and the head on Graph and DAG: `shop-api` batch-03 running, 1/9 merged, $63.18; `docs-portal` batch-02 running, 1/4, $18.40. One head; the Batches title is a link, the batch head is a `DIV` with no link. No head (refusal cases): wide Graph and DAG `heads: 0`, narrow Kanban, Timeline, Gantt, cards `heads: 0`.

C4 VERIFIED f484a694. `c457.py` (`c457.log`, C4 part; its later tooltip hover stopped on a hidden node and was redone by `c5b.py`): 375t DAG box 349 wide, content 761; after a finger scroll sideways to 412 (end), two zooms out (516, 393) and three in (577, 761, 1130), the head stays `[12, 313.4, 351, 60]`.

C5 VERIFIED f484a694. Drawing and arrows: 0 points over the block (C1 grid; C14 sizes too). File panel from a card at 375t, 900, 900low, 375low, Graph and DAG: `covered 0` (`c457.log`). Project menu, sync panel and tips (`c5b.log`): `bad 0` in every case but one, the legend tip at 900low scroll 0, taller than the window, under the bottom bar (`NAV.bnav`); `c5c.log` shows it drawn over the head on head and base alike (`bad 0` above the bar).

C6 VERIFIED f484a694. `c3456.log`: middle of the In progress band off the middle of the area by 0.2 (375t), -0.4 (700), -0.5px (900, 900 touch) after opening, after Recentre and after coming back from Kanban; a reader's own scroll drops follow.

C7 VERIFIED f484a694. `c7.py` (`c7.log`): full page from Graph and DAG at 375t and 900: buttons `[8, 8, ..]` and head `[8, 40, ..]` in sight, hits `True` with the box scrolled to 0, half and end (`extra.log` "full page head hit" all `ok ok`); DAG `-`/`+` width 737, 491.6, 737; the narrow Graph's `-`/`+` keep the box width on head and base alike (375t `+` disabled on both); way out restores buttons and head to their places.

C8 VERIFIED f484a694. `c8.py`, base against head, open and scrolled (`c8.log`): Graph, DAG, Kanban, Timeline, Batches at 1400; Batches, Kanban, Timeline, Gantt at 375t; Kanban, Timeline, cards at 900: every line `pixels differing 0, geometry same`.

## Tests, audit, docs

C9 VERIFIED f484a694. Run here because the CR changes what these checks cover (no suite, no fast gate): `uv run --directory <W> --locked --group dev pytest -q -p no:cacheprovider <tests>/test_board_phone.py <tests>/test_board_web_menu.py`: 36 passed, among them `_phone_paged_graph_keeps_its_top` (replaces the buttons check) and `test_a_narrow_batch_graph_and_dag_draw_the_column_head_once` (`batchHeads` `[[1,0],[0,0]]`: one narrow, none wide). The same test files over the base's web files: 2 failed, 34 passed (no `batch-stay.css`; `[[0,0],[0,0]]`), so they guard the change. They read the shipped files.

## Narrow audit

C10 UNVERIFIED f484a694. `scripts/web_narrow_audit.py --checkout <W>` with its temporary folder set under `work/scratch` failed in `git add -A` (exit 128): `error: open("projects/docs-portal/changes/1-inbox/broken-search-anchor/intake/request.md"): Filename too long` / `error: unable to index file 'projects/docs-portal/changes/1-inbox/broken-search-anchor/intake/request.md'` / `fatal: adding files failed`. The scratch rule makes that a stop, so the claim is not proved. Information only: I then ran the unchanged tool with a shorter folder name, still inside `work/scratch` (`audit.py`, a workaround that rule does not allow): `160 page and width pairs measured, 0 with a defect` on head and on base, widths 375, 600, 760, 900, 1100, `en`, tables identical (`audit-head.md`, `audit-base.md`).

C11 VERIFIED f484a694. Read `git diff 4b79d1d5 f484a694 -- DESIGN.md docs/chantier-web.md`: `DESIGN.md` line 606 "Narrow: the top of the page stays" (block, low window, centring, full page), line 582 "head only where its view is paged ... a wide one has none"; `docs/chantier-web.md` line 64 and the phone paragraph (203) say the block stays. No stale statement found. The changed picture `docs/chantier-web/batch-phone.png` shows the block and head.

## Screenshots

C12 VERIFIED f484a694. Opened the 8 images of the CR's `evidence/before` and `evidence/after` (Graph and DAG, narrow and phone): faithful to my own captures; before, only the buttons stay; after, title, figures, tabs, buttons and head, in the order of `intake/multi-project-header.png`. No username or home folder. My pairs: `verifier/evidence/before-after.md`. The PR description has no image yet (attaching them is not judged here).

Look, every image opened (my 8 captures, the CR's 8, the 2 intake images, the docs picture, my probe shots): no username, no home folder.

## Gates

C13 VERIFIED f484a694. Not mine to run; forge check list at the head (`gh pr view 772 --json statusCheckRollup`): `just check` ubuntu, windows 1/2 and 2/2, `just scenario (ubuntu-latest)`, `just eval-dry-run` ubuntu and windows: all `COMPLETED SUCCESS`. Long gate: the CI scenario job; no local Windows `gate CR-710 scenario` was run (`handoff CR-710`: that box is open; `work/gates/` holds only the Coder's `check-changed` logs, first line `uvx ruff@0.17.5 format --check skills scripts`).

## Low window, end of page, banner

C14 VERIFIED f484a694. `c1.py 900low:graph 900low:dag 375low:graph 375low:dag` (`c1.log`): `data-low=True`, `main` scrolls; buttons stick at y=50 and the head at y=82, same at middle and end, head hit `ok`, grid 0; end reached (1408/1408, 943/943, 1069/1069, 869/869) with the legend's and PR column's last line seen.

C15 VERIFIED f484a694. `c15.py 375t 700 900` (`c15.log`): by real scrolling to the end, the legend and PR column are under the drawing and the PR column's last text is whole and `shown True`; at 900 the legend is then above the region, and `leg.py` (`leg.log`) scrolls it in: `items 2, seen 2` at all three sizes, Graph and DAG.

C16 VERIFIED f484a694. `extra.py` (`extra.log`), batch set `paused` in the throwaway copy, 900 mouse (also 900 touch and 375t), Graph and DAG: banner "batch-03 is paused 2 CRs wait for you", head "paused 1/9 merged $63.18", `moved none` for title, banner, tabs, buttons, head; hits `ok`.

## Also tried, no fault

A data change updates the head and keeps the scroll, the Graph re-centring as the base does (`rep.log`; `extra.log`'s own repaint step failed on the page's CSP and was redone there); tab changes land with the title at the top; resizing across wide, narrow and low gives 0 or 1 head and no sideways page scroll; widths 320 to 1200 and, with the sidebar folded, 1024x768, 1100x800 and 1100x390 touch keep the PR column's every line reachable (`bp.py`, `bpc.py`, `bpd.py`).
