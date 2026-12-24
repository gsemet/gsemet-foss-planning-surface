# CR-669 verification: VERIFIED

Head: cc2e3a2b43be19862d6c615d3474696340e3ee84

PR 790, CI run 51473419657. Base of the comparison: ee56682cad38797b7f35f8f54d98508b8e8aae9b (PR 791, run 51448783037).
Points 1, 2, 3, 5, 6, 7, 8 and 9 of the specification's evidence: proven. Image look: clean.

open: none

Every claim below is judged at `cc2e3a2b43be19862d6c615d3474696340e3ee84`. Proof files are in `verifier/evidence/`, the scripts that made them in `verifier/evidence/scripts/`.

## Head and forge checks

- `git rev-parse HEAD`, `gh pr view 790 --json headRefOid` and `git ls-remote` of the branch: all `cc2e3a2b...`. `git status --short`: empty. PR 790: OPEN, draft.
- `gh pr checks 790`: pass for checks, static, static-unit, static-windows, static-windows-unit, security, equality (1) to (4), visual, visual-2, visual-3, visual-4, visual-scope, viewer-graph, embed, report. Skipped: pages, gallery, integration, acceptance, perf, release, release-check, stress, tag-release, toc-loop.
- `gh run view 51473419657`: headSha `cc2e3a2b...`, pull_request, success, attempt 1. `gh run view 51448783037`: headSha `ee56682c...`, pull_request, success, attempt 1.
- Gate: this project has no long gate (`handoff CR-669`: "none in chantier.yaml"), so none was run; the forge checks above are the gate at this head.

## Points 1 to 3: split, shards, gate

- One case run here, under the card's exception (the change adds this check): `.venv/Scripts/python.exe -m pytest -p no:cacheprovider "test/build/test_check_runner.py::test_the_two_ci_scopes_of_a_system_run_together_what_its_scope_runs" -v` -> 2 passed in 52.13s (`[checks-unit]`, `[windows-checks-windows-unit]`). The rest is read from CI.
- Point 1, split of the static jobs: the case above; unknown `STUDIO_STEPS_ONLY` names are refused by cases that pass in release-tests (946 passed, both OSes).
- Point 2, shards: head unit JUnit has "each document of the equality corpus is in exactly one shard" and "the matrix of the job `equality` has exactly the shards of the equality tests", both passed. The diff of `editEqualitySharding.test.ts` is its header comment only.
- Point 3, gate: `test_visual_scope.py` covers failure, cancelled and skipped-in-scope of equality, static-unit and static-windows-unit, and the six accepted skips; `ci.yml` job `checks` needs the three jobs and requires six "skipped". `ci-equality` and its place in preflight are tested by `test_equality_job.py` (the specification names `test_workflows.py`; the move is recorded as an autonomous decision).

## Point 5: local runs

- Accepted: `evidence/local-runs.md`, `just ci-equality 3` passed (78 tests, 75 pass, 3 todo, the counts of CI shard 3), `just ci-static unit` passed, `just ci-static windows-unit` passed on run 2 (run 1: one tableBreakout time-out).
- They ran at the first version. `evidence/scripts/round1.py`: the non-comment changed lines of `justfile` (41), `scripts/run-steps.sh` (27) and `test/page/editEqualityCorpus.ts` (10) are the same then and now. Later edits: CI time limits, docs, tests.

## Point 6: same tests, same results

`evidence/scripts/compare.py` (report artifacts) -> `evidence/compare-reports.txt`; `equality.py` -> `evidence/compare-equality.txt`; `pytest --collect-only -q` at both SHAs -> `evidence/compare-release-tests.txt`.

| Set | Base | Head | Difference by name |
| --- | --- | --- | --- |
| unit, ubuntu and windows | 7599 pass, 424 skipped, 1 to-do | 7600, 424, 1 | only head: "the matrix of the job `equality` has exactly the shards of the equality tests" (passed) |
| Sphinx contract, both OSes | 304 pass | 304 | none |
| node `contracts` step | 0 tests | 0 | none |
| security, both OSes | 179 pass | 179 | none |
| clip-kit, both OSes | 70 pass | 70 | none |
| viewer-graph | 57 pass | 57 | none |
| breakout | 110 pass | 110 | none |
| visual scenarios | 570 pass, partial False | 570, False | none |
| equality | 303 pass, 24 to-do, 0 skipped | 303, 24, 0 | none (30 suites both) |
| release-tests, both OSes | 901 pass, 0 skipped | 946, 0 | 48 new ids, 3 old ids renumbered |

- The unit "failed: 1" in `compare-reports.txt` is one to-do case that fails, the same on both sides (`CR 617: the same create costs the same characters...`).
- The 3 release-test ids only at base are `test_checks_fails_on_every_other_combination[results16..18-true]`: positional ids. `evidence/scripts/params.py`: all 19 base combinations exist at head (old 16 to 18 are head 23 to 25). Net new: 45.
- No test run before is skipped now. Other job counts are the same: security job pytest 7 and 54, embed 24 tests with 1 skipped.

Wording for `work/pr-body.md`, in place of the UNVERIFIED line:

> The tests run before (run 51448783037) and after (run 51473419657) were compared by name and result: unit, contracts, security, clip-kit, release-tests, breakout, equality and the visual scenarios. No test is missing or newly skipped. The only additions are this change's own tests: 1 unit test, and release tests from 901 to 946 (3 combination ids of the `checks` gate test were renumbered; their cases still run).

## Points 7 and 8: times

- `evidence/scripts/times.py` (Actions API, creation of the first job to end of `checks`) -> `evidence/times.txt`.
- Before: 17.27, 12.50, 18.18, 15.05, 16.27 min; median 16.27, max 18.18.
- After, run 51437153110 at `968024a` attempts 6 to 10: 8.38, 8.63, 8.22, 8.43, 8.55; median 8.43, max 8.63; runner waits 0.23 to 0.90 min; all jobs success. Target of 10 minutes met.
- Attempts 1 to 5 each have a job that waited over 1 minute (4.38 to 46.98), so they are rightly left out.
- Other sets agree: `10d6b62` run 51417121416, five attempts, median 8.25, max 8.70; head run 51473419657, 7.67.
- Carry to this head: `git diff 968024a4 HEAD -- justfile .github/workflows/ci.yml scripts test/page/editEqualityCorpus.ts package.json package-lock.json` is empty.
- Every job cell and run row of the tables in `pr-body.md` matches `times.txt`. Wording only: the row "`visual-scope`, `checks` | 0.2, 0.1" lists per-job medians under median/longest columns (longest `visual-scope`: 0.3).
- Time limits: `ci.yml` lowers static 15 to 8, static-windows 20 to 11, visual jobs 20 to 12, and sets 10, 15, 14 on the new jobs; none raised.

## Point 9: diagrams shard

- The explanation in `pr-body.md` matches `work/investigator/diagrams-cost.md` and its logs (srcdoc 20,115,464 characters against 1.07M for blocks, named 10 times per case, no wait or retry). Not measured again. The measures are local Windows ones, not a CI profile.

## Image look

- The PR body carries no image. The changed `images/how-we-test/test-levels.svg`, rendered to `verifier/evidence/test-levels.png` and opened: no username, no home folder, labels inside their boxes.

## Not judged

- The PR's description as a whole. For the driver: its line "Review: approved, the change as committed at `cc2e3a2`" has no matching note in `handoff CR-669`, whose last inspector approval is at `968024a4`.
