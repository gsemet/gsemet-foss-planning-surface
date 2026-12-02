## Summary

The owner's goal: develop quickly on a local machine and let CI judge. Two things stood in the way:
`just check` ran its fifteen steps one after another and stopped at the first failure, and the
visual jobs (about 8 minutes each) ran on every pull request, including one that only edits docs
or the workflows.

- `just check` now runs its independent steps at the same time. Each step prints one line with its
  result and time as it finishes, a failing step's log is printed whole, a summary and the total
  time end the run, and one run lists every failure. The Python release tests run with pytest-xdist.
- On a pull request, the `visual` and `visual-2` jobs run only when the pull request changes a path
  the visual stage reads (a new list, `scripts/visual-scope-paths.txt`, decided by a new job
  `visual-scope`). A push to `main` and a manual dispatch always run them. `checks`, the only
  required check, stays green when they are skipped on purpose.
- The process guideline and the project guidelines now say: run the tests of what you touched, then
  `just check` once, push after round 1, and let the reviewer read the CI result instead of running
  the suites again. The local run of the whole visual stage is no longer a gate.

## Deliverables

What `just check` prints now:

```text
check: format passed (0.3 s)
check: release-notes-check passed (0.7 s)
check: check-settings passed (1.6 s)
...
check: unit passed (80.5 s)
check: requirements-lint passed (150.3 s)
check: summary
check:   format                 passed   0.3 s
...
check: total wall time 150.9 s
check: passed
```

The order of the steps (a step never starts before a step it reads from, and two steps running
together never write the same file):

```mermaid
flowchart LR
  format --> compile
  format --> others["release-tests, requirements-lint, check-min-vscode,<br/>check-boundaries, check-limits, check-exports,<br/>check-markers, check-settings, clip-kit-test,<br/>release-notes-check"]
  compile --> unit
  compile --> contracts
  compile --> security
```

The jobs of a pull request:

```mermaid
flowchart LR
  scope["visual-scope<br/>just ci-visual-scope"] -->|visual=true| visual
  scope -->|visual=true| visual2["visual-2"]
  scope -->|visual=true| report
  scope --> checks
  visual --> checks
  visual2 --> checks
  report --> checks
  static --> checks
  windows["static-windows"] --> checks
  security --> checks
  viewer["viewer-graph"] --> checks
```

`checks` passes when every job succeeded, or when `visual-scope` said `visual=false` and exactly
`visual`, `visual-2` and `report` were skipped while every other job succeeded. A skip while the
scope is `true`, any other skipped job, a failure or a cancellation fails it.

## Changes

- `scripts/run-steps.sh`: the runner of `just check`. Each step runs as `just <step>` with its output
  in `out/reports/check/<step>.log`; no step stops the others; a step whose prerequisite failed is
  reported `not run`; an interrupt stops the process tree of every step the runner started, by the
  process ids it recorded (never by name).
- `justfile`: `check` calls the runner; `release-tests` runs `uv run --no-sync ... pytest -n auto`
  after a probe that tells you to run `just dev` when pytest-xdist is missing; new target
  `ci-visual-scope` (`scripts/visual-scope.sh`).
- `pyproject.toml`, `uv.lock`: `pytest-xdist` and its dependency `execnet` in the `docs` group.
- `.github/workflows/ci.yml`: job `visual-scope`; `needs` and `if` of `visual`, `visual-2` and
  `report`; `checks` needs `visual-scope` and applies the rule above. No other job changes.
- `scripts/visual-scope-paths.txt`: the paths the visual stage reads. A test computes the import
  closure of every build of `esbuild.mjs`, of the visual and breakout tests and of the build tools,
  and fails on a path the list does not cover.
- Tests: `test/build/test_check_runner.py` (runner with stub steps, interrupt, guards of the recipe),
  `test/build/test_visual_scope.py` (the target on a scratch git repository, the new jobs, the
  `checks` script run with stubbed results), `test/build/visualScope.test.ts` (the closure).
- Two assertions changed: `test_the_repository_check_includes_the_release_notes` read the old
  dependency line of `check` and now reads the steps of the new recipe (same intent: `check` runs
  `release-notes-check`); `test_the_visual_stage_runs_in_two_jobs_each_within_its_time_budget`
  asserted that the visual jobs had no `needs` and no `if` ("on every run"), and now asserts that
  each has exactly `needs: visual-scope` and the scope `if` ("on every run in scope").
- Requirements: `SwRS-MDOKFSTUDIO-CORE-099` (new, proposed: the parallel `check`) and rows added to
  scenario S12 of `SwRS-MDOKFSTUDIO-CORE-076` (the visual scope).
- Guidelines and docs: the process and project guidelines (`change-requests-lifecycle`,
  `pull-request`, `ci` rules 7 and 13), `docs/how-we-test.md` and its diagram, AGENTS.md,
  CONTRIBUTING.md.

## Impacts

Developers get one `just check` run that reports every failing step, and pull requests that touch
only docs, requirements, skills, workflows or the real-window tests no longer wait for the visual
jobs. No visual change in the product.

## Blast radius

Grade: **3**. It changes the CI gate: a wrong scope list would let a pull request skip visual tests
it should run, and a wrong `checks` rule would block or wrongly allow a merge. Mitigations: the
visual stage always runs on a push to `main` and on a dispatch; the closure test fails when the list
misses an imported file; the `checks` script is tested on every combination of results. Roll back
with a `git revert` of this pull request.

## Measurement

`just check` on one Windows PC (16 logical cores, Git for Windows `bash`), same conditions, other
work on the machine not stopped (the 315 s run shows it). Before: a detached worktree of the base
(`just dev`, one warm-up run of 374 s, then 3 timed runs). After: this head.

| | Runs (wall time, s) | Median |
| --- | --- | --- |
| Before (one step after another) | 282, 296, 243 | 282 s |
| After (independent steps together) | 157, 150, 196, 177, 156, 315, 189 | 177 s |

All 7 runs at the head are green, which also shows that the parallel steps do not collide on
Windows. Longest steps of the last run: `requirements-lint` 186 s, `unit` 117 s, `release-tests`
72 s (pytest took about 185 s one test at a time and takes about 26 s with `-n auto`),
`security` 48 s. The wall time is now bounded by `requirements-lint`.

CI, `pull_request` run at the base head (726 s and 310 s) against this head's run:

| Job | Base head | This head |
| --- | --- | --- |
| `static-windows` | 726 s | 440 s |
| `static` (ubuntu) | 310 s | 341 s |
| `visual` / `visual-2` | 507 / 510 s | 513 / 466 s |

On `ubuntu-latest` the parallel `check` took 212 s (summary: `requirements-lint` 207 s, `unit` 198 s)
and the job is not faster: the runner has few cores and the long steps compete for them. The gain
is on Windows and on the owner's PC. `visual-scope` ran for 8 s with `visual=true` (this pull
request changes `justfile`), and `checks` passed.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS-MDOKFSTUDIO-CORE-099 added, scenario S12 of CORE-076 extended, markers in code and tests, `just requirements-update` (`requirements-lint` passes inside `just check`)
- [x] Changelog: No user-facing change
- [x] Local gates: `just check` (7 green runs at the head), `just preflight` (static stage on Windows) at 221a077, exit 0
- [x] Review: inspector approved the rounds before the branch was moved onto its new base; the move itself was inspected at 3a394b6 (one product edit: `scripts/visual-scope-paths.txt` gained the draw.io bundle paths) and the next move, onto the pull request below it, changed no patch
- [x] CI green: pull request checks pass at 221a077 (an earlier green run, 46818073764, was at 598724b)

## Known gaps

- Only a real pull request run shows that GitHub reports the skipped jobs as `skipped` in
  `needs.<job>.result` and that branch protection accepts the green `checks`. This pull request
  changes `justfile` (in scope), so its own run has `visual=true`; the first docs-only pull request
  after the merge shows the skip.
- The Linux branch of the runner's interrupt (`setsid`, `kill -- -<pid>`) is run by `static` on
  `ubuntu-latest` only; a native Windows Ctrl+C was not run.
- The `static` job on `ubuntu-latest` was not faster in the one run measured (341 s against 310 s at
  the base head), because the runner has few cores and `requirements-lint` and `unit` take most of
  the wall time.

## Internal references

Specification: `03-change-spec.md` of the change request.
