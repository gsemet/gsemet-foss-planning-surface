# CR-699: the red unit test is a timing race that predates this CR
Cause: the toolbar's load hint is still open when the test presses Comment. Its rows unroll over the
button (z-index 1100 over 50) between Playwright's check and the press. The press lands on the toolbar,
the selection is cleared, the box never opens. Not the CR: same failure on 2026-12-24 (CR-675 branch).
Fix, in the test: `await hintOver(page)` after `openPage`. Not applied.
Not proved:
- "The two red runs": no event trace of the 20:00 runs; their end state equals the reproduced one.
- "Base": not run at origin/main; rests on the identical test inputs and the older log.

## Reproduction (forced, deterministic)

From the worktree (`out/` compiled, at a5604cac); `<CR>` is the CR folder:

    fnm exec -- node --import ./scripts/register-myst-patches.mjs <CR>/work/debugger/probe-hint.js <worktree> race

It ends in the gate's exact state: `page.click succeeded`, selection `""`, no Comment button, no box,
posted `["previewReady"]` only. Mode `control` (same page, hint over first) opens the box.
Output of `geometry`, `race`, `control` and `probe-opened.js`: `<CR>/evidence/debugger-comment-test-race.log`.
`race` run 3 times in a row with that result before the logged run.

The forcing: `race` holds the hint back, releases it before the click, and gives the rows their full
height at Playwright's first pointer move. A loaded machine gets the same from the running animation.

## Evidence for the cause

1. `openPage` returns with the hint open in 30 of 30 runs; it lasts about 0.9 s more.
2. The button's centre is (728,142). With the hint rows open, `elementFromPoint` there is
   `[data-sphinx-preview-toolbar]`: covered within 200 ms of the hint's start, not at once.
   This selection ends at the right edge of the list, so the button is under the toolbar column.
3. Trace of the failing press: `pointerdown` and `mousedown` target the toolbar (not prevented, so the
   selection collapses), `mouseup` targets the button, no `click`.
4. Why Playwright reports success: the page's `cancelHint` (`src/page/modules/toolbarCollapse.ts`,
   window capture on `pointerdown`) rolls the rows up at once. It was added before Playwright's own
   listener (the click is the page's first locator action), so Playwright then finds the button under
   the point and lets the press through.

## Not this CR

- `git diff origin/main...HEAD` is empty for `src`, `test/page`, `test/shared`, `scripts/page-bundle.mjs`,
  the MyST patch scripts, `scripts/node-test.mjs` and `tsconfig.json`. The test's page script is built
  in memory from `src/page` with `page-bundle.mjs`, not by `esbuild.mjs`.
- `package-lock.json` gains one line, `semver` in the root devDependencies: no package version changes.
- Older occurrence, same state (no selection, no button, no box):
  `4-batch/3-done/675-page-own-scrolls-taken-back/work/gates/preflight2-6cb2f62.log` line 8494,
  2026-12-24, commit 6cb2f62. CR 678 listed it as row 7, "not reproduced" (231 runs), no change made.

## Frequency at a5604cac, this machine

Red in the gate and in the next run of the file (about 20:00, from the brief). Then green: 4 runs of the
whole file, 3 of the test alone, 60 unforced runs of its first gesture (20:02 to 20:10).

## Place to fix

`test/page/commentInContainerInChromium.test.ts`: `await hintOver(page)` (exported by `./chromiumPage`)
after `openPage` and before the selection, in `commentBetween` and in `commentOn`. No time limit raised,
no coverage removed. It is outside this CR's scope: fix here or file it apart.

## Side finding (product, not this CR)

The Comment button can sit under the open toolbar rows, and a press there drops the selection. In the
hint this needs a selection made within a second of load. The rows are the same element when the reader
keeps the toolbar expanded; that case was not tried.
