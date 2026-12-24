# CR-676 verification

Result: VERIFIED (C1 to C8), PR 799, pass 1.
Head: 11fe5be6a81bcaedbd7ea126f61e9a3a1c5dc7ae
open: none
Not re-run here (owed to CI): local `just ci-equality 4` and `just check`; CI at the head covers them.

## Claims

All judged at `11fe5be6a81bcaedbd7ea126f61e9a3a1c5dc7ae`; base `2ad92058611a341eb5c810e127b5763cb5f01bc6` (also `origin/main` by `git ls-remote`, and the branch on origin is at the head). Logs: `verifier/evidence/`. Local runs were made at 100% CPU.

C1 VERIFIED (11fe5be).
- Base, detached worktree with the head's test files (mark removed): `node --import ./scripts/register-myst-patches.mjs --test --test-name-pattern="an edited Studio is the loaded Studio: docs/user/review-comments" out/test/host-web/editEqualityInChromium.test.js`, exit 1, `tests 10, pass 0, fail 10` (9 cases and their suite). Each case: `after undo: the edited Studio is not the loaded one: content, token 276` (an insert point after line 79). Log `base-studio-review-comments.log`.
- Head, from CI (not a local run): `gh run view --job 159485710892 --log` (`equality (4)`, run 51599807316, headSha 11fe5be6): the 9 Studio cases of `docs/user/review-comments.md` pass, none carries a to-do reason.

C2 VERIFIED (11fe5be).
- Same CI log: the 9 Studio cases of `docs/how-we-test.md` pass, none carries a to-do reason.

C3 VERIFIED (11fe5be).
- `... --test out/test/page/editHandlesNearViewportInChromium.test.js` on the base with the new test file: exit 1, `pass 5, fail 1`; the failing test is "edit mode turned on after a scroll builds the bars of the blocks near the view as it is now", `actual: [ '53', '58', '63', '64', '66', '71' ], expected: []` (`base-page-test.log`).
- Same command at the head after `npm run compile`: exit 0, `tests 6, pass 6, fail 0, todo 0` (`head-page-test.log`).
- Own probe, mouse wheel 454 px then key `e`, zone margin 1, bars and handles after the toggle against those after a new measure (`resize`): base 16 against 23 (7 missing) on 20 groups, 11 against 16 on `docs/user/review-comments.md`; head 23 against 23 and 16 against 16 (`base-probe.log`, `head-probe.log`).
- Off with the toolbar button, scroll to 854, on again: head and base both 25 bars, no near block without a bar (`base-probe2.log`, `head-probe2.log`).

C4 VERIFIED (11fe5be).
- The new test passes at the head: `scrollY` 450 before and after the toggle, and 2 reads of the row-handle tables, which is one build (`src/page/features/handleZone.ts`: one read before and one in `widthAfter`). `editMode.ts` measures while `state.editMode` is still false, so the zone listener's `build()` returns at once.
- Probe: `scrollY before=454 after=454` (and 854, 854).

C5 VERIFIED (11fe5be).
- `git diff origin/main...HEAD -- test/page/editHandlesNearViewportInChromium.test.ts`: one import (`hintOver`) and one new test added, no other line changed. The 5 other tests pass at the head (`head-page-test.log`), "the elements a toggle and a block open touch do not grow with the size of the document" among them.

C6 VERIFIED (11fe5be).
- The PR's figures (47/45, 45/42, 211/208, 279/281 ms) equal the medians of `evidence/c6-toggle-time.txt`, 30 runs each.
- Short repeat, 10 runs each, base and head interleaved, CPU load 100% before and after (`scratch/verifier-toggle-time.cjs`, `toggle-time.log`), medians base/head: 1000 blocks top 63.7/63.6, scrolled 62.8/66.8; 4000 blocks top 253.2/254.3, scrolled 263.6/249.0 ms. The quartiles of each pair overlap: no slowdown beyond the spread.

C7 VERIFIED (11fe5be).
- `gh pr checks 799`: `equality (1)` to `equality (4)` pass; run 51599807316 has headSha 11fe5be6, conclusion success.
- The four job logs: `fail 0` in each; to-do counts 1, 3, 4 and 7 = 15 lines, 13 "change the frontmatter" and 2 `eq` role (add, remove). No other to-do.
- The local `just ci-equality 4` of the claim was not run again here; CI job `equality (4)` runs the same test command on that shard at the head.

C8 VERIFIED (11fe5be).
- `gh pr checks 799` and `gh pr view 799 --json headRefOid,statusCheckRollup` at head 11fe5be6: every check that ran is SUCCESS; integration, acceptance, perf, stress, release and pages jobs are skipped on a pull request.
- CI `static` log (job 159485522865): `check: requirements-lint passed (104.9 s)`, `check: format passed`, `check: release-tests passed`, `check: passed`; `static-unit` passes.
- `just check` did not pass locally (Driver's note `before first push at 11fe5be: just check: fail`: 1 release test and 2 unit tests under load, each passing alone). Not run again here. The project's gate accepts green CI at the same commit.

## Other

- Long gate: none run, no gate log to cite.
- No image captured; no visual change, so no screenshot is due.
- The base worktree was made at `out/verify-base` of the CR's worktree (inside `writes:`) and removed, with its `node_modules` junction. A first one made at `markdown-okf-schema-studio.worktrees/verify-676-base` was removed unused: the guard refused a write there: "refused: a shell write to C:/Users/user/Projets/markdown-okf-schema-studio.worktrees/verify-676-base/node_modules is outside the folders this agent may write in (...); the shell follows the same rule as Write and Edit".
- No background task started.
