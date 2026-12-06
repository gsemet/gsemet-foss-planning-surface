# Visual CI stage in four parts balanced by measured duration

## Goal

The two visual jobs are the critical path of every pull request in the visual scope. In run
47632307349 (push to `main`, 1.15.1), `visual` and `visual-2` each spent about 7.5 minutes in
`just ci-visual <part>` (448 s and 450 s), then `report` took 49 s; across the last 30 pull
requests a CI run took 476 to 691 s. After this change the visual campaign runs in four parts, in
four jobs side by side, with the e2e groups spread over the parts by their measured duration, so
that the slowest part and therefore the pull request's critical path shrink. The target is a
critical path near 6 minutes; that figure is an estimate from one run and is measured, not
assumed (see "Evidence").

The required aggregate job keeps its name, `checks` (ci.guidelines.md, rule 6): branch protection
does not change. `docs/how-we-test.md` is updated in the same pull request (rule 16), and so is
every file that names the visual jobs, including the users of `scripts/visual-scope-paths.txt`.

Source: `intake/request.md`, the owner-approved plan of 2026-12-06 (wave 2, CI speed). Budget: 3
rounds. Stack: this CR builds on the stack after `ci-concurrency-pr` (its pull request is based on
that branch, not on `main`).

This CR has no `02-answers.md`: no grill answer exists. Every decision below is either stated by
the request or keeps the current behaviour of the code; every other choice is a question at the
end. The specification is written for the shape of question Q1 (four named jobs); the sections
that change with another answer say so.

## Measured baseline (run 47632307349)

Per job, from the step timings (`gh run view 47632307349 --json jobs`):

| Cost | `visual` | `visual-2` |
| --- | --- | --- |
| job start to `just ci-visual` (checkout, toolchains, `just dev-ci visual`) | 54 s | 66 s |
| `npm run visual:render` (compile, bundle, render fixtures) | about 28 s | about 25 s |
| `capture.py --part N` | about 397 s | about 425 s |
| `npm run test:breakout` (part 1 only) | 22 s | none |
| upload of the reports | 4 s | 5 s |

Per e2e group, from the timestamps of the `passed: <group>/<scenario>` lines of the two job logs:
the time from the last line of the previous group of the same part to the last line of this
group. It is approximate (four capture threads overlap two neighbouring groups) and comes from one
run.

| Group | Scenarios | Seconds | Group | Scenarios | Seconds |
| --- | --- | --- | --- | --- | --- |
| rendering-core | 33 | 68 | theme-zoom | 13 | 20 |
| code-blocks | 23 | 32 | toolbar-navigation | 45 | 85 |
| gfm | 14 | 16 | block-editing | 58 | 80 |
| myst | 47 | 63 | palette-slash | 43 | 100 |
| diagrams | 38 | 54 | table-editing | 34 | 54 |
| frontmatter-schema | 35 | 41 | review-annotations | 37 | 53 |
| frontmatter-editing | 9 | 23 | lifecycle-sync | 23 | 29 |
| layout-width | 91 | 106 | trust-security | 4 | 5 |

Total capture about 829 s, plus 22 s of breakout tests in part 1: an even split is about 213 s of
tests per part. With the fixed cost of a part job (about 60 s of setup, 28 s of render, 5 s of
upload), a part job takes about 5.2 to 5.7 minutes depending on the split (question Q2), and the
critical path (`visual-scope`, the slowest part, `report`, `checks`) about 6.1 to 6.6 minutes.
Runner time grows by two jobs' fixed cost, about 3 minutes per run in the visual scope.

## What changes

### 1. `test/visual/capture.py`: four parts

- `VISUAL_PARTS` (line 446) holds four parts, keys `1`, `2`, `3`, `4`, every group of
  `test/shared/e2eGroups.ts` in exactly one part (the rule `parts_problem` already enforces,
  unchanged). The groups are assigned by measured duration: the coder takes the per-group seconds
  from the `passed:` timestamps of the `visual` and `visual-2` logs of the newest green push run
  of `main` (the method of the table above; the run id goes in the comment above
  `VISUAL_PARTS`), counts the 22 s of `test:breakout` in part 1 (it stays in part 1, as today), and
  picks the split whose slowest part is the smallest under the constraint of question Q2. With the
  table above, the best split that keeps the groups in their e2e order is:
  - part 1: rendering-core, code-blocks, gfm, myst (179 s, plus 22 s of breakout tests);
  - part 2: diagrams, frontmatter-schema, frontmatter-editing, layout-width (224 s);
  - part 3: theme-zoom, toolbar-navigation, block-editing (185 s);
  - part 4: palette-slash, table-editing, review-annotations, lifecycle-sync, trust-security
    (241 s).
- The comment above `VISUAL_PARTS` (lines 444 and 445) names the four jobs, the measured run and
  the rule of the split. The `--part` help text (line 484) names the four jobs.
- `--part` keeps `choices=sorted(VISUAL_PARTS)`, so `--part 3` and `--part 4` are accepted and
  `--part 5` is a usage error (exit 2). The part files stay `run-manifest.part-N.json`,
  `INDEX.part-N.md` and `MACHINE-CHECKS.part-N.md` (`report_names` in
  `test/visual/capture_report.py`, unchanged).

### 2. `test/visual/merge_parts.py`: merge four parts

- `PARTS = (1, 2)` becomes `(1, 2, 3, 4)`. It is not imported from `capture.py` (that module loads
  the browser stack); a test asserts it equals the keys of the shipped `VISUAL_PARTS` (section 6).
- The refusal "the manifests of part 1 and part 2 are missing and no full run manifest stands in
  for them" names every part of `PARTS` ("the manifests of parts 1, 2, 3 and 4 are missing ...").
  The per-part refusal "part N manifest is missing (run-manifest.part-N.json)" already loops over
  `PARTS` and lists every missing part.
- The module docstring names the four jobs and `--part 1` to `--part 4`.
- Everything else (same revision and run id, every render scenario in a part, the same verdict for
  a scenario captured in two parts, a canonical scenario counted once, the campaign alignment
  under a pinned run id, the line `visual part N: <status>, <n> scenarios, <s> s`) works over any
  number of parts and does not change.

### 3. `justfile`

- `ci-visual PART=""` (line 463): accepts `""`, `1`, `2`, `3`, `4`; anything else prints
  `usage: just ci-visual [1|2|3|4]; got '<part>'` and exits 2 with nothing run. Part 1 runs
  `test:visual -- --part 1` then `STUDIO_REQUIRE_CHROMIUM=1 test:breakout`, as today; parts 2, 3
  and 4 each run `test:visual -- --part N`. With no part, it empties the screenshot folder and the
  first-gap and width-margins reports, runs parts 1 to 4 one after the other (part 1 with its
  breakout tests), then `merge_parts.py`; a red step does not stop the next ones and the target
  ends with `ci-visual: passed` or `ci-visual: FAILED`, as today. `just preflight` keeps calling
  `just ci-visual` with no part (rule 7).
- The comments above `ci-visual` (lines 455 to 462) and `ci-report` (lines 646 to 648) say four
  parts and name the four jobs. `ci-report` itself does not change: it runs `merge_parts.py`,
  which reads every part.

### 4. `.github/workflows/ci.yml`

- Two new jobs, `visual-3` and `visual-4`, copies of `visual-2` (lines 238 to 286) with
  `just ci-visual 3` and `just ci-visual 4`: `needs: visual-scope`, the same plain `if:
  needs.visual-scope.outputs.visual == 'true'`, `timeout-minutes: 15` (rule 11 keeps 15 for these
  jobs), the output `artifact: e2e-visual-<n>-attempt-${{ github.run_attempt }}`, the upload of
  `out/reports/` under that name with `if: always()`, and only the restore of the Ubuntu package
  archives (`visual` stays the one job that saves them). Each has a comment that says which part
  it runs, that it runs only in the visual scope (it names `visual-scope`, as the test of the
  comments asks) and that `report` merges the four parts.
- `report` (line 665): `needs` adds `visual-3` and `visual-4`; two download steps, "Download the
  visual part 3 reports" and "Download the visual part 4 reports", of the same shape as the part 2
  step (`if: needs.visual-<n>.outputs.artifact != ''`, `pattern` with the exact name,
  `path: out/reports/`, `merge-multiple: true`), placed after the part 2 step and before the
  integration step. Its comment says the four visual parts merge into one tree.
- `checks` (line 798): `needs` adds `visual-3` and `visual-4`; `VISUAL_RESULTS` lists
  `visual`, `visual-2`, `visual-3`, `visual-4` and `report`; the echo line reads
  `visual jobs (visual, visual-2, visual-3, visual-4, report): ...`; the accepted skip is
  `[ "$VISUAL" = "false" ] && [ "$VISUAL_RESULTS" = "skipped skipped skipped skipped skipped" ] &&
  [ "$skipped" = 5 ]`. Its comment says "exactly those five may be skipped". The job keeps its name
  and its `if: ${{ !cancelled() }}`.
- Comments that count or name the visual jobs: the `env` comment above `STUDIO_E2E_RUN_ID`
  ("visual in two parts"), the apt cache comment of `visual` ("Only the jobs visual, visual-2,
  viewer-graph and gallery install Ubuntu packages"), the comment of `visual-2` ("report merges
  the two parts"), and the comment of `checks`.
- No other job changes. The `concurrency` block of `ci-concurrency-pr` (below in the stack) is not
  touched.

### 5. Other files that name the visual jobs or their artifacts

- `scripts/select_e2e_run.py`: `STAGE_ARTIFACTS` adds `e2e-visual-3` and `e2e-visual-4` after
  `e2e-visual-2`; the module docstring says "the four parts of the visual stage". A heavy run made
  before this change has only two visual artifacts and stops qualifying for Pages (the suite runs
  instead), as the runs made before the second part did (CORE-076 S6); see question Q4.
- `.github/workflows/pages.yml` (line 131): the comment lists the four visual artifacts.
- `scripts/visual-scope-paths.txt` (line 1) and `scripts/visual-scope.sh` (line 2): the header
  comments name the four jobs and `just ci-visual 1` to `4`. The list of paths does not change.
- `docs/how-we-test.md` (rule 16): the table row of the simulated VS Code host (line 56) names
  `visual`, `visual-2`, `visual-3`, `visual-4`; line 62; the "Release and tooling tests" text
  ("their two parts", line 125); the "Simulated VS Code host" section (lines 147 to 155: four
  parts, `just ci-visual 1` runs part 1 and the page tests, `just ci-visual 2`, `3` and `4` the
  others, the four jobs); "What a count does not prove" (lines 293, 301) and the `checks` list
  (line 311). The diagram `images/how-we-test/test-levels.svg`: the label at line 78 and the
  `desc` name the four visual jobs (or "visual (four parts), viewer-graph" if the four names do
  not fit the lane width); the rendered label must not overflow its lane.
- `CONTRIBUTING.md`: lines 362 to 363 (`just ci-visual 1` to `4`, the four jobs, four parts),
  lines 392 to 395 ("`visual`, `visual-2`, `visual-3`, `visual-4` and `report` run only ...; the
  five jobs are skipped"), lines 888 to 889 (four artifacts `e2e-visual-attempt-<n>`,
  `e2e-visual-2-attempt-<n>`, `e2e-visual-3-attempt-<n>`, `e2e-visual-4-attempt-<n>`).
- `AGENTS.md` lines 96 and 100 (the jobs of `just ci-visual [PART]`, the visual jobs of a pull
  request).
- `.agents/guidelines/ci.guidelines.md`: rule 13 ("Otherwise `visual`, `visual-2` and `report` are
  skipped") and "Recovering", step 4 (the jobs that output `artifact`; "The two visual parts are
  two jobs").
- `.agents/guidelines/change-requests-lifecycle.guidelines.md` lines 28 and 128, and
  `.agents/glossary/common.md` line 95: the visual jobs.
- `.github/` holds no other mention; `src/` and the writing skill are not touched (no rendered
  syntax changes).

### 6. Tests (all read the shipped files at the head under test)

- `test/build/test_visual_parts.py`:
  - `test_the_shipped_parts_hold_every_e2e_group_exactly_once_in_group_order`: `sorted(parts) ==
    [1, 2, 3, 4]`, every part non-empty, every group of the shipped `e2eGroups.ts` in exactly one
    part; the order assertion follows the answer to Q2 (today: the concatenation of the parts is
    the group order).
  - New: `merge_parts.PARTS` equals `tuple(sorted(_shipped_parts()))`.
  - `_two_parts`, the refusal cases (lines 141 to 151) and
    `test_two_part_runs_in_one_folder_keep_each_other_s_files_and_merge` cover four parts: the
    missing-part refusals name each missing part of four, and the capture test runs `--part 1` to
    `--part 4` with the browser replaced and merges them (the alias case stays: an alias in a later
    part brings its canonical scenario from an earlier one).
  - New: `capture.py --part 5` exits 2 with a usage line.
- `test/build/test_workflows.py`:
  - `PART_1_CALLS`, `PART_2_CALLS` and new `PART_3_CALLS`, `PART_4_CALLS`; the `ci-visual`
    parametrisation runs `1`, `2`, `3`, `4` and `""` (all four parts then the merge, in that
    order); `test_ci_visual_refuses_another_part` runs `5`, `0`, `1 2`, `all` and expects
    `usage: just ci-visual [1|2|3|4]; got '<part>'`.
  - `test_the_visual_stage_runs_in_two_jobs_each_within_its_time_budget` becomes "four jobs":
    each of `visual`, `visual-2`, `visual-3`, `visual-4` has `timeout-minutes: 15`, needs only
    `visual-scope`, runs exactly `just ci-visual <n>`, and is needed by `report` and `checks`;
    every part job restores the same cache key as `visual`, only `visual` saves it, every upload has
    `if: always()`.
  - `test_a_consumed_artifact_is_announced_by_its_job`: adds `("visual-3", "e2e-visual-3", "")` and
    `("visual-4", "e2e-visual-4", "")`.
  - `test_report_merges_each_stage_from_the_attempt_that_produced_it`: the download patterns are
    `visual`, `visual-2`, `visual-3`, `visual-4`, `integration`, `acceptance`, in that order; the
    re-run case keeps attempt 1 of three parts beside attempt 2 of one; each visual step's `if` is
    false on an empty output.
  - `test_the_viewer_graph_job_...`: the loop over the visual jobs covers the four.
- `test/build/test_visual_scope.py`: `SCOPE_JOBS` and the docstring add `visual-3` and `visual-4`;
  the readers of the scope are `visual`, `visual-2`, `visual-3`, `visual-4`, `report`, `checks`;
  the `needs` of `checks` adds the two jobs; the comment test runs on the four visual jobs and
  `checks`; `_checks` builds `VISUAL_RESULTS` from five results; `OUT_OF_SCOPE` holds five skips;
  the expected echo line names the five jobs; a run where only one of the five is skipped, or
  where a sixth job is skipped, fails.
- `test/build/test_select_e2e_run.py`: `ATTEMPT_1` and the parametrised part cases add
  `e2e-visual-3` and `e2e-visual-4`; a run with only `e2e-visual` and `e2e-visual-2` does not
  qualify.
- `test/site/howWeTest.test.ts` already fails when a CI job of `ci.yml` is not named on the page:
  it must pass with the two new jobs named.
- Every new or changed test keeps its `@tests_req SwRS-MDOKFSTUDIO-CORE-076#S<n>` marker
  (S12 for the parts and the scope, S3 for the artifact names, S6 for the Pages selection).

### 7. Requirements (`SwRS-MDOKFSTUDIO-CORE-076`, stays `proposed`)

Per requirements.guidelines.md and project.guidelines.md ("During a change"):

- S12: the row "the visual stage of a CI run" says four jobs, `visual` (part 1, with the page tests
  that need Chromium), `visual-2`, `visual-3`, `visual-4` (`just ci-visual 2` to `4`), side by
  side, each uploading its own artifact; "`just ci-visual` without a part": all four parts one
  after the other, then the merge; "both part manifests" (three rows) becomes "every part
  manifest"; "Re-run failed jobs on one part": the other three keep their outputs; the scope rows
  (204, 206, 208) name the five jobs; the `checks` row: `visual`, `visual-2`, `visual-3`,
  `visual-4` and `report` all `skipped`, and "a sixth skipped job" fails.
- S2 (lines 87 to 89), S3 (line 95), S4 (line 105), S6 (lines 133 and 134: a run without a live
  artifact of one of the four parts, including a run made before this change, does not qualify)
  and the verification notes name the four visual jobs and artifacts.
- `just requirements-update`, then `just requirements-lint`; a dated entry in
  `requirements/tiers/log.md`, "The CI visual stage in four parts", next to the CR-515 entry it
  extends.

## Out of scope

- The duration of `report` (49 to 73 s), of `viewer-graph`, of the static jobs and of the setup
  steps (`just dev-ci visual`, render): a later CR of the CI plan.
- The split of the integration job (CR `integration-three-parts`, inbox), the concurrency block
  (`ci-concurrency-pr`), the stress job.
- Moving `test:breakout` out of part 1, or splitting a group across two parts: a group stays whole
  in one part.
- A matrix job for the visual stage, unless Q1 says otherwise.
- Any change to `scripts/visual-scope-paths.txt`'s entries or to the scope rule.
- Branch protection: it reads `checks` only and does not change.

## Evidence

Local, before the push (Windows; `just preflight` there runs the static and security stages only):

1. `just check` green: the updated tests of `test_visual_parts.py`, `test_workflows.py`,
   `test_visual_scope.py` and `test_select_e2e_run.py` (run by `just release-tests`), and
   `howWeTest.test.ts`, against the shipped `ci.yml`, `justfile`, `capture.py`, `merge_parts.py`,
   `select_e2e_run.py` and `docs/how-we-test.md` at the head under test.
2. `just requirements-lint` and `just requirements-update` green, with no unexplained coverage
   change.
3. `just preflight` green (constitution, section 4).

In CI, which only the job's first runs can prove (ubuntu-latest runners, the apt archive cache
restored from `visual`'s key, four runners started at once, Chromium and the pinned fonts present
only there):

4. The pull request's run (it changes `test/visual/` and the `justfile`, so `visual-scope` says
   `true`): `visual`, `visual-2`, `visual-3`, `visual-4`, `report` and `checks` green; `report`'s
   log prints four lines `visual part N: passed, <n> scenarios, <s> s`; the merged
   `run-manifest.json` has the same `scenarioCount` as the newest green run of `main` before the
   change; `visual-3` and `visual-4` restore the apt archives (no live mirror download).
5. A dispatch `gh workflow run ci.yml --ref <branch>` (the non-pull-request path: the four jobs run
   with no scope diff) green, and the second visual run gives the per-part durations again.
6. The measured figures, written in the pull request body: per part job, the duration of
   `just ci-visual <n>` and of the whole job, for both runs; the critical path from the start of
   `visual-scope` to the end of `checks`, against the 476 to 691 s baseline of the last 30 pull
   requests and the 6-minute target (question Q3). If the slowest part is more than about 30 s
   above the others in both runs, the split is redone from those two runs before the pull request
   is marked ready.
7. A pull request out of the visual scope is not proved by a run of this branch (it changes the
   visual stage); the out-of-scope path of `checks` is proved by `test_visual_scope.py`, which runs
   the shipped step with five skipped results.

No host or default matrix: nothing here depends on the host or on a configured value.

## Questions for the Chief of Staff

1. Q1, the shape of the jobs. This specification adds two named jobs, `visual-3` and `visual-4`,
   beside `visual` and `visual-2`. The alternative, a matrix `visual (1)` to `visual (4)`, reads
   better in the checks list but changes the check names of the existing jobs and does not fit the
   merge as it is: the parts write into one `out/reports/` tree downloaded with `merge-multiple`,
   a matrix announces one pattern, and after "Re-run failed jobs" that pattern would download two
   attempts of one part into the same tree (`test_workflows.py` forbids `merge-multiple` on a
   matrix download for that reason). Confirm the named jobs, or ask for the matrix (then `report`
   downloads one folder per part and `merge_parts.py` keeps the newest attempt of each, as
   `scripts/merge-integration-parts.mjs` does).
2. Q2, the order constraint of the split. Today a test asserts that the parts, read in order, are
   the groups of `e2eGroups.ts` in order (each part a contiguous run of groups). Keeping it, the
   best split of the measured run has a slowest part of about 241 s; a free assignment (each part
   still listing its groups in group order) reaches about 215 s, about 26 s off the critical path,
   on figures from one run. Keep the contiguous order, or allow a free assignment?
3. Q3, the 6-minute figure. Is it a pass criterion (the pull request is not ready until the
   measured critical path is at or under a stated limit, which limit?), or a figure to measure and
   report, as this specification has it?
4. Q4, Pages and the runs made before the change. After the merge, a heavy run made before it holds
   two visual artifacts and no longer qualifies as the source of the Pages reports (the suite runs
   instead), as CR-515 did for the runs before the second part. Accept, or keep the older runs
   eligible (a fallback in `select_e2e_run.py` for a run with exactly two visual parts)?
5. Q5, the stack order with `integration-three-parts`. Both CRs edit `ci.yml`, CORE-076 S12,
   `docs/how-we-test.md`, `CONTRIBUTING.md` and `ci.guidelines.md`. The request places this one
   after `ci-concurrency-pr`; which of the two goes first, so that the second rebases on the first?
