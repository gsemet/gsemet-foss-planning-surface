# Verify CR-550 Heavy integration job in three parts

Head: 4dc083577e5028013dd9fe180a6de052bedd46a6

Re-proof after the move 531acfe4..4dc08357 (conflict rebase onto CR-518 head b2020b72). All claims judged at 4dc08357 (full SHA above). The PR is https://github.com/gsemet/markdown-okf-schema-studio/pull/613.

## Local (Windows, worktree at the head)

1. Types and build clean. 4dc08357. `npm run check-types` and `npm run compile`: no error output.
2. Unit tests of the split, merge and runner end. 4dc08357.
   `node scripts/node-test.mjs unit "out/test/build/{trustedParts,runnerArgs,mergeIntegrationParts,integrationRunEnd}*.test.js"` -> `tests 36, pass 36, fail 0`.
3. Python contract tests. 4dc08357.
   `uv run --no-sync python -m pytest test/build/test_ci_parts.py test/build/test_workflows.py test/build/test_select_e2e_run.py -q` -> `199 passed in 9.04s`.

## CI: D7 heavy dispatches at 4dc08357 (gallery=false)

Source: one `gh run view <id> --json status,conclusion,headSha,jobs` per run (durations = job completedAt - startedAt), plus full logs (`gh run view --log`, or the job logs API for run 3 while it was in progress) under work/scratch/logs/.

4. Head of all three runs: headSha = 4dc083577e5028013dd9fe180a6de052bedd46a6. Runs 47692771922 and 47692781064 completed success. Run 47692790566 completed failure, because of `static-windows` only (claim 12).
5. Every integration leg success in all three (job duration):

| run | int (1) | int (2) | int (3) | part 1 trusted launch |
|---|---|---|---|---|
| 47692771922 | 7m59 | 7m53 | 3m31 | 7m04 (424 s) |
| 47692781064 | 8m12 | 8m52 | 3m21 | 7m03 (423 s) |
| 47692790566 | 7m59 | 8m18 | 3m28 | 7m03 (423 s) |

   Trusted launch = from the `TRUSTED LAUNCH: trusted-suite.js part 1/2` line to the `RUNNER EXIT` line in integration (1): 19:40:16.99 to 19:47:21.45; 19:44:32.71 to 19:51:35.69; 19:48:17.78 to 19:55:20.72. All well under the 900 s deadline.
6. No launch timeout: `grep -c 'LAUNCH TIMEOUT'` on the logs (full logs of runs 1 and 2; integration (1), (2), (3) and perf job logs of run 3) -> 0 everywhere.
7. `report` success in all three. Runs 1 and 2: `integration part 1/2/3: passed, kept attempt 1 (e2e-integration-N-attempt-1)` then `integration parts: passed`. Run 3 (report ran at 20:01 after being queued): the same four lines, read from job 146224100527's log.
8. stress (1) and (2): in all three runs the steps "Run the stress rounds" and "Collect hang diagnostics" conclude success (from `--json jobs` steps). Not opened: the artifacts' `hang-dumps/post-step/` folder (not claimed).
9. Real-input lines: `grep 'passed: real-input/'` in the integration (2) log -> 99, 99, 99 lines; duplicate names (`sort | uniq -d`) -> 0 in each.
10. CR-518 perf job: `perf` success in all three (4m58, 5m26, 5m52); its "Collect hang diagnostics" step success in all three.
11. D4 runner exit seen in integration (1) of all three: `RUNNER EXIT: every launch has ended but PipeWrap x6, ProcessWrap x1 still held the process; exiting now` (x5/x1 in run 3).

## Run 47692790566 red on `static-windows` only
12. Jobs: `static-windows` failure (step "Run just ci-static windows", exit code 1, job 146218876199, 2m42); `checks` failure only because of it (`RESULTS: success failure ...`). All other jobs success (static, security, visual 1-4, viewer-graph, integration 1-3, perf, stress 1-2, acceptance, report). The job log (work/scratch/sw.log) shows `check: ... passed` for every step up to `contracts passed (3.3 s)` at 19:46:13, then `##[error]Process completed with exit code 1.` at 19:46:44 with no failure message printed. The cause is therefore not proven. The same job is green at the same head in the other two heavy runs (47692771922 7m, 47692781064 5m) and in the PR's own run 47692770589 (`gh pr checks 613`: static-windows pass 6m55s). The CR's evidence (integration, stress, report, real-input lines) does not depend on it. Judged an unexplained Windows-runner failure; the Driver should say so in the PR body, not call it a re-run proof.

## Known, as briefed (carried)
- carried from ce1f732: D9 refusal covered by test_select_e2e_run (claim 3); Q1 kept legacy single-artifact branch; Q2 (default-gallery dispatch) not run, so the studio-site artifact built from three parts is not proven by CI.
- carried from ce1f732: earlier flakes at e2cc4d9 (runs 47681488607, 47681496453) were step timeouts with no launch timeout.
- Not run: `just check`, `just preflight` (Windows runs static stages only); not claimed. Not checked: docs and SwRS wording beyond the file list, the PR description and Review box.

VERIFIED
