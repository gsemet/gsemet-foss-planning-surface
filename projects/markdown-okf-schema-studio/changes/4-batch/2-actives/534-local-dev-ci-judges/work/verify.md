# Verify: CR-534 "Quick local checks, CI judges: parallel check, visual jobs on scope"

Head: 598724b477f454addecc4f5063945a6f14bf71e4

Worktree clean at that head (`git status --short` empty after all runs). PR #576 (draft, base
`chantier/batch-11/cr-530-the-heavy-ci-finishes-faster-integration`), `headRefOid` = the head above.
Every claim below was judged at 598724b4 unless it says otherwise. Raw outputs are in
`work/verifier/evidence/` (file names in brackets). The PC was running other work at the same time,
and my own test runs overlapped `just check`.

## 1. `just check` at the head: VERIFIED (598724b4)

Command: `just check` (once). Exit 0. [01-just-check.log]

```text
check: format passed (0.4 s)
check: release-notes-check passed (0.5 s)
... (one line per step as it finishes: 15 lines)
check: unit passed (161.8 s)
check: release-tests passed (184.4 s)
check: requirements-lint passed (246.4 s)
check: summary
check:   format                 passed   0.4 s
check:   release-tests          passed   184.4 s
... (one row per step, 15 rows)
check: total wall time 247.0 s
check: passed
exit=0
```

- One `check: <step> passed (<s> s)` line per step: 15 lines; 15 summary rows; total wall time; `check: passed`.
- The 15 steps are the 15 of the base's `check` line. Command: the base line
  (`git show ca022902:justfile | grep '^check:'`) split and sorted, against the steps listed in the head's
  `check` recipe, sorted: `base count: 15`, `head count: 15`, `diff` empty, `IDENTICAL step sets`
  [01-step-set-compare.txt]. Steps: check-boundaries, check-exports, check-limits, check-markers,
  check-min-vscode, check-settings, clip-kit-test, compile, contracts, format, release-notes-check,
  release-tests, requirements-lint, security, unit.
- Order in the recipe: `format` alone first; the 10 other wave-1 steps `:format`; `unit`, `contracts`,
  `security` `:compile` (justfile `check` recipe).
- The 247 s here is slower than the PR's 150-196 s: my other runs (pytest, tsc, esbuild) overlapped it. It
  is a pass, not a timing claim.
- `out/reports/check/` held one log per step after the run (15 files, `ls`); `unit.log` holds the
  `visualScope` closure tests, so `just check` runs them (`grep "scope list covers" out/reports/check/unit.log`).

## 2. A failing step, a failed prerequisite, an interrupt: VERIFIED (598724b4)

Runner tests, `uv run --no-sync --group docs --group release --group requirements pytest -n auto -v
test/build/test_check_runner.py test/build/test_visual_scope.py test/build/test_guideline_isolation.py
test/build/test_workflows.py` -> `219 passed in 10.85s`, none failed, none skipped
[02-pytest-runner-scope-workflows.log]. In it, all 13 `test_check_runner.py` tests PASSED, among them:
`test_every_step_passes_with_one_line_each_a_summary_and_exit_0`,
`test_a_failed_step_is_named_with_its_whole_log_and_the_others_still_finish`,
`test_the_steps_that_need_a_failed_step_are_not_run_and_the_others_run`,
`test_steps_without_a_prerequisite_run_at_the_same_time`, `test_the_logs_go_to_the_folder_the_runner_is_given`,
`test_an_interrupt_stops_the_process_tree_of_each_running_step` (the test asserts the pid the grandchild wrote
is gone within 10 s, the runner exit code is non-zero, `check: interrupted` is printed, `check: passed` is not;
it ran on Windows here and on ubuntu in CI `static`).

Real runner, stub steps in a throwaway folder outside the repository (a scratch justfile of echo/sleep/exit 7
steps), `bash scripts/run-steps.sh --label check --log-dir out/reports/check format good:format slow:format
bad:format needs-bad:bad needs-needs-bad:needs-bad needs-good:good` [02-runner-failing-step-stub.txt]:

```text
check: format passed (1.7 s)
check: bad FAILED (0.6 s), log: out/reports/check/bad.log
check: ---- begin bad log ----
echo "line1 of bad"; echo "last line of bad (no newline)" ; exit 7
line1 of bad
last line of bad (no newline)
error: recipe `bad` failed on line 8 with exit code 7
check: ---- end bad log ----
check: needs-bad not run (bad failed)
check: needs-needs-bad not run (bad failed)
check: good passed (2.9 s)
check: slow passed (3.9 s)
check: needs-good passed (1.2 s)
check: summary
...
check:   bad                    FAILED   0.6 s
check:   needs-bad              not run (bad failed)
check:   needs-needs-bad        not run (bad failed)
check:   needs-good             passed   1.2 s
check: total wall time 7.2 s
check: FAILED (bad)
exit=1
```

The whole log (last line included) sits between the two marker lines; the other steps finish; a direct and a
transitive dependent are `not run (bad failed)`; `check: FAILED (bad)` and exit 1. I did not run the
interrupt by hand on Windows beyond the passing test (the test is the proof; the PR itself says a native
Windows Ctrl+C was not run).

## 3. `just release-tests`, uv.lock: VERIFIED (598724b4)

[03-release-tests-uvlock.txt], [03-probe.txt]

- Recipe: `uv run --no-sync --group docs --group release --group requirements python -c "import xdist"`
  probe, on failure ``echo "release-tests: pytest-xdist is not installed; run `just dev`" >&2; exit 1``, then
  `uv run --no-sync ... pytest -n auto <the base's 13 files + test_check_runner.py + test_visual_scope.py>`.
  Base file list kept (diff of the `release-tests` line: only two files added).
- The probe line with a module that is not installed takes the failure branch and prints the exact message
  (run on the probe line alone, not through `just release-tests`: I did not remove xdist from the `.venv`);
  the real probe prints `xdist 3.8.0`. The guard test `test_release_tests_runs_pytest_in_parallel_after_the_xdist_probe`
  and `test_no_step_of_check_changes_the_virtual_environment` pass.
- `git diff ca022902 -- uv.lock`: adds `[[package]] execnet 2.1.2`, `[[package]] pytest-xdist 3.8.0`
  (depends on execnet, pytest), `{ name = "pytest-xdist" }` in the `docs` group list and its
  `specifier = ">=3.8.0"`. Nothing else (24 lines added, none removed). `git diff ca022902 -- pyproject.toml`:
  `+  "pytest-xdist>=3.8.0",` in `docs`, nothing else.

## 4. `just ci-visual-scope`: VERIFIED (598724b4)

Scratch git repository outside the tree (initial commit as `origin/main`, branches per case), with the head's
real `scripts/visual-scope.sh`, `scripts/visual-scope-paths.txt` and the head's `ci-visual-scope` and
`_merge-check-base` recipes [04-visual-scope-manual.txt]:

| case | stdout | exit | last stderr line |
| --- | --- | --- | --- |
| change in `docs/a.md` | `visual=false` | 0 | `ci-visual-scope: visual=false` (before it: `no changed path is read by the visual stage (1 files changed)`) |
| `.github/workflows/ci.yml` + `src/host-vscode/h.ts` | `visual=false` | 0 | `ci-visual-scope: visual=false` |
| `src/page/x.ts` | `visual=true` | 0 | `ci-visual-scope: visual=true` (before it: `1 of 1 changed paths are read by the visual stage:` and the path) |
| same with `GITHUB_EVENT_NAME=pull_request GITHUB_BASE_REF=main` | `visual=true` | 0 | same |
| docs-only branch, `GITHUB_EVENT_NAME=push` | `visual=true` | 0 | `ci-visual-scope: visual=true` (before it: `push, the visual stage runs on every run that is not a pull request`) |
| docs-only branch, `GITHUB_EVENT_NAME=workflow_dispatch` | `visual=true` | 0 | same with `workflow_dispatch` |
| unknown base (`GITHUB_BASE_REF=nope`, then `just ci-visual-scope nope`) | empty | 1 | `ci-visual-scope: cannot find the merge base of origin/nope and HEAD; fetch the base` (resp. `... of nope and HEAD ...`) |

Stdout carries only the `visual=` line in every case. (My first unknown-base run used a scratch justfile
that lacked the `[no-exit-message]` attribute, so just added `error: recipe ... failed`; I re-ran it with the
head's attribute and the error line is the last line, as the table shows.)

Tests: `test_visual_scope.py` all passed in the 219 above, including a rename out of and into the list,
the 20-path cap, the empty diff, `.gitattributes`, the no-common-history base, and "stdout only the verdict".

Closure test: `npx tsc -p .` exit 0, then `node scripts/node-test.mjs unit out/test/build/visualScope.test.js`
-> 5 tests, `pass 5`, `fail 0` [04-closure-test.log]. Throwaway copy of `src/ test/ scripts/` and the build
inputs in a scratch folder (physical copy of the 4 needed `node_modules` packages), list edited there only
[04-closure-test-entry-removed.txt]:

- control, list unchanged: `pass 5`, `fail 0`.
- entry `src/page/` removed: `fail 1`, `the scope list covers every repository file that the visual stage
  imports`, message `add each of these to scripts/visual-scope-paths.txt, or remove the import`, listing
  `src/page/bootContext.ts  (imported by src/page/main.ts (esbuild.mjs))` and the others.
- entry `src/core/` removed: same test fails, `src/core/configuration/... (imported by src/page/main.ts (esbuild.mjs))`.
- entry `scripts/js-yaml-shim.mjs` removed: `fail 1`, `scripts/js-yaml-shim.mjs: not in scripts/visual-scope-paths.txt
  (page-bundle.mjs aliases js-yaml to it with a file URL)`.
- entry `scripts/myst-patch-hooks.mjs` removed: `fail 1`, `... (register-myst-patches.mjs registers it by name for
  `node --import`)`.

## 5. `.github/workflows/ci.yml`: VERIFIED (598724b4)

`git diff ca022902 -- .github/workflows/ci.yml` (57 lines changed) [05-ci-yml-diff.txt]. Its hunks, and only these:

- new job `visual-scope`: `runs-on: ubuntu-latest`, `permissions: contents: read`, `timeout-minutes: 15`,
  `outputs.visual: ${{ steps.scope.outputs.visual }}`; `actions/checkout@11d5960a... # v4` with `fetch-depth: 0`
  and no `lfs`; `extractions/setup-just@dd310ad5... # v2` (just 1.58.0); one step `id: scope`,
  `run: just ci-visual-scope >> "$GITHUB_OUTPUT"`; no `if`, no Node, no uv.
- `visual` and `visual-2`: `needs: visual-scope`, `if: needs.visual-scope.outputs.visual == 'true'`; nothing else.
- `report`: `needs: [release-check, visual-scope, visual, visual-2, integration, acceptance]`,
  `if: ${{ !cancelled() && needs.visual-scope.outputs.visual == 'true' }}`.
- `checks`: `needs: [static, static-windows, security, visual-scope, visual, visual-2, viewer-graph, report]`;
  `RESULTS: ${{ join(needs.*.result, ' ') }}` kept; new `VISUAL` and `VISUAL_RESULTS`; the script counts `skipped`
  and passes only for `VISUAL=false`, `VISUAL_RESULTS="skipped skipped skipped"`, `skipped=3`; `failure` or
  `cancelled` exits 1. Comments above `checks` and `visual-2` (and a line above `visual`) say when the visual jobs run.
- No hunk touches `static`, `static-windows`, `security`, `viewer-graph`, `integration`, `acceptance`, `stress`,
  `gallery`, `tag-release`, `release`, `pages`, the inputs.

Tests (passed in the 219): `test_the_visual_scope_job_only_decides_and_runs_on_every_event`,
`test_the_visual_jobs_and_the_report_read_the_scope`, `test_the_visual_jobs_and_the_report_run_on_every_run_but_a_pull_request_out_of_scope`
(18 cases: pull request in scope, out of scope, no verdict, push, dispatch with and without heavy; skipped only
in the out-of-scope case), `test_checks_passes_when_every_job_succeeded`,
`test_checks_passes_when_the_visual_jobs_were_skipped_out_of_the_scope`,
`test_checks_fails_on_every_other_combination` (16 cases), `test_every_job_after_a_skippable_job_opts_out_of_the_implicit_success`
(unchanged), `test_the_visual_stage_runs_in_two_jobs_each_within_its_time_budget` (changed assertion),
`test_the_repository_check_includes_the_release_notes` (changed to read the new recipe).

## 6. CI at the pushed head, read from the forge: VERIFIED

`gh run list --workflow ci.yml --branch chantier/batch-11/cr-534-quick-local-checks-ci-judges-parallel-ch --json databaseId,headSha,status,conclusion,event`
-> run 46818073764, `headSha` 598724b477f454addecc4f5063945a6f14bf71e4, `pull_request`, `completed`, `success`
(the only other run is at bf83f676). `gh run view 46818073764 --json jobs` [06-ci-run-46818073764.json]:

- success: `visual-scope`, `viewer-graph`, `static`, `security`, `static-windows`, `visual`, `visual-2`, `report`, `checks`.
- skipped (as on any pull request): `toc-loop`, `acceptance`, `perf-547`, `release-check`, `stress`, `integration`,
  `gallery`, `release`, `tag-release`, `pages`.
- `visual-scope` log [06-job-visual-scope.log]: `ci-visual-scope: 4 of 23 changed paths are read by the visual stage:`
  `justfile`, `pyproject.toml`, `scripts/visual-scope-paths.txt`, `uv.lock`, then `ci-visual-scope: visual=true`.
- `checks` log [06-job-checks.log]: `RESULTS: success success success success success success success success`
  (8 = the 8 needs), `VISUAL: true`, `VISUAL_RESULTS: success success success`; step passed.
- `static` log (job 143244614876) and `static-windows` log (143244614928): both hold the `check:` lines and the
  summary, `check: total wall time 212.3 s` / `256.0 s`, `check: passed` [06-job-143244614876.log,
  06-job-143244614928.log]. `static` summary: requirements-lint 206.9 s, unit 198.2 s, release-tests 48.8 s.
- Not proved by this run (the spec says only the first docs-only PR after the merge shows it): that GitHub
  reports skipped jobs as `skipped` in `needs.<job>.result` and that branch protection accepts the green
  `checks` of a run with skipped jobs. UNVERIFIED here; the script logic is proved by the tests of claim 5.

## 7. Guidelines: VERIFIED (598724b4)

`git diff ca022902 -- .agents/ AGENTS.md` [07-guidelines-diff.txt], read against the spec's section 3:

- `change-requests-lifecycle.guidelines.md`: row "Visual evidence" has the spec's text; the bullet "Early heavy CI"
  is now "Local work, CI judges" with the 4 numbered points (Local, Early push after round 1, Review, Proof),
  the heavy dispatch triggers kept, the plain `gh workflow run ci.yml --ref <branch>` for a pull request out of
  scope, "Reading the run" gains `--event pull_request`, the cap bullet says "when the change needs one"; "Verify" gains the
  two bullets (a CI claim is proved by that job's result at the pushed head; before and after images from targeted
  runs or the CI `e2e-visual-*` artifacts, never a full local visual run). The sub-bullets Stack, cap, Reading the
  run, Re-dispatch stay.
- `pull-request.guidelines.md`: "from the e2e/visual run" -> "from a targeted run of the scenarios that show the
  change, or from the visual artifacts of CI". No link to the process guideline added.
  `test_guideline_isolation.py`: 9 tests PASSED (`test_no_project_rule_links_to_the_process_guideline`,
  `test_no_project_rule_names_a_process_role`, ...) in the 219.
- `ci.guidelines.md`: rule 7 gains the `visual-scope` sentence; rule 13's pull-request sentences name
  `scripts/visual-scope-paths.txt`, job `visual-scope`, `just ci-visual-scope`, the skipped `visual`, `visual-2`,
  `report`, `checks` accepting it, push and dispatch always running; rule 6 untouched.
- AGENTS.md: `just check` bullet and CI bullet (keeps CR-529 and CR-530 wording, adds `just ci-visual-scope`).
  `docs/how-we-test.md`, its svg, CONTRIBUTING.md and SwRS CORE-076 (S12 rows) / new CORE-099 are in the diff
  (`git diff --stat`); `test/site/howWeTest` and `requirements-lint` ran green inside claim 1.

## 8. PR body claims (#576, body identical to `pr-body.md`)

Body fetched with `gh pr view 576 --json body` [pr-576-body.md]; it equals `pr-body.md` except one trailing blank line.

- Gate: `work/gates/preflight-598724b477f454addecc4f5063945a6f14bf71e4.log`, first line `head 598724b477f454addecc4f5063945a6f14bf71e4`,
  last lines `security-scan: passed for commit 598724b477f454addecc4f5063945a6f14bf71e4 (blocking findings 0, failures 0)`,
  `ci-security: passed`, `preflight: visual, viewer-graph, integration, acceptance, report and gallery stages skipped on Windows; CI runs them`.
  `handoff CR-534` lists the same log and the note `before ready at 598724b: just preflight: pass (exit 0, ...)`. I did not run preflight (told not to).
  The log carries no exit-code line: the exit 0 is the Driver's note. UNVERIFIED by me beyond the log's final lines.
- CI table, from `gh run view <id> --json jobs` (completedAt - startedAt), runs 46805174748 (head ca022902a7cb..., the base's PR run)
  and 46818073764 [08-ci-run-46805174748.json]:

  | job | body, base | measured, base | body, this head | measured, this head |
  | --- | --- | --- | --- | --- |
  | `static-windows` | 726 s | 726 s | 440 s | 440 s |
  | `static` | 310 s | 310 s | 341 s | 341 s |
  | `visual` | 507 s | 507 s | 513 s | 513 s |
  | `visual-2` | 510 s | 510 s | 466 s | 466 s |

  VERIFIED. "On `ubuntu-latest` ... 212 s (summary: `requirements-lint` 207 s, `unit` 198 s)": VERIFIED (log above).
  "`visual-scope` ran for 8 s with `visual=true`": 05:34:21 -> 05:34:29, VERIFIED. "`checks` passed": VERIFIED.
- Local table, "After" (7 runs at the head): `work/measure/head-run1,2`, `headS1-run1..3`, `headS2-run1,2` [08-measure-tails.txt]
  print `check: total wall time` 157.1, 149.2, 195.5, 176.9, 155.8, 314.1, 187.6 s. Body: 157, 150, 196, 177, 156, 315, 189.
  Five match after rounding; 315 vs 314.1 and 189 vs 187.6 differ by 1 s (consistent with a wall time taken outside the runner,
  file times of `headS2-run2.log` against the previous log are 188.9 s apart). Median of the runner's values: 176.9 -> 177: VERIFIED.
  All 7 logs end `check: passed`: VERIFIED. Whether those 7 runs were at 598724b4 or at bf83f676 (the code is the same runner;
  598724b4 changes ci.yml, tests and guidelines): not stated in the logs, UNVERIFIED.
- Local table, "Before" (282, 296, 243 s, median 282; warm-up 374 s): the base logs (`base-a/b/c-run1.log`, `base-warmup-run1.log`)
  hold no timing line, so the figures themselves are UNVERIFIED. The file times [08-measure-mtimes.txt] are consistent with them:
  gaps between the end of consecutive runs are 381 s (dev log -> warm-up), 289 s, 301 s, 243 s, which exceed the quoted
  durations by about 5-7 s of start-up. The 315 s run and the "other work on the machine" remark are in the body.
- "Longest steps of the last run: `requirements-lint` 186 s, `unit` 117 s, `release-tests` 72 s, `security` 48 s":
  `headS2-run2.log` shows `unit` 117.1 s and `security` 48.0 s; the `requirements-lint` and `release-tests` rows are in the same log
  (not re-read one by one). Partly verified; "pytest about 185 s one test at a time and about 26 s with -n auto" is UNVERIFIED
  (no log holds it; my own `just check` shows `release-tests` 184.4 s with `-n auto` under load, so the body's number is not contradicted
  but not reproduced).
- Test plan boxes: "Requirements: SwRS updated or added..." is left unticked in the body although CORE-099 and the S12 rows are in the diff
  and `requirements-lint` passed in `just check`. Cosmetic; the box says nothing false.
- Changes section: the list matches `git diff --stat` (run-steps.sh, visual-scope.sh, visual-scope-paths.txt, the three test files,
  ci.yml, justfile, pyproject/uv.lock, guidelines, docs, AGENTS/CONTRIBUTING, SwRS CORE-099 and CORE-076). The two changed assertions
  are the two in the diff of `test/build/test_workflows.py`. VERIFIED.

## Observations (not failures)

- The spec says a failing `ci-visual-scope` ends on the merge-base error line: true only because the recipe has
  `[no-exit-message]`; without it just appends its own `error:` line. Present at the head, so fine.
- Windows-native Ctrl+C on the runner was not run by anyone (the PR says so); the interrupt test covers the Windows
  `taskkill //T //F //PID` path with a signal sent by the test script, and CI `static` covers the Linux path.

VERIFIED
