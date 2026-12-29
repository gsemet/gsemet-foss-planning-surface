# CR-747 verification: VERIFIED (delta after the stack move)

Head: f2b88ee27fa8f3b3c04a14e4d9be9ae99c81c93e
open: none

Old head `802e38f` (VERIFIED) on `27cd6f6`; new head on base `90dea39` (CR-742), pushed to PR 900 (`git ls-remote` `refs/pull/900/head` = worktree HEAD; worktree clean).
`git range-diff 27cd6f6..802e38f 90dea39..f2b88ee`: one commit, the same added and removed lines; only context differs (`package.json`, `requirements/tiers/log.md`).
The base changes none of `justfile` or `scripts/`; in `package.json` it only adds one explicit file to `test:breakout`.
CI: run 52529890429 at this head, all run checks pass (below). Its jobs check out `Merge f2b88ee into cea3e07f`; `cea3e07` is an ancestor of the head, so the tree is the head's.
No test, gate or `just check` run by this pass. Logs and reports read: `work/scratch/ci-*-f2b88ee*`, `work/gates/verifier-ci-watch-f2b88ee.txt`.

## Claims

C1 VERIFIED (f2b88ee). `just --summary` in the worktree lists no `contracts`. `git grep -nE "just contracts|test:contracts|\.contract\.js" f2b88ee`: only `docs/unit-test-audit.md:12` and `:15`, `requirements/tiers/log.md:16`, `test/page/tableBreakout.test.ts:164`. `git ls-files "*.contract.ts" "*.contract.js"`: nothing.

C2 VERIFIED (f2b88ee). `test_check_runner.py` runs in `release-tests`: `check: release-tests passed` in CI `static` (job 162520324209, 103.3 s) and `static-windows` (162520324846, 205.4 s).

C3 VERIFIED (f2b88ee). The `just ci-static checks` summaries of both jobs have no `contracts` row and end `check: passed`, `ci-static: passed`. The local `just check` summary with 17 rows is carried from 802e38f: the move changes neither `justfile` nor `scripts/`.

C4 VERIFIED (f2b88ee). CI `static`: `uv run ... pytest sphinx/tests/... --junitxml=out/reports/contract/tests-sphinx.xml`, `304 passed`; `static-windows`: `304 passed`.

C5 VERIFIED (f2b88ee). CI unit JUnit, Linux and Windows: `howWeTest.test.js` 13 cases, all passed (the base changed two lines of `docs/how-we-test.md`). The CR's diff does not touch `test/site/howWeTest.test.ts`.

C6 VERIFIED (f2b88ee). CI unit JUnit, Linux and Windows: `testSuitePatterns.test.js` 4 cases, all passed. The failure of the new test on the base runner is carried from 802e38f: runner and test are unchanged.

C7 VERIFIED (f2b88ee). The S2 case (one matching, one empty pattern, nothing ran) is among the 4 passed. Own run carried from 802e38f: `scripts/node-test.mjs` unchanged by the move.

C8 VERIFIED (f2b88ee). The S3 case (braces and `**`) is among the 4 passed on Linux (`static-unit`, job 162520324511) and Windows (`static-windows-unit`, 162520324759).

C9 VERIFIED (f2b88ee). CI unit JUnit, both systems: `testFileLimit.test.js` 6 cases, all passed; the CR does not change its source.

C10 VERIFIED (carried from 802e38f: the CR removes no test and its patch is unchanged; the counts against the base there were unit +4, security and clip-kit equal). At f2b88ee the unit report holds 9460 cases on each system, 556 skipped; its one `failure` element is the `todo` CR 617 test. The numbers in the PR body are those of 802e38f.

C11 VERIFIED (f2b88ee). `gh pr checks 900 --watch`, exit 0: `checks`, `static`, `static-unit`, `static-windows`, `static-windows-unit`, `security`, `embed`, `equality` 1 to 4, `visual` 1 to 4, `viewer-graph`, `report`, `visual-scope` pass; the real VS Code jobs are skipped on a PR. No local `just check` is recorded at f2b88ee (the last is `before first push at 802e38f: just check: pass`); CI runs its steps at this head in `static`, `static-unit` and `security`.

## Beyond the criteria

- Every explicit test file named in a `package.json` script has a source at f2b88ee (50 files, the base's new `dropNoticeInChromium.test.ts` included).
- Carried from 802e38f: the runner against plain `node --test`, and the reading of the spec sections outside the criteria.

## Notes, no verdict effect

- The PR body still states its local gates, review and CI proofs at `802e38f`, which is not in the new head's history (`$CHANTIER ship` reports lines 47 to 49). Not judged here; the description pass at `802e38f` does not cover this head.
- The check is per pattern, as specified: one emptied folder of a brace list still passes unseen.
- `AGENTS.md` still describes `test/` as holding contract tests; the specification does not name that line.
