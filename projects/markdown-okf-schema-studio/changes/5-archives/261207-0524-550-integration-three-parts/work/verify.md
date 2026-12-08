# Verify CR-550 Heavy integration job in three parts

Head: 0210e91d5aa220efe777a630d3f1587b891f2435

Re-proof after the move 85c757fc..0210e91d (rebase onto origin/main 73b10426, the final base). Claims judged at 0210e91d unless marked carried. PR https://github.com/gsemet/markdown-okf-schema-studio/pull/613: `gh pr view 613` -> `0210e91d... main draft=true`.

Logs: work/scratch/logs/run-<id>.log (`gh run view <id> --log`); artifacts: work/scratch/artifacts-<id>/.

## The move

1. Patch unchanged. `git range-diff 85c757fc~2..85c757fc origin/main..HEAD` -> `5ecb8d85 = d223ca0e`, `85c757fc = 0210e91d`. `git log origin/main..HEAD` holds those two commits only; `git status --short` is empty. The base change that touches a file of this CR (`realInput/run.ts`) adds one on-demand stress entry, `preview-group-lock`, outside the default run.

## Local (Windows, worktree at the head)

2. `npm run check-types`, `npm run compile`: no error output.
3. `node scripts/node-test.mjs unit "out/test/build/{trustedParts,runnerArgs,mergeIntegrationParts,integrationRunEnd}*.test.js"` -> `tests 36, pass 36, fail 0`.
4. `uv run --no-sync python -m pytest test/build/test_ci_parts.py test/build/test_workflows.py test/build/test_select_e2e_run.py -q` -> `199 passed in 13.51s`.
5. `just preflight`: work/preflight.log (written 23:03, after the rebase of 22:52:39). `check: passed`, `ci-static: passed`, `security-scan: passed for commit 0210e91d5aa220efe777a630d3f1587b891f2435`, `ci-security: passed`; no `error: recipe` line. The log records no exit code: exit 0 follows from the recipe, which exits with the count of failed stages and both stages passed. out/reports/check/unit.log: `tests 6021, pass 6013, fail 0, skipped 8`; release-tests.log: `585 passed`. Windows runs the static and security stages only. `handoff CR-550`: `before first push at 0210e91: just preflight: pass`.

## PR checks

6. `gh pr checks 613` (run 47707687334): 11 pass (checks, report, security, static, static-windows 7m33s, visual, visual-2, visual-3, visual-4, visual-scope, viewer-graph); heavy and release jobs skipping; none failing.

## Three heavy dispatches at this head (D7)

`gh run view <id> --json status,conclusion,headSha,attempt,jobs`: all three `headSha` 0210e91d, attempt 1.

| | 47707692107 | 47708793838 | 47708805986 |
|---|---|---|---|
| conclusion | success | success | failure |
| integration (1) / (2) / (3), success | 7m58 / 8m09 / 3m24 | 7m56 / 9m25 / 3m28 | 7m51 / 8m49 / 3m57 |
| `grep -c 'LAUNCH TIMEOUT'` (also LOST, HANG) | 0 (0, 0) | 0 (0, 0) | 0 (0, 0) |
| part 1 trusted launch | 420.9 s | 409.7 s | 422.4 s |
| stress (1) / (2), success | 7m45 / 9m53 | 7m56 / 10m29 | 8m18 / 9m03 |
| `passed: real-input/` in integration (2) / `failed:` | 99 / 0 | 99 / 0 | 99 / 0 |

7. Every integration leg green and no launch timeout in the three runs: the table. Trusted launch seconds = `TRUSTED LAUNCH: trusted-suite.js part 1/2` to the `RUNNER EXIT` line of integration (1); under the 900 s deadline.
8. Real input: in each run a node comparison of the integration (2) lines with `DEFAULT_RUN_NAMES` (built realInputNames.js) -> `names 99 logged 99 unique 99 same order true`; legs (1) and (3) have 0 such lines. `run.ts:390` asserts the run's step names equal that list.
9. Report merge: each log has `integration part 1: passed, kept attempt 1`, the same for 2 and 3, then `integration parts: passed`. In 47708805986 the `report` job still fails, on `FAILED acceptance: trust-security` only.
10. Stress hang dump: each run's log has `ci-hang-dump: done (out/reports/e2e/hang-dumps/post-step)` for both shards; `gh run download <id> -p 'stress-integration-*'` -> both artifacts of each run hold `e2e/hang-dumps/post-step/ps.txt`.
11. 47707692107 and 47708793838: `perf` success; no job failed.

## The red job of 47708805986: acceptance (trust-security)

`report` and `checks` are red only as its consequence. Log: work/ci-47708805986.log.

What failed: `STEP failed: trust-001-s1-restricted-edit (3230 ms): the file does not hold the edit` at 22:15:53.18. The wait before it had seen the document not dirty with the expected text; `readFileSync` then returned the text without ` Typed in Restricted Mode.` (trust-security.restricted.acceptance.ts, lines 59 to 64).

Proven:
12. The CR's explicit exit did not cause the failure. The assertion is thrown inside the restricted window's extension host. `finishProcess` is in the `.finally` of `mainAcceptance` (run-tests.ts), so it runs only after `runAcceptance` has settled. Its `RUNNER EXIT` line is at 22:16:25.55, 32 s after the failure and after the next window ended with `exit code: 0`. The failure was reported and the exit code kept: `Acceptance failed in: trust-security.restricted.acceptance.`, `recipe ci-acceptance failed with exit code 1`.
13. `git diff --stat origin/main..HEAD -- src test/integration/acceptance test/integration/acceptance-suite.ts test/integration/acceptanceRunner.ts test/integration/spawnedWindow.ts test/integration/realInput/harness.ts test/shared/hangWatchdog.ts package.json package-lock.json` -> empty: no product code, and neither the test nor the files that drive it, changed.
14. The one other changed module on this path is `launchWatchdog.ts` (spawnedWindow calls `watchLaunch` with `rootPid`), in the runner process. Its new verdict did not fire: 0 `LAUNCH LOST`, `HANG` or `TIMEOUT` lines.
15. The same step at the same head passed in the two other runs (`STEP done: trust-001-s1-restricted-edit`, 3539 ms and 2986 ms), both of which also ended through `RUNNER EXIT`.

Not proven:
- The cause of the failure. A race between the document reporting saved and the file's content is an inference, not shown.
- That it also happens on `main`: no run of `main` was checked, and it was not reproduced.

Judgment: no mechanism links it to this CR; treated as a step flake outside this CR's scope (`acceptance` is out of scope in the spec). It is not fixed here and a re-run does not close it (rule 12): the Driver should file it and name it in the PR body.

## Carried

16. carried from ce1f732: the D9 refusal is covered by test_select_e2e_run (claim 4); Q1 kept the legacy single-artifact branch; Q2 (default-gallery dispatch) was not run, so the studio-site artifact built from three parts is not proven in CI.

## PR description (for the description pass)

The body read at this head is stale: it says the PR is stacked on #612 and #616, names commits `5ecb8d85` and `85c757fc`, cites `just check` and one heavy run at 85c757f, and does not list the three runs above, which the spec asks the test plan to list. Not part of this verdict on the code; update it before handback.

Not checked: docs and SwRS wording (unchanged patch, claim 1). No background task was started.

VERIFIED
