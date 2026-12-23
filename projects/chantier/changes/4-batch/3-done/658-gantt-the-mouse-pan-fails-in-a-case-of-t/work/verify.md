# CR-658 verification: VERIFIED

Head: 73b3a987a043ad20f75657580239a05eb01d6dd2
open: none
No behaviour change. The sampled matrix agrees: a drag from the background, a bar, a pill or an arrow follows the pointer.
One wording to tighten in the PR body (zoom 1, wide window): see "Wording" below. CI: `just check` jobs still pending, not waited for.

All claims below are judged at `73b3a987a043ad20f75657580239a05eb01d6dd2`. Own scripts and raw output are in `verifier/`
(`probe.py`, `probe.log`, `repaint.log`). Real Chromium 161 (Playwright, headless), board of the worktree's head over a
scratch copy of `docs/demo/` (its own git repository and bare origin), `--clock 2026-06-18T10:30:00Z`. Never the owner's board.

## Test only, no behaviour change

`git diff --stat origin/main...HEAD`: `tests/test_web_pan_drag.py` and `tests/web_pan_drag.mjs` only, 7 insertions, 5 deletions.

## The three web test files pass

`uv run --locked pytest test_web_pan_drag.py test_board_pan_web.py test_board_gantt_web.py -rs -p no:cacheprovider`:
`66 passed in 0.66s`, none skipped (Node v24.22.2). `test_web_pan_drag.py` changes what it covers (the card's exception);
the other two were run because the launch note asked for them.

## The new `pill` case could catch a regression

On a scratch copy of the web client with `.gt-pill` added to `OWN` in `pan-drag.js` (removed afterwards), `node web_pan_drag.mjs`
gives `pill: 400` (not moved) and every other case unchanged. On the shipped files it gives `pill: 500` (moved).

## Nothing fails on the sampled matrix (probe.log, "matrix sample")

Widths 420, 600, 1400; zoom 1 and 4; running (`shop-api`) and closed (`mobile-app` `batch-01`); starts background, bar, pill, arrow, row.
Every background, bar, pill and arrow line is `moved` (where `scrollWidth > clientWidth`) or `nothing to scroll`. No pill or arrow in the closed batch
(`arrows: 0`). The press reaches `div.gt-area`, `rect.seg`, `span.nw` (the pill) and `span.tag.cr` (the row), as the matrix says.
`clientWidth` differs by 10px from `matrix.md` on some running lines (686 here, 676 there); no result changes.

Matrix bookkeeping, recounted from the body: 288 matrix + 12 repaint lines; 86 moved, 103 press taken, 18 no arrow, 54 no panel,
39 nothing to scroll; no line is inconsistent with its own numbers.

## A drag held across a repaint keeps going (repaint.log)

A CR's title changed in the scratch `batch.json` with the button down; the page showed it and the box element was replaced:
900px zoom 2 background `371 -> 411 -> 411 -> 471`; 1400px zoom 4 bar and pill `669 -> 709 -> 709 -> 769`.
(The "drag held across a repaint" block of `probe.log` is void: that first try edited files the row title does not come from.)

## File panel open (probe.log)

At 600 and 1400px, zoom 4: the press lands on `div.doc` or `#backdrop`, `scrollLeft` is unchanged (723, 669). Above 760px a
press on the backdrop also closes the panel. Closed batch: 0 visible `[data-open]` elements, so nothing there opens a panel.

## CR row (probe.log, "drag from a CR row")

Running batch, box overflowing, pointer 100px left: `scrollLeft` `49 -> 0` (420, zoom 1), `723 -> 0` (600, zoom 4),
`669 -> 0` (1400, zoom 4), with text selected. With `user-select: none` injected as a control it stays put (49, 723, 669).
So "does not pan", "can scroll against the pointer" and the named cause (text selection) all hold. Pointer right: unchanged.
In the closed batch a row drag pans normally. By the specification's definition of a failed drag this case would count,
but the specification puts dragging from a CR row out of scope (Q2), and the PR puts it to the owner.

Timeline lane head, the comparison the PR makes: a drag from it moves the box (`100 -> 180`).

## Zoom 1, window width (probe.log, "width sweep")

Widths 360 to 2000 by 10, height 800. Running: the box overflows sideways at 360-510px and at 1280-1350px (`640` against
`566-636`), where a drag does pan (1280: `37 -> 74`). Elsewhere there is nothing to scroll. Closed: 360-510px only.
"Never narrower than the CR column plus 400px" holds (492 = 92 + 400; 640 = 240 + 400).

## What the specification asks of the PR when nothing fails

The PR body as posted (`gh pr view 699`, identical to `work/pr-body.md`) says nothing failed, gives the matrix, asks for the
case (window size, panel, zoom, gesture, what happens, running or closed) and puts Q1 and Q2. A scan finds no user name, drive
or home path. No image captured or carried (no visible change).

Its statements hold, with one exception, the Known gaps bullet on zoom 1: see below.

Wording: Known gaps: "At zoom 1 a wide window has nothing to pan sideways." -> "At zoom 1 most wide windows have nothing to pan sideways (in a running batch 800px tall, only windows of 1280 to 1350px still have a little)."

## Forge checks at the head

`gh pr checks 699` (head confirmed `73b3a98` by `gh pr view`): `just scenario (ubuntu-latest)` pass (the long gate by the
project's rules, so no `gate` run), `just eval-dry-run (ubuntu-latest)` pass; `just check` (ubuntu, windows 1/2 and 2/2,
macOS 1/2 and 2/2) and `just eval-dry-run (windows-latest)` pending. No local Windows `scenario` run was made or checked here.

## Cleanup

Board stopped with its own `board.stop` (`X-Chantier-Board-Key: <key>`, `200`); the background task ended with exit 0, PID 53920
is gone and its port is silent. The scratch copy `work/scratch/v` is removed.
