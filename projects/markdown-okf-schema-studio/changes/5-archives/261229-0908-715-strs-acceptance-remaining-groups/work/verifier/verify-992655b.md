# CR-715 verification

Result: NOT VERIFIED, for one sentence of the pull request body. C1 to C16 pass; no code change is needed.
Head: 992655bb7a71e504e7cb918c378375fed528d9ac

Failed: PR-BODY (heading "Pull request body"): Impacts names release tests as a step this change does not touch; the change adds 28 tests to it.

## Pull request body

PR 882 as posted (`updatedAt` 2026-12-29T04:21:24Z, `headRefOid` 992655bb), checked because the prompt asks for its claims.

PR-BODY FAILED, Impacts: "The runner was slower across steps this change does not touch (security 86 s and 144 s, release tests 82 s and 126 s)".
`git diff 191779a8..992655bb -- justfile` appends `test/build/test_check_scenario_coverage.py` to the `release-tests` recipe.
`check/release-tests.log` of the CI static reports: base "1038 passed in 77.52s", head "1066 passed in 119.64s"; 1066 - 1038 = 28, the tests of that file.
The durations are right, and security does show a slower runner; "does not touch" is false for release tests.
Fix: "The runner was slower: security, which this change does not touch, took 86 s and 144 s. Release tests (82 s and 126 s) also run the 28 new tests. The added trace takes about 6 s."

The other stated facts hold:

| Claim | Proof |
| --- | --- |
| `static` 4 min 10 s base, 6 min 31 s head | `gh` job durations, runs 52433141829 (job 162197462242) and 52446663490 (job 162242440137) |
| `requirements-lint` 118 s, 208 s; security 86 s, 144 s; release tests 82 s, 126 s | static job logs: "passed (118.2 s)", "(207.6 s)", "(85.5 s)", "(144.4 s)", "(81.8 s)", "(126.2 s)" |
| added trace about 6 s | head static log, the same `okfreq trace requirements --json` command: 04:16:36.55 to 04:16:42.61 = 6.1 s (10 s on this machine, the check 2 s) |
| before and after table (184, 184, 104 then 108) | C3, C10 |
| command-line report 106 of 108, site 108 | CI `requirements-report.json` at head: 106/108 (GFM-001, PREVIEW-001, linked to superseded behaviours); C10 |
| nothing under `src/`; no missing test; only other use case change | C15; C16; C11 |
| new tests fail on the previous code | by construction: at 191779a8 `scripts/check_scenario_coverage.py` does not exist (`git cat-file -e` exit 128) and no test file names `waivedPathsBody` (`git grep` exit 1) |
| one SwRS added, two corrected; no changelog | diff: DELIV-053 new, DELIV-036 and DELIV-001 corrected; no changelog file |
| local `just check` at 992655b | note "before first push at 992655bb: just check: pass"; `just-check.log` ends "check: passed" |
| review approved, committed as 992655b | `chantier log CR-715`: "r2 inspector approved at 191779a8", "r2 approved at 191779a8, committed as 992655bb" |
| CI green at 992655b | `gh pr checks 882`: 18 pass, 10 skipping (the jobs a pull request skips) |

The body renders, both images resolve, Impacts holds the images. No **UNVERIFIED:** claim.

## Specification

Judged at 992655bb7a71e504e7cb918c378375fed528d9ac against base 191779a85b526efd5d05863be699ba92ea5da4e8.
The change adds a check, so `just requirements-lint` was run here, on throwaway copies (`UV_PROJECT_ENVIRONMENT` the worktree's `.venv`,
`STUDIO_NPM=true`: the last line, `check:diagrams`, is a no-op there and is CI's proof). No `just check`, whole suite or gate was run.

C1: PASS. `requirements/config.yml` has `strs_test_coverage_mode: linked-swrs-and-acceptance-paths`. `just requirements-lint` on a copy of the head: exit 0, "755 requirements, 0 errors, 44 warnings", "0 files would change", "scenario coverage: 108 use cases, 184 paths tested and accepted, 0 waived; 3366 scenarios tested". CI static `check/requirements-lint.log` gives the same line; the PR quotes it.
C2: PASS. The same two logs: 0 errors; the warnings are W12 and W2 only; no W3 (W003) and no W4 (W004).
C3: PASS. `verifier/count.py` (own parse of the `scenarios:` fields and of `okfreq trace --json`): 108 live use cases, 184 paths, 184 tested, 184 accepted, 0 waived, 3366 non-exempt scenarios, none without a test (`verifier/evidence/c3-count-head.txt`). Equal to the line of C1.
C4: PASS. On the copy, each the only occurrence of its marker; `requirements-update` exit 0 then `requirements-lint` exit 1, at the check:
    walk: "requirements/tiers/strs/editing/StRS-MDOKFSTUDIO-EDIT-003.md: StRS-MDOKFSTUDIO-EDIT-003: paths with no "Tested by": S1"
    acceptance: "requirements/tiers/strs/tables/StRS-MDOKFSTUDIO-TABLE-003.md: StRS-MDOKFSTUDIO-TABLE-003: paths with no "Accepted by": S1"
    scenario: "requirements/tiers/swrs/editing/SwRS-MDOKFSTUDIO-EDIT-008.md: SwRS-MDOKFSTUDIO-EDIT-008: scenarios with no test: S5"
    The same three removals on the base: `requirements-lint` exit 0 (`verifier/evidence/before-after.md`).
C5: PASS. `uv run --no-sync ... pytest -p no:cacheprovider test/build/test_check_scenario_coverage.py -q`: "28 passed in 6.26s". Read: each rule, waived use case with no marker, blank reason, exempt behaviour, retired requirement, other coverage mode, missing or broken trace.
C6: PASS. Each path of the exceptions table has its marker in the folder the table names (`count.py` over the trace: TRUST-005 S2, TRUST-006 S1, WORK-007 S1, DELIV-001 to 007, EMBED-001, REVIEW-008 S1, PREVIEW-014 S2) and the check refuses none. `grep` of the script for requirement names and test folders: no match (exit 1).
C7: PASS. CI `viewer-graph` at head, 61 tests, 0 failed, 0 skipped, includes "on the site, both columns of each path of a waived use case show the waiver and its reason, whether or not a marker names its paths". PR image: both paths show "waived" and the reason under "Tested by" and "Accepted by".
C8: PASS. Own inputs to `waivedPathsBody` of the head (`verifier/waived_probe.mjs`, `verifier/evidence/c8-waived-form-probe.txt`): a waived row with no "Tested by" column, or with "Accepted by" renamed, throws "The page of the use case StRS-PROBE-001 has a waived path without the ..."; a body with no waiver is returned unchanged. CI `static-unit`: "a waived path whose two columns are not in the expected form stops the build, naming the use case".
C9: PASS. `chunks.test.ts` now requires a file or the waiver under each column of every path row of every use case page (more than 100 rows); CI `viewer-graph` ran it and "every active requirement has its page, ..." with 0 skipped. No use case is waived, so every path lists a file.
C10: PASS. PR image of the home: "StRS paths tested" 184/184, "StRS paths accepted" 184/184, "StRS covered" 108/108, scenarios 3374/3374, equal to my recount (C3). Base, from its CI report with okfreq's own rule, retired left out: 104/108; head 108/108 (`verifier/covered.py`, `verifier/evidence/c10-covered.txt`). The PR gives the before and after figures.
C11: PASS. 108 use case files on base and head; only `tested_in_files` and `accepted_in_files` differ, plus `derived_by` and one Links line of DELIV-002 (for DELIV-053, stated in the PR); `approved_by` and `approved_at` unchanged on the 17 approved (`verifier/evidence/c11-strs-diff.txt`).
C12: PASS. `howWeTest.test.ts` is not in the diff and its tests pass in CI `static-unit`. `linked-swrs-and-validation-test` is found only in the generic okfreq skill, dated log entries, tests, and two behaviours saying what okfreq does in that mode; no maintained page says the project still uses it.
C13: PASS. The trace holds tests markers for DELIV-053 S1 to S8 and DELIV-036 S1, S2, with `@implements_req` in the script and `frame.ts`. `just-check.log` (before the push): "check: passed", `check-limits` among its steps; no baseline file in the diff.
C14: PASS. CI green at the head (18 pass, 10 skipping); the PR gives both durations before and after (the faulty sentence about them is under "Pull request body").
C15: PASS. `git diff --name-only 191779a8..992655bb -- src .github uv.lock pyproject.toml package.json package-lock.json`: 0 files. `git grep "^acceptance_exemption: true" 992655bb -- requirements/tiers`: 0.
C16: PASS. My count on the base finds no path and no non-exempt scenario without its marker (`verifier/evidence/c3-count-base.txt`), so no gap to fill; the PR says so.

## Images

PR waived page (836x355) and home figures (1048x256), downloaded and opened: no user name, no home folder. Both pass. They are the same bytes as `../evidence/c7-waived-use-case-page.png` and `c10-home-figures.png`; taken before the commit, their content matches the head (C7, C10).

## Left behind

The base worktree and the head copy are removed; the worktree is clean at 992655bb. Raw CI logs and reports are under `scratch/verifier/`.
