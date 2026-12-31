# CR-710 verification, delta pass after a clean rebase
Result: VERIFIED, with C10 and C13 UNVERIFIED (no fault found)
Head: c769efcb8a0a0caffe1a27f4fabcb3b2d32be87e
Base: f4767f4159d718cbbef103e6c431375a63002778; PR 772
open:
- UNVERIFIED C10, heading "Narrow audit": "Filename too long" under the scratch folder, retried at this head.
- UNVERIFIED C13, heading "Gates": CI at this head still running (1 of 6 checks passed, 5 pending).
For the Driver: read `gh pr checks 772` before "ready to merge"; a leftover audit folder of mine stays in `work/scratch` (heading "Narrow audit").

## The move (what every carried claim rests on)

Judged `c769efc`; previous full pass `f484a694`, its notes and commands kept in `verifier/verify-f484a69.md`. `<W>` is the worktree, `<CLI>` is `skills/chantier/scripts/cli`.

- `git range-diff f484a694~1..f484a694 c769efcb~1..c769efcb`: `1:  f484a694 = 1:  c769efcb`.
- `git diff f484a694 c769efcb -- <CLI>/src/chantier/clients docs/chantier-web.md docs/chantier-web <CLI>/tests/test_board_phone.py <CLI>/tests/test_board_web_menu.py <CLI>/tests/web_batches_probe.mjs | wc -l`: `0`. The web files, the docs and the CR's tests are the same bytes.
- The one board-side change of the base is `board/crs.py`: a queued CR's `waits` now also reads `proven(d, events)` (and `round_limit` moved module). `grep waits` in `js/views/batch.js`, `batches.js`, `batch-stay.js` finds comments and a `paused: 'waits'` glyph only: the head and the block read no CR's `waits`.
- `git -C <W> status --porcelain`: 0 lines; `git -C <W> rev-parse HEAD`: `c769efcb8a0a0caffe1a27f4fabcb3b2d32be87e`; PR `headRefOid` the same, `mergeable: MERGEABLE`.

## Block and head

C1 VERIFIED carried from f484a69: web files unchanged (title, figures, tabs, buttons and head stay at all six size and view pairs).
C2 VERIFIED carried from f484a69: web files unchanged (closed batch).
C3 VERIFIED carried from f484a69: web files unchanged; the head reads nothing the base changed.
C4 VERIFIED carried from f484a69: web files unchanged (head through sideways scroll and zoom).
C5 VERIFIED carried from f484a69: web files unchanged (nothing shows through the block; panels above).
C6 VERIFIED carried from f484a69: web files unchanged (centring on the In progress band).
C7 VERIFIED carried from f484a69: web files unchanged (full page).
C8 VERIFIED carried from f484a69: web files unchanged (other views pixel-identical to the base's web files, which the base did not change).

## Tests, audit, docs

C9 VERIFIED carried from f484a69: the CR's test files and the web files they read are unchanged.

## Narrow audit

C10 UNVERIFIED c769efc. Retried at this head with `TEMP` and `TMP` set to `work/scratch`: `uv run <W>/scripts/web_narrow_audit.py --checkout <W> --widths 375,600,760,900,1100 --lang en` failed again in `docs_screenshots.py` `make_surface`: `git ... add -A` `returned non-zero exit status 128`, exit 1, before any page was measured. No shorter-name workaround this time. Information only, carried from f484a69: that earlier workaround run found 0 defect in 160 pairs.

Left behind by this run, both mine, under `work/scratch`: `uv-1bc4207993b51a04.lock` and the folder `chantier-audit-h0_zxpqk`. My removal of the folder was refused, exact text: `Remove-Item on system path '\\?\$s\chantier-audit-h0_zxpqk' is blocked. This path is protected from removal.` Not worked around.

C11 VERIFIED carried from f484a69: `DESIGN.md` and `docs/chantier-web.md` unchanged by the move.

## Screenshots

C12 VERIFIED carried from f484a69: the CR's images and the web files are unchanged; no new image, none opened.

## Gates

C13 UNVERIFIED c769efc. `gh pr checks 772` at head `c769efc` (CI run 53018681658, started 2026-12-31T18:39:48Z): `just eval-dry-run (ubuntu-latest)` pass; `just check` ubuntu, windows 1/2 and 2/2, `just eval-dry-run (windows-latest)` and `just scenario (ubuntu-latest)` pending. No failure seen. Not waited for (the previous run took 34 minutes); all passed at `f484a69`, which is not this head.

## Low window, end of page, banner

C14 VERIFIED carried from f484a69: web files unchanged (low window).
C15 VERIFIED carried from f484a69: web files unchanged (legend and PR column reachable).
C16 VERIFIED carried from f484a69: web files unchanged (paused batch with banner).
