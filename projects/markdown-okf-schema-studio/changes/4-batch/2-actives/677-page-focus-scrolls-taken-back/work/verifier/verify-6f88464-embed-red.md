# CR-677 verification (batch-16), delta pass after the rebase

Result: NOT VERIFIED. Only C7 fails: the PR's CI is red at this head (job `embed`). C1-C6 and C8-C10 hold.
Head: 6f88464198db07f199c28bee85e13180801385de
Base: 8fb2c7734cac0b2479fecc81da85d82156a4d69f
failed: C7 (`## C7: CI red at 6f88464`). The failed step passes locally, so a re-run of the job may close it.
open: C7

## Setup

`$W` is `work/verifier/`. The earlier proof (VERIFIED at a5db4e55, base 2ad92058) is kept in `$W/verify-a5db4e5.md`; "carried" claims point to it.
`git rev-parse HEAD` = 6f88464198db07f199c28bee85e13180801385de, PR 800 `headRefOid` the same, `git status --short` empty after the runs. Compiled `out/` includes main's change (`out/src/page/features/editMode.js`: `rt.scroll.measure()`).

Interdiff: `git range-diff 2ad92058..a5db4e55 8fb2c773..6f884641` shows one difference, a blank line in `requirements/tiers/log.md`. Main's change (`git diff 2ad92058 8fb2c773 -- src`) is 5 lines in `editMode.ts`: `rt.scroll.measure()` when the reader turns edit mode on. It adds no focus call and moves nothing the CR's calls use.

Gates, cited and not rerun: `work/check-6f88464.log`: `compile passed`, `requirements-lint passed (371.5 s)`, `unit passed (857.2 s)`, `contracts passed`, `security passed`, `check: passed`, `exit 0`; `handoff CR-677`: `before push at 6f88464: just check: pass`.

Way out (the CR adds page tests; main's change touches what they run on; CI is red on a job over `src/page`): I ran the CR's five page test files, the two C5 tests 10 times and the one canvas test that failed in CI. Nothing else of the suite.

## Claims

C1 VERIFIED, carried from a5db4e5: the run is on 2ad92058 and main's change adds no `focus()` call.

C2 VERIFIED (6f88464). `grep -rnE "\.focus(\?\.)?\(" src/page`: 75 lines, 53 with `preventScroll`, as at a5db4e5; the CR's `src/` diff is unchanged by the rebase (range-diff). The table match and the head run of `focus-run.cjs` are carried from a5db4e5.

C3 VERIFIED (6f88464). `node --test` on `out/test/page/ownScroll.test.js`, `hostDialogs.test.js`, `modules/findBar.test.js`: `tests 71, pass 71, fail 0`. The failures on the old base are carried from a5db4e5 (`$W/new-tests-on-base.log`): main's change does not touch these calls.

C4 VERIFIED (6f88464). The C4 page tests are in the 71 passes above. The probe is carried from a5db4e5.

C5 VERIFIED (6f88464). `node $W/runs.cjs 1 10`: 10 of 10 `pass 2, fail 0`, 0 missed windows, 4.4 to 16.9 s. `node $W/runs.cjs files`: ownScrollInChromium `pass 9, fail 0`, 19.4 s. Result on base and file times carried from a5db4e5.

C6 VERIFIED (6f88464). `git diff --numstat 8fb2c773 6f884641 -- test`: the same counts as at a5db4e5 (hostDialogs +18/-0, findBar +19/-0, ownScroll +258/-6, ownScrollInChromium +239/-2, scrollProbe +7/-5), so no assertion changed. `unit passed` in the check log; readerScrollInChromium `pass 3, fail 0` in my run.

C7 FAILED (6f88464): see below. `requirements-lint` and `check` pass; neither a `just preflight` pass nor a green CI exists at this head.

C8 VERIFIED (6f88464). Its Chromium tests are in the 9 passes of ownScrollInChromium. Base failure and probe carried from a5db4e5.

C9 VERIFIED (6f88464). Same run (9/0). Base failure and probe carried from a5db4e5.

C10 VERIFIED (6f88464). Its page tests are in the 71 passes above. Base failure carried from a5db4e5.

## C7: CI red at 6f88464

`gh pr checks 800` after run 51618779704 ended (attempt 1): `embed` fail, `checks` fail (the aggregate job, one failure among its results: embed). All other run checks pass (static jobs, security, equality 1-4, visual 1-4, viewer-graph); real VS Code jobs skipped.

`embed` job 159549095012 (log in `work/scratch/embed-6f88464.log`): `tests 27, pass 25, fail 1, skipped 1`. The failure is `the canvas edits the workspace file and a saved review comment receives a same-thread Copilot reply`: `frame.waitForSelector: Timeout 30000ms exceeded`, waiting for `textarea[aria-label='Raw Markdown block']`, in `edit()` (edit mode on, then a click on the paragraph).
The same job passed at a5db4e55 (run 51610345111) and on main 8fb2c773 (run 51614046263). It is not red on the default branch.

Reproduction (`npm run build:canvas`, then `node $W/embed-runs.cjs <n> <label>`, Windows, log `$W/embed-runs.log`):
- head 6f88464: 10 of 10 runs get past the step that failed in CI, then stop later at compiled line 203 (`page.waitForFunction`, status `Saved.`);
- base 8fb2c773 (built in `out/verifier-base/`, removed afterwards): 5 of 5 stop at the same line 203. That later failure is this machine's, not the CR's.

So the CI failure was not reproduced, and by reading, `edit()` reaches none of the focus calls the CR changed. An intermittent test is the likely cause; it is not proven.

Way to close: re-run the `embed` job at 6f88464. Green closes C7 (a short pass then records it); red again at the same step needs a debugger.

## Images

Carried from a5db4e5: no image is new or changed.
