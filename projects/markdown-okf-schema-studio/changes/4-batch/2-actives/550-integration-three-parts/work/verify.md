# Verify CR-550 Heavy integration job in three parts

Head: 531acfe4bca73c5c8cf90b82ecf8f27e3e8d5aad

Re-proof after the move ce1f7321..531acfe4 (conflict rebase onto CR-518 head 7e4189d8). All claims judged at 531acfe (full SHA above) unless marked carried.

## Local (Windows, worktree at the head)

1. Types and build clean. 531acfe. `npm run check-types` and `npm run compile`: no error output.
2. Unit tests of the split, merge and runner end. 531acfe.
   `node scripts/node-test.mjs unit "out/test/build/{trustedParts,runnerArgs,mergeIntegrationParts,integrationRunEnd}*.test.js"` -> `tests 36, pass 36, fail 0`.
3. Python contract tests. 531acfe.
   `uv run --no-sync python -m pytest test/build/test_ci_parts.py test/build/test_workflows.py test/build/test_select_e2e_run.py -q` -> `199 passed in 11.14s` (192 at ce1f732: the extra tests come from the CR-518 rebase base).

## CI: D7 heavy dispatches at 531acfe (gallery=false), `gh run view <id> --json status,conclusion,headSha,jobs`, full logs in work/scratch/logs/h-<id>.log

4. Runs and head: 47689125317 completed success, 47689135689 completed success, 47689145693 completed failure; headSha of all three = 531acfe4bca73c5c8cf90b82ecf8f27e3e8d5aad.
5. Every integration leg success in all three (start to end):
   - 47689125317: int(1) 7m43, int(2) 8m23, int(3) 3m35
   - 47689135689: int(1) 8m14, int(2) 9m07, int(3) 3m29
   - 47689145693: int(1) 8m00, int(2) 8m49, int(3) 3m28
6. No launch timeout: `grep -c 'LAUNCH TIMEOUT'` on each full log -> 0, 0, 0.
7. Part 1 trusted launch ("TRUSTED LAUNCH: trusted-suite.js part 1/2" to the `RUNNER EXIT` line after the last STEP done): 19:05:02 to 19:12:02 = 7m00 (420 s); 19:09:33 to 19:16:54 = 7m21 (441 s); 19:13:24 to 19:20:27 = 7m03 (423 s). All well under the 900 s deadline.
8. `report` success in all three. Each log: `integration part 1: passed, kept attempt 1 (e2e-integration-1-attempt-1)`, same for part 2 and part 3, then `integration parts: passed`.
9. stress (1) and (2): in all three runs steps "Run the stress rounds=success" and "Collect hang diagnostics=success" (from `--json jobs` step conclusions). Not opened: the stress artifacts' `hang-dumps/post-step/` folder (not claimed).
10. Real-input lines: `grep 'integration (2)' <log> | grep -c 'passed: real-input/'` -> 99, 99, 99; duplicate names (`sort | uniq -d`) -> 0 in each.
11. Perf job from CR-518 still green: `perf` success in all three (5m49, 5m23, 5m18); its "Collect hang diagnostics" step success.
12. D4 runner exit seen in integration (1) of all three: `RUNNER EXIT: every launch has ended but PipeWrap x6, ProcessWrap x1 still held the process; exiting now`.

## Run 47689145693 red on `visual` only
13. Jobs: `visual` failure; visual-2/3/4, integration 1-3, perf, stress 1-2, report all success. The visual log (work/ci-47689145693.log): `out/test/page/readerScrollInChromium.test.js:194:22 AssertionError: the key reached the page after the hold started: settle-run@0(0ms) scroll@200(80ms) layout@200+1pending(312ms) ...`, then `ci-visual: FAILED`. This is a timing assertion in a reader scroll test of the Chromium page suite. The same visual job (part 1) is green in the two other runs at the same head (47689125317, 47689135689). The CR changes no page code: `git diff --stat <CR-518 base>...HEAD` touches `src/page/` only for a 2-line comment (a `@implements_req` marker) in commentCompose.ts, which comes from the rebase onto CR-518, not from CR-550's logic. Judged unrelated (flaky timing); not proven by a re-run on main.

## Known, as briefed (carried)
- carried from ce1f732: D9 refusal covered by test_select_e2e_run (claim 3); Q1 kept legacy single-artifact branch; Q2 (default-gallery dispatch) not run, so the studio-site artifact built from three parts is not proven by CI.
- carried from ce1f732: earlier flakes at e2cc4d9 (runs 47681488607, 47681496453) were step timeouts with no launch timeout; not caused by this CR as far as observed.
- Not run: `just check`, `just preflight` (Windows runs static stages only); not claimed. Not checked: docs and SwRS wording beyond the file list, the PR description and Review box.

VERIFIED
