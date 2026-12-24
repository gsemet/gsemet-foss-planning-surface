# CR-677 verification (batch-16), short pass on C7 after the CI re-run

Result: VERIFIED. C1-C10 hold at this head; CI is green there on the second attempt of run 51618779704.
Head: 6f88464198db07f199c28bee85e13180801385de
Base: 8fb2c7734cac0b2479fecc81da85d82156a4d69f
open: none

## Setup

This short pass judged C7 only. C1-C6 and C8-C10 are kept as the earlier pass at this same head (6f88464) judged them; that pass's proof, with C7 red, is in `work/verifier/verify-6f88464-embed-red.md`, and the rest of this section is its setup.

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

C7 VERIFIED (6f88464). `work/check-6f88464.log`: `requirements-lint passed (371.5 s)`, `check: passed`, `exit 0`. The PR's CI is green at the same commit: see below. No `just preflight` run, the CI is the other accepted proof.

C8 VERIFIED (6f88464). Its Chromium tests are in the 9 passes of ownScrollInChromium. Base failure and probe carried from a5db4e5.

C9 VERIFIED (6f88464). Same run (9/0). Base failure and probe carried from a5db4e5.

C10 VERIFIED (6f88464). Its page tests are in the 71 passes above. Base failure carried from a5db4e5.

## C7: CI green at 6f88464

`gh pr checks 800 --watch` to the end: every run check `pass`, `embed` (2m6s) and `checks` included; skipped, so not counted as green: stress, release-check, gallery, perf, integration, acceptance, toc-loop, pages, release, tag-release.
`gh run view 51618779704 --json headSha,attempt,conclusion`: `headSha` 6f88464198db07f199c28bee85e13180801385de, `attempt` 2, `success`. `gh pr view 800`: `headRefOid` the same, `MERGEABLE`, `CLEAN`; worktree `git rev-parse HEAD` the same.
`embed` job 159559058627 (log `work/scratch/embed-6f88464-attempt2.log`): `tests 27, pass 26, fail 0, skipped 1`.

Flake record (intermittent: same head, red then green, no code change):
- test: `the canvas edits the workspace file and a saved review comment receives a same-thread Copilot reply`, CI job `embed` (`just ci-embed`);
- run: 51618779704, attempt 1, job 159549095012 (log `work/scratch/embed-6f88464.log`), at 6f88464;
- symptom: `frame.waitForSelector: Timeout 30000ms exceeded` waiting for `textarea[aria-label='Raw Markdown block']` in `edit()` (edit mode on, then a click on the paragraph); `tests 27, pass 25, fail 1, skipped 1`;
- attempt 2: the same test passed in 5.3 s (job 159559058627).

The cause is not established. The earlier pass did not reproduce it in 10 local runs at this head (`work/verifier/embed-runs.log`).

## Images

Carried from a5db4e5: no image is new or changed.
