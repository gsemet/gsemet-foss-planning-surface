# CR-747 verification: VERIFIED

Head: 802e38f3948b157cc5ce66ea6d2553a01c853d85
open: none

PR 900 head = worktree head = the SHA above; base `origin/main` = merge base = `27cd6f626c59abdf3e01f7a5a0ffd6a9869b0dc5` (`git ls-remote`). Worktree clean before and after this pass.
Every claim below was judged at `802e38f`. Evidence: `verifier/evidence/before-after.md`.
Targeted tests were run although CI runs them: the CR changes what a check covers and adds one, and the evidence plan asks for it. No `just check`, `just unit` or suite run.

## Claims

C1 VERIFIED (802e38f). `just --summary` lists no `contracts`; `just contracts` answers ``error: justfile does not contain recipe `contracts` `` (exit 1). `git grep -nE "just contracts|test:contracts|\.contract\.js"` finds only `docs/unit-test-audit.md:12` (the dated table) and `:15` (the new note), `requirements/tiers/log.md:7` and `test/page/tableBreakout.test.ts:164`. `git ls-files "*.contract.ts" "*.contract.js"`: nothing.

C2 VERIFIED (802e38f). `uv run --no-sync ... python -m pytest test/build/test_check_runner.py -k "recipe or start_only_after_compile"`: `3 passed, 28 deselected` (17 steps, `unit` and `security` alone after `compile`, read from the real justfile). The whole file runs in `release-tests`: `check: release-tests passed` in CI `static` (job 162494606231) and `static-windows` (162494606580).

C3 VERIFIED (802e38f). `work/gates/check.log`: the summary has 17 rows, none `contracts`, and ends `check: passed`. Driver's note: `before first push at 802e38f: just check: pass`; the step logs are dated 13:26 to 13:37, after the commit (13:26:45). CI `static` at the head: same, no `contracts` row (the base job 162414388432 had `check:   contracts passed 0.6 s`).

C4 VERIFIED (802e38f). `just sphinx-check` run here: `304 passed in 141.85s`, exit 0; `out/reports/contract/tests-sphinx.xml` rewritten with `tests="304" failures="0"`. CI base and head reports: 304 and 304. The number in the PR is for the description pass.

C5 VERIFIED (802e38f). `node --test out/test/site/howWeTest.test.js`: all pass. `git diff origin/main..HEAD -- test/site/howWeTest.test.ts` is empty.

C6 VERIFIED (802e38f). `node --test out/test/build/testSuitePatterns.test.js`: 4 pass. The same compiled test against the base runner (27cd6f6): 3 fail, first one `0 !== 1` with `tests 0` (the base exits 0). Own patterns, real runner: `t/*.test.js` (wrong extension) and `old/**/*.test.mjs` (moved folder) exit 1 with `node-test: no test file matches "<pattern>" (suite unit)`; base: exit 0, `tests 0`. A moved explicit file exits 1 at both.

C7 VERIFIED (802e38f). Own run: `t/a.test.mjs` with `t/gone/*.test.mjs`: exit 1, only the empty one named, no marker file (the base ran `a` and exited 0). Two empty around one matching: two lines, nothing ran. The new test's S2 case passes at the head and fails on the base.

C8 VERIFIED (802e38f). Own run: `{t,gone}/**/*.test.mjs`: exit 0, both files ran, as with plain `node --test`. CI JUnit at the head: the four new cases `passed` in `static-unit` (job 162494606134) and `static-windows-unit` (162494606305).

C9 VERIFIED (802e38f). `node --test out/test/build/testFileLimit.test.js` (run with howWeTest, 19 tests in all): 19 pass, 0 fail, 0 skipped. Its source diff against the base is empty.

C10 VERIFIED (802e38f). CI JUnit, base push run 52498585349 (27cd6f6) against PR run 52522323852: unit 9417 -> 9421 on Linux and on Windows, the only names added are the four new tests, none removed, skipped 554 both sides; security 222 -> 222; clip-kit 70 -> 70. The one `failure` element in the unit report is a `todo` test (CR 617), the same on the base. The numbers in the PR are for the description pass.

C11 VERIFIED (802e38f). `just check` passed on this head, which sits on `origin/main` (C3). `gh pr checks 900`: every run check passes (`checks`, `static`, `static-unit`, `static-windows`, `static-windows-unit`, `security`, `embed`, `equality` 1 to 4, `visual` 1 to 4, `viewer-graph`, `report`, `visual-scope`); the real VS Code jobs are skipped on a PR.

## Beyond the criteria

- Runner against plain `node --test`, 16 cases (backslashes, absolute path, `./`, letter case on Windows, dot folder, extglob, `--option=value`): the head accepts what Node runs and refuses what Node runs nothing for. A folder argument is refused (the base also exited 1).
- One difference, documented in DELIV-054 and in the PR: an option's value given as a separate argument (`--test-name-pattern a`) is now refused. Every pattern of every `package.json` script matches files today, and no script passes such an option.
- Spec sections outside the criteria, read in the diff: DELIV-054 (S1 to S3, markers in code and tests), DELIV-024 and DELIV-048, the log entry, the documents; no `CHANGELOG.md` or `.github` change.

## Notes, no verdict effect

- The check is per pattern, as specified: one emptied folder of the `test:unit` brace list still passes unseen (`{t,gone}/**` is accepted).
- `AGENTS.md:51` still describes `test/` as "unit, contract, integration and visual tests"; no contract test is in `test/`. Stale since 2026-10-27; the specification does not name this line.
