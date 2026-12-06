# Verify CR-550 Heavy integration job in three parts

Head: ce1f7321482d27531f0993f6d07a4c4d4307b677

All claims judged at ce1f732 (ce1f7321482d27531f0993f6d07a4c4d4307b677) unless stated.

## Local (Windows, worktree at the head)

1. Types and build clean. ce1f732. `npm run check-types` and `npm run compile`: no error output.
2. Unit tests of the split and merge. ce1f732.
   `node scripts/node-test.mjs unit "out/test/build/{trustedParts,runnerArgs,mergeIntegrationParts,integrationRunEnd}*.test.js"`
   -> `tests 33, pass 33, fail 0`; includes "--part 1, --part 2 and --part 3 select one part", "a --part the launcher cannot honour is refused, naming the argument", "parts 1, 2 and 3 together are the full integration run, in its order, with no launch twice".
   Wider run `node scripts/node-test.mjs unit "out/test/{core,build,shared}/**/*.test.js"` -> `tests 2310, pass 2306, fail 0` (the 4 others are skipped, not failed).
3. Python contract tests. ce1f732.
   `uv run --no-sync python -m pytest test/build/test_ci_parts.py test/build/test_workflows.py test/build/test_select_e2e_run.py -q` -> `192 passed`.
4. Stress step timeout. ce1f732. `grep -n timeout-minutes .github/workflows/ci.yml`: stress job line 612 = 30, its test step line 638 = 25; integration job 494 = 30, test step 524 = 20 (D6, D8).
5. `just ci-integration` usage text present: justfile line 522 `usage: just ci-integration [1|2|3]; got '$part'` (also pinned by test_ci_parts, claim 3).
6. Real-input names: `test/shared/realInputNames.ts` lists the default run; its header states 99 lines; the CI count in claim 9 is 99.

Not run locally (needs CI/Linux): `just check`, `just preflight` (project: Windows runs static stages; the handback note records `just check: pass` at ce1f732). I did not re-run them; not claimed.

## CI evidence: D7 dispatches at ce1f732 (gallery=false), `gh run view <id> --json jobs`, logs under work/scratch/logs/

7. Run ids 47685468351, 47685476968, 47685485970: each `completed success`, headSha ce1f7321482d27531f0993f6d07a4c4d4307b677. ce1f732.
8. Integration legs all success, durations (start to end):
   - 47685468351: int(1) 7m46, int(2) 9m02, int(3) 3m23
   - 47685476968: int(1) 8m00, int(2) 9m34, int(3) 3m27
   - 47685485970: int(1) 7m34, int(2) 8m10, int(3) 3m33
   Part 1 trusted launch (log "TRUSTED LAUNCH: trusted-suite.js part 1/2" to the end of the launch): 18:29:04 to 18:36:05 = ~7m01 (421 s); 18:30:46 to 18:37:44 = ~6m58; 18:39:14 to 18:46:03 = ~6m49. All well under the 900 s deadline.
9. No launch timeout: `grep -c 'LAUNCH TIMEOUT'` on each run log -> 0, 0, 0. ce1f732.
10. Real-input lines: `grep 'integration (2)' <log> | grep -c 'passed: real-input/'` -> 99, 99, 99; no duplicate names (`uniq -d` empty). Matches the 99 names. ce1f732.
11. `report` success in all three. Log of 47685468351 `just ci-report all`: `integration part 1: passed, kept attempt 1 (e2e-integration-1-attempt-1)`, same for part 2 and `part 3`, then `integration parts: passed`. Step "Download the integration stage reports" found e2e-integration-1/2/3-attempt-1.
12. stress (1) and (2): in each of the three runs "Run the stress rounds=success" and "Collect hang diagnostics=success" (`--json jobs` step conclusions); the step log ends `ci-hang-dump: done (out/reports/e2e/hang-dumps/post-step)`. I did not open the stress artifacts to list `hang-dumps/post-step/`; the step's own output names that folder.
13. D4 runner exit observed in the integration (1) logs of all three runs: `RUNNER EXIT: every launch has ended but PipeWrap x6, ProcessWrap x1 still held the process; exiting now`. The runner exits after the last launch instead of hanging.

## Known, as briefed
- Earlier dispatches at e2cc4d9: runs 47681488607 (preview-editing "relative Markdown link at fragment") and 47681496453 (checkbox-toggle "rendered Studio webview") were red from step timeouts, with no launch timeout or watchdog line. Observed flakes at an earlier head; I did not prove them caused by this CR, and the three redo runs at ce1f732 are all green.
- Q1 kept the legacy single-artifact branch; Q2 (default-gallery dispatch) not run, so the studio-site artifact built from three parts is not proven by CI here (the spec leaves it to the Chief of Staff's choice). D9 refusal covered by test_select_e2e_run (claim 3).
- D4 re-scoped (runner exits after manifest, root-gone watchdog, step naming): claim 2 (integrationRunEnd tests) and claim 13 cover it; the original PR #365 hang is not reproduced, as the investigation notes.
- Not checked: wording of docs and SwRS beyond the diff stat listing them (26 files); the PR description and Review box.

VERIFIED
