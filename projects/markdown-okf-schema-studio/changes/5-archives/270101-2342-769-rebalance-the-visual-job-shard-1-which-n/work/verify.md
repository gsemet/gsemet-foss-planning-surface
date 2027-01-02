# CR-769 verification

Result: VERIFIED
Head: b0dbc461af19ddcba6638cf146abbf89f86662af
open: none
Not part of this verdict: heavy run 53214542424 (the Driver follows it). No image: nothing visual.
Wording (PR body): 4 lines, at the end.

## 1. Visual job 1 is no longer near its limit (b0dbc46)

Command: `gh run view 53214396805 --json event,headSha,conclusion,attempt,jobs` (pull_request, head b0dbc461a, success, attempt 1). Seconds are job completedAt minus startedAt. Limit: `git grep timeout-minutes HEAD -- .github/workflows/ci.yml` gives 12 (720 s) at lines 279, 347, 401, 455, the four visual jobs.

| Job | base 9f30781c8 (run 53200751152, attempt 2) | head b0dbc46 | margin to 720 s |
| --- | --- | --- | --- |
| visual | 575 | 471 | 249 |
| visual-2 | 558 | 568 | 152 |
| visual-3 | 415 | 388 | 332 |
| visual-4 | 412 | 561 | 159 |

All four are `success`. Logs of jobs visual and visual-4 end with `ci-visual: passed`. One run is one sample: it does not show that a slow runner never reaches the limit.

## 2. Each moved test ran exactly once, in part 4 and not in part 1 (b0dbc46)

Command: `python -I work/verifier/compare_junit.py work/scratch` on the JUnit reports of run 53214396805 and of the base run 53200751152 (artifacts under `work/scratch/artifacts-<run id>/`). Output, whole: `work/verifier/evidence/junit-compare.txt`.

- plantUmlDrawnByHost 7, plantUmlPick 9, plantUmlTies 16: base part 1 = 7/9/16, head part 1 = 0/0/0, head part 4 = 7/9/16, head parts 2 and 3 = 0.
- Test cases: 243 (part 1) + 32 (part 4) = 275 = base part 1; 0 missing, 0 extra, 0 in both, 0 repeated (compared by file, suite and name).
- Node's `tests` count: 246 + 32 = 278 = base 278. It also counts the 3 tests with subtests (`testsuite` elements), none in the moved files.
- All pass, 0 fail, 0 skipped. Log of job visual-4 runs `node-test.mjs breakout-4` with the three files.

## 3. No timeout changed (b0dbc46)

- `git diff --stat origin/main...HEAD`: 8 files (CONTRIBUTING.md, docs/how-we-test.md, justfile, package.json, two requirements files, two build tests). Nothing under `.github/`; `git diff origin/main...HEAD -- .github` is empty.
- `git diff -U0 origin/main...HEAD | grep -niE '^[+-].*timeout'`: no line (grep exit 1).

## 4. The checks that cover the split ran and passed (b0dbc46)

- `justfile` diff: `ci-visual` runs `test:breakout-4` for number 4, with `STUDIO_REQUIRE_CHROMIUM=1`.
- Job static, run 53214396805: `check: release-tests passed (124.1 s)` (runs test/build/test_workflows.py), `check: requirements-lint passed`, `ci-static: passed`.
- Job static-unit, artifact `reports-static-unit-attempt-1`, `unit/tests-unit.xml`: the visualScope test cases are there with no failure, `the scope list covers every repository file that the visual stage imports` included; `ci-static: passed`.
- `gh pr checks 941`: every job listed is `pass`. PR head read again at the end: b0dbc461a, open, draft.
- Driver's note: `before first push at b0dbc46: just check: pass` (log `work/gates/just-check-r1.log`: `check: release-tests passed (216.5 s)`, `check: passed`). No suite run by me.

## Observations, no failure

- visual-2 (568 s, unchanged content) is the longest job, visual-4 (561 s) 7 s behind it; visual-4 is 14 s above the investigation's estimate of 538 to 547 s.

Wording: Deliverables: "| Visual job | Before | After (estimate from earlier runs) |" -> "| Visual job | Before | After (one CI run at b0dbc46) |"
Wording: Deliverables: "| 1 | 575 s to over 720 s | 463 to 561 s |, | 2 | 558 to 591 s | unchanged |, | 3 | 384 to 415 s | unchanged |, | 4 | 385 to 412 s | 538 to 547 s |" -> "| 1 | 575 s to over 720 s | 471 s |, | 2 | 558 to 591 s | 568 s |, | 3 | 384 to 415 s | 388 s |, | 4 | 385 to 412 s | 561 s |"
Wording: Known gaps: "The second visual job, unchanged here, is now the longest one (558 to 591 s against 720 s)." -> "The second visual job, unchanged here, and the fourth are now the longest (568 s and 561 s against 720 s, one run at b0dbc46)."
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green: all jobs of the pull request run passed at b0dbc46"
