# Local runs of round 1 (2026-12-23)

Worktree at base `ea6babe6` with the round 1 changes, not committed. Windows, Git Bash, Chromium installed, web host bundle built (`npm run bundle`, `npm run bundle:web-host`). One machine, so no figure here says anything about the CI time target.

| Command | Last line | Counts | Time |
| --- | --- | --- | --- |
| `just ci-equality 3` | `ci-equality: passed` | 78 tests, 75 passed, 0 failed, 0 skipped, 3 to-do | 222 s |
| `just ci-static unit` | `ci-static: passed` | 8362 tests, 8310 passed, 0 failed, 27 skipped, 25 to-do | 1255 s |
| `just ci-static windows-unit`, run 1 | `ci-static: FAILED` (printed before the `just` error line) | 8309 passed, 1 failed | `unit` 1341 s |
| `just ci-static windows-unit`, run 2, final tree | `ci-static: passed` | `unit` passed | `unit` 1147 s |
| `just ci-static checks`, run 1 | `ci-static: FAILED` | `release-tests` 10 failed, `check-limits` 1 problem | |
| `fnm exec -- just ci-static checks`, run 2, final tree | `ci-static: passed` | every step passed | `check` 126 s |
| `just check-secrets`, final tree | `check-secrets: passed (blocking findings 0, failures 0)` | new 0, allowed 7 | |

## The failures of the first runs

- `windows-unit`, run 1: `Auto measures a table again on a real resize while a cell is edited` (`test/page/tableBreakout.test.ts`), `page.waitForFunction: Timeout 30000ms exceeded`. The same test passed in the `unit` run before it (same commands), alone afterwards in 1.5 s, and in run 2. This change touches neither the test nor the code it reads.
- `checks`, run 1, `release-tests`: the 10 tests of `test/build/test_copilot_plugin_publish.py` fail with the scoop `node` shim on `PATH` (cause 1 of "Local `just check`" in `measures.md`). With the `node` of `fnm exec` they pass.
- `checks`, run 1, `check-limits`: `test/build/test_workflows.py` had 1555 lines, over the limit of 1500. The new `ci-equality` tests moved to `test/build/test_equality_job.py`. Fixed.

## Note on `unit` here

`just unit` runs the edit equality tests too when Chromium starts, as it did before this change. The CI static jobs have no Chromium and skip them. This is why `unit` takes about 20 minutes on this machine.
