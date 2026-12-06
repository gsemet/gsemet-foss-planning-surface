# Verify CR-550 Heavy integration job in three parts

Head: 85c757fca7d87ca07c1b7c989f595bd5002dab8b

Re-proof after the move 4dc08357..85c757fc (rebase onto CR-518 head e0349df3). All claims judged at 85c757fc unless marked carried. PR https://github.com/gsemet/markdown-okf-schema-studio/pull/613 (`gh pr view 613 --json headRefOid` -> 85c757fca7d87ca07c1b7c989f595bd5002dab8b, base main, draft).

## The move

1. Patch unchanged. 85c757fc. `git range-diff e0349df3..HEAD 4dc08357~2..4dc08357` -> `5ecb8d85 = 777d21eb`, `85c757fc = 4dc08357`. `git diff --stat b2020b72 e0349df3` (old base to new base): 25 files, style sheets, block edit split, `test/session/saveCommand.test.ts`, requirements; none under `test/build`, `test/shared`, `.github`, `scripts` or `justfile`.

## Local (Windows, worktree at the head)

2. Types and build clean. `npm run check-types`, `npm run compile`: no error output.
3. `node scripts/node-test.mjs unit "out/test/build/{trustedParts,runnerArgs,mergeIntegrationParts,integrationRunEnd}*.test.js"` -> `tests 36, pass 36, fail 0`.
4. `uv run --no-sync python -m pytest test/build/test_ci_parts.py test/build/test_workflows.py test/build/test_select_e2e_run.py -q` -> `199 passed in 14.82s`.

## PR checks

5. `gh pr checks 613`: 11 pass (checks, security, static, static-windows 7m47s, report, viewer-graph, visual-scope, visual 4m59s, visual-2, visual-3, visual-4), 10 skipping (heavy and release jobs). Run 47703672474: `headSha` 85c757fc, `success`.

## Heavy dispatch 47703676643

Source: `gh run view 47703676643 --json status,conclusion,headSha,jobs`, its full log (work/scratch/logs/run-47703676643.log) and artifacts (work/scratch/artifacts-47703676643/).

6. `headSha` 85c757fc; run `failure`, caused by `visual` only (claim 14); `checks` fails only as the aggregate. All other check jobs that ran succeeded.
7. Integration legs: (1) success 7m48, (2) success 8m25, (3) success 3m22.
8. `grep -c 'LAUNCH TIMEOUT'` on the full log -> 0.
9. Part 1 trusted launch: `TRUSTED LAUNCH: trusted-suite.js part 1/2` 21:24:56.419 to `RUNNER EXIT: every launch has ended but PipeWrap x6, ProcessWrap x1 still held the process` 21:31:58.299 = 421.9 s (7m02), under the 900 s deadline.
10. Part 3: `e2e-integration-3-attempt-1` integration-manifest.json: `status passed`, `part "3"`, `revision` 85c757fc, `dirty false`, 21:24:51 to 21:27:33; screenshot manifests for scroll, untrusted and reload. (The five-launch split itself is proven by claim 3.)
11. `report` success 0m52: `integration part 1: passed, kept attempt 1`, same for parts 2 and 3, then `integration parts: passed`.
12. Real input: integration (2) log has 99 `passed: real-input/` lines, 0 duplicates, 0 `failed: real-input/`; a node comparison with `DEFAULT_RUN_NAMES` of the built `realInputNames.js` -> `names 99 logged 99 same order true`. Legs (1) and (3): 0 such lines.
13. stress (1) success 7m58, (2) success 9m54; steps "Run the stress rounds" and "Collect hang diagnostics" success; log `ci-hang-dump: done (out/reports/e2e/hang-dumps/post-step)` in both; both `stress-integration-N-attempt-1` artifacts hold `e2e/hang-dumps/post-step/ps.txt`. `perf` success 5m46: `comment-selection: median 17.5 ms, maximum 40 ms (met)`, `comment-create: median 830.2 ms, maximum 1170 ms (met)`, `ci-perf: passed`.

## The red `visual` job

14. Not this CR's. 85c757fc. work/ci-47703676643.log: `pass 25, fail 1`; failed test `a key scroll made after a height change and before its settling pass is kept and reported` (readerScrollInChromium.test.js:194), an ordering assertion on timings: `the key reached the page after the hold started: ... key@200+1pending(343ms) ... hold-start@725(358ms)`. `git diff --stat e0349df3..HEAD` holds no file under `src/` or `test/page/`, and the justfile diff does not touch `ci-visual`. The same job at the same head passed in the PR run 47703672474 (claim 5, `visual pass 4m59s`). Judged a timing flake; its cause is not established. Rule 12 asks that it be fixed at its cause: the Driver should file it and name it in the PR body.

## Carried

15. D7 repetition: carried from 4dc0835: same patch (claim 1); runs 47692771922, 47692781064, 47692790566 had every integration leg green (7m59/7m53/3m31, 8m12/8m52/3m21, 7m59/8m18/3m28), 0 `LAUNCH TIMEOUT`, trusted launch 424/423/423 s. Run 47692790566 was red on `static-windows` only, cause not proven. At 85c757fc there is one heavy dispatch, not three.
16. carried from ce1f732: D9 refusal is covered by test_select_e2e_run (claim 4); Q1 kept the legacy single-artifact branch; Q2 (default-gallery dispatch) not run, so the studio-site artifact built from three parts is not proven by CI.

Not run, not claimed: `just check`, `just preflight` (no long gate is configured for this CR). Not checked: the PR description and Review box, docs and SwRS wording. No background task was started.

VERIFIED
