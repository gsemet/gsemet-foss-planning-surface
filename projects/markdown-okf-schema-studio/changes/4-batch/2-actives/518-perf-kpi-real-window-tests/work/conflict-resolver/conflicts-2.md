# Conflicts, rebase 2 (onto CR-551, ed0b76c8)

Result: rebased as f1dda10d (measure) and 8b1ae4c0 (maximums); no merge commit.

## Commit 1 (5f3ac69d)

- `.agents/guidelines/ci.guidelines.md`: kept CR-551's concurrency sentences and added this CR's "A red `perf` does not fail `report` or `checks`: it blocks only the tag (rule 14)." right after "of each job.".
- `justfile` (release-tests pytest line): kept CR-551's list (with `test_ci_concurrency.py`) and added `test_perf_workflows.py`. The Windows preflight skip line was not touched by CR-551; it keeps "perf" (acceptance, perf, report and gallery).
- `SwRS-MDOKFSTUDIO-CORE-076.md`:
  - scenarios: CR-551 keeps S13 (Superseded pull request runs); the perf scenario becomes S14.
  - tested_in_files: both files kept (`test_ci_concurrency.py` and `test_perf_workflows.py`).
  - normative text: CR-551's text (with the concurrency sentence) plus `perf` in the heavy jobs list.
  - scenario sections: S13 table and known limit from CR-551, then the perf table renamed S14.
  - verification notes: CR-551's Method with the perf sentence (renamed S14) added before "The campaign captured by a browser...", this CR's Criteria ("those five").
- Renamed `CORE-076#S13` to `#S14` in test/build/test_perf_workflows.py (and its docstring), test_workflows.py (tag-release test, this CR's marker only), perfLaunch.test.ts, reportPaths.test.ts, runnerArgs.test.ts. CR-551's markers in test_ci_concurrency.py stay S13.
- `requirements/tiers/log.md` (auto-merged): the CR-518 entry now says S14; CR-551's entry untouched.

## Commit 2 (7e4189d8)

- `requirements/tiers/log.md`: kept this CR's calibrated-maximums text (40 ms, 1170 ms, runs named), dropped the "placeholders" text, kept S14.
- ci.yml (both commits): auto-merged; the perf job adds no concurrency of its own (the workflow-level block of CR-551 applies).

## Gates (in the worktree)

- `just requirements-update`: ran; 0 indexes updated, 0 projections updated; tree clean after it.
- `just requirements-lint`: ran; main paths and use case diagrams pass (only existing W2 warnings of other files).
- `uv run --no-sync pytest test/build/test_perf_workflows.py test/build/test_workflows.py test/build/test_ci_concurrency.py test/build/test_check_runner.py -q`: 170 passed.
- `just check` (fast gate): passed, all 15 steps (185.9 s).
