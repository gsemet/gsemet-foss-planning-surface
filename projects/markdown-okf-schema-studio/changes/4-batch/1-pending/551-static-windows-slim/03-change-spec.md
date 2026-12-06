# Slim the Windows static job to the steps that depend on the OS

Budget: 2 rounds. Order: on top of the other `ci.yml` CRs of the stack (`ci-concurrency-pr`,
`visual-four-parts`, `integration-three-parts`), rebased on them, since all of them edit
`.github/workflows/ci.yml`.

## Goal

The `static-windows` job of a pull request takes much longer than the Linux `static` job because it
runs the whole `just ci-static` a second time on Windows. Only the steps whose result can differ on
Windows should run there; the steps that give the same verdict on every OS run once, in the Linux
`static` job, which keeps running everything. A step stays on Windows when it is not proven
OS-independent from the code.

Source: the owner-approved plan of 2026-12-06 (wave 2, CI speed), `intake/request.md`. No
`01-intent.md` or `02-answers.md` exists for this CR: the decisions below are the ones of the request,
applied with the proof the request asks for; what the request leaves open is in "Questions".

## Baseline (run 47632307349, commit 8d44f0bf, `main`)

| | `static` (Linux) | `static-windows` |
|---|---|---|
| job | 280 s | 487 s |
| `just ci-static` step | 233 s | 410 s |
| `just check` wall time | 167.6 s | 306.6 s |
| `requirements-lint` (inside `check`, in parallel) | 137.7 s | 257.4 s |
| `unit` (inside `check`, the longest step) | 159.0 s | 279.4 s |
| `audit` | under 1 s | 1 s |
| `sphinx-check` | 3 s | 5 s |
| `requirements-report` | 62 s | 96 s |

The request quotes the Linux figure of `requirements-lint` (137.7 s); on Windows it is 257.4 s. It
is not the critical path of `check` on Windows (`unit` is), so its removal shortens `check` only by
the CPU it frees on the runner; that gain is measured by the first CI run, not promised here. The sure
gain is `requirements-report` (about 96 s) and `audit` (about 1 s).

## Proof, step by step

What `ci-static` runs today (`justfile`, recipe `ci-static`): `check-no-merge-commits`,
`just --unstable --fmt --check`, `check` (15 parallel steps through `scripts/run-steps.sh`), `audit`,
`sphinx-check`, `requirements-report`.

Leave Windows (OS-independent, proven from the code):

- `requirements-lint` (a step of `check`): okfreq (`okf-schema` package) reads every file with an
  explicit `encoding="utf-8"`, and writes every path of its reports and generated coverage fields as
  a project-relative POSIX string (`relative_to(...).as_posix()` in `okf_schema/okfreq/core.py`, marker
  scan and report; the same in `okf_schema/api.py` and `_internal/utils.py`), sorted as strings.
  `scripts/check_main_paths.py` reads UTF-8 and folds `\r\n` and `\r` to `\n` (`read_text`).
  `scripts/check-use-case-diagrams.mjs` reads UTF-8, folds `\r\n?` to `\n`, sorts `readdirSync`, and
  prints paths with `/` (`split(path.sep).join("/")`). `.gitattributes` checks every text file out
  with LF (`* text=auto eol=lf`) on both runners. The verdict is therefore the same on both OSes;
  only the order of iteration over `Path` objects may differ, which changes no result.
- `audit` (`npm audit --omit=dev --audit-level=high`): npm (11.x, bundled with the Node.js 24 of
  `.nvmrc` on both runners) audits the tree it loads from `package-lock.json`
  (`@npmcli/arborist`, `Arborist.audit()` calls `loadVirtual()` when a lock file exists), not the
  installed `node_modules`. The lock file lists every platform's optional packages, so the request
  sent to the registry, and the verdict, are the same on both OSes.
- `requirements-report` (`okfreq generate-report`, `okfreq trace`, `okfreq status`): the same okfreq
  code and normalisation as `requirements-lint`. It checks nothing more on Windows than that it runs;
  its reports in the `reports-static-windows-attempt-<n>` artifact have no consumer (no job or script
  downloads that artifact). See question 1.

Stay on Windows (OS-dependent, proven from the code):

- `sphinx-check`: `sphinx/preview_source_mapping.py` ships in the VSIX (`.vscodeignore` excludes only
  `sphinx/tests/**`) and runs on the user's machine; it keys its source map with
  `Path(value).expanduser().resolve()` (`_path_key`), which differs on a drive path. Its test
  (`sphinx/tests/test_sphinx_preview_mapping.py`, `_build`) builds `SPHINX_PREVIEW_SOURCE_ORIGINS` as
  JSON from raw paths: on Windows the backslashes make it invalid JSON, so `_load_origins` returns
  `{}` and the build takes the `active_source` fallback, a different code path from Linux. The request
  named it as a candidate; the proof says it stays (the request's rule: keep it when not proven).

Stay on Windows (not proven OS-independent, or no gain):

- The 14 other steps of `check`: `format`, `release-tests`, `compile`, `check-min-vscode`,
  `check-boundaries`, `check-limits`, `check-exports`, `check-markers`, `check-settings`,
  `clip-kit-test`, `release-notes-check`, `unit`, `contracts`, `security`. They are what the job exists
  for (commit 6d133819: "A change that breaks the Windows build now fails the required checks"; the
  Windows fixes of commits 0da41d75, f53e3157, d4a1238b, 1743d2e5 were in these suites), and several
  handle paths, shells or processes.
- `check-no-merge-commits` (a bash script, `scripts/check-no-merge-commits.sh`) and
  `just --unstable --fmt --check`: about 1 s together; not named by the request. See question 2.

## What changes

### justfile

- `ci-static` takes one optional argument, following `ci-visual PART` and `dev-ci STAGE`:
  `ci-static SCOPE=""`.
  - `just ci-static` (no argument) runs exactly what it runs today, in the same order:
    `check-no-merge-commits` against `just _merge-check-base`, the justfile format check, `check`,
    `audit`, `sphinx-check`, `requirements-report`, then `ci-static: passed` or `ci-static: FAILED`.
  - `just ci-static windows` runs `check-no-merge-commits` against the same base, the justfile format
    check, the steps of `check` except `requirements-lint`, then `sphinx-check`; it does not run
    `audit` or `requirements-report`. It ends with the same `ci-static: passed` /
    `ci-static: FAILED` line (CI rule 8).
  - Any other argument: `ci-static: unknown scope '<arg>' (expected nothing or 'windows')` on stderr,
    exit 1, nothing run (the `dev-ci` pattern).
  - The scope chooses the steps, not the host: `just ci-static windows` runs the same way on Linux,
    macOS and Windows (CI rule 2).
- The 14-step run of `ci-static windows` keeps the console and logs of `check`: label `check`, logs
  under `out/reports/check/`, `scripts/run-steps.sh`, the same prerequisites (`format` first; `unit`,
  `contracts` and `security` after `compile`). The step list exists once in the justfile: no second
  hand-kept copy of the 15 steps. `just check` itself is unchanged: it still holds and runs the fifteen
  steps (SwRS-MDOKFSTUDIO-CORE-099, scenario S5, unchanged).
- The comment above `ci-static` names both scopes and which steps run only in the Linux job, and why
  (OS-independent).
- `preflight` is unchanged: on Windows it still runs `just ci-static` (all steps), then
  `just ci-security`. `ci-static windows` is a subset of `ci-static`, so CI adds no step that
  `preflight` lacks (CI rule 7).

### .github/workflows/ci.yml

- Job `static-windows`: its run step becomes `just ci-static windows`. Same job name, same setup
  (`just dev-ci`, which still installs the `requirements` group: `sphinx-check` needs the `docs` group
  from the same command), same artifact name `reports-static-windows-attempt-<n>`, same
  `timeout-minutes` (see question 3).
- Its comment says it runs the static checks whose result can depend on the OS, and that
  `requirements-lint`, `audit` and `requirements-report` run in `static` only, being OS-independent.
- Job `static`: unchanged (`just ci-static`). Job `checks`: unchanged (`needs` still lists
  `static-windows`; CI rule 6).

### Documentation (CI rule 16: when a level runs changes)

- `docs/how-we-test.md`: the "Security tests" section, CI job line: the tests run in `static` and
  `static-windows`, the audit in `static` only. The "Contract tests" section stays (`sphinx-check`
  still runs in both). A sentence where the page describes `just requirements-lint` and
  `just requirements-report` says they run in the Linux `static` job only. The table row "Security"
  stays true (`just security` runs in both). `images/how-we-test/test-levels.svg`: unchanged unless a
  label becomes false.
- `CONTRIBUTING.md`: the CI stages paragraph (`just ci-static` (...)) names `just ci-static windows`
  and what it leaves out; the sentence "`ci-static` (on Linux, and again on Windows in the
  `static-windows` job)" says the Windows job runs `ci-static windows`. The "Windows" section stays
  (`just ci-static` still runs on Windows).
- `AGENTS.md`, "Main targets": "`just ci-static` (on Linux and Windows)" becomes `just ci-static`
  (job `static`) and `just ci-static windows` (job `static-windows`: the OS-dependent steps).

### Tests

- `test/build/test_workflows.py`:
  - the job `static` runs `just ci-static` with no argument and the job `static-windows` runs
    `just ci-static windows` (read from `.github/workflows/ci.yml` at the head under test; fails on
    the current file);
  - `test_static_ci_target_runs_an_online_audit_of_production_dependencies` keeps its intent (the
    default scope runs `just audit`); its recipe regex `^ci-static:\n` is adapted to the new recipe
    header, which is the only reason it changes.
- `test/build/test_no_merge_commits.py`:
  `test_ci_static_runs_the_check_first_with_the_base_of_the_ci` keeps its intent and now holds for
  both scopes (merge check first, with the CI base); its split on `"\nci-static:\n"` is adapted to the
  new header, the only reason it changes. `test_static_jobs_check_out_the_full_history` is unchanged.
- A behavioural test (in `test/build/test_workflows.py` or `test/build/test_check_runner.py`) runs the
  real `ci-static` recipe of the repository's `justfile` with stubbed `just` steps or stubbed npm/uv
  (as `_ci_visual` does with `STUDIO_NPM`, or with `STUDIO_OKFREQ`), and asserts:
  - `ci-static windows` runs the 14 steps of `check` other than `requirements-lint`, then
    `sphinx-check`, and never `requirements-lint`, `audit` or `requirements-report`;
  - `ci-static` runs all 15 steps of `check`, `audit`, `sphinx-check` and `requirements-report`;
  - an unknown scope prints the message above and exits 1 with no step run;
  - a failing step makes both scopes end with `ci-static: FAILED` and exit 1.
  The list of steps the test expects for `windows` is computed from the `check` recipe of the
  `justfile` under test minus `requirements-lint`, so a step added to `check` later runs on Windows by
  default (a step leaves Windows only by a decision written in the recipe).
- No SwRS changes: the change is in CI tooling, not in `src/`; CORE-099 holds as written. The new
  tests carry no requirement marker.

## Out of scope

- The Linux `static` job and every other job: unchanged.
- Moving any step of `check` other than `requirements-lint` off Windows (question 2 for the two cheap
  steps outside `check`).
- Speeding up `unit`, `release-tests` or `security` on Windows.
- The Windows path of the Sphinx contract test (invalid JSON for `SPHINX_PREVIEW_SOURCE_ORIGINS`, so
  the source-origins map is never loaded on Windows): an observation for a separate CR, not fixed
  here (question 4).
- The `timeout-minutes` of `static-windows` (question 3).
- A release note: the change adds no product behaviour.

## Evidence

Host and scope matrix (one line per cell; what runs is chosen by the argument, the host only decides
which job or gate calls it):

| Where | Command | Steps |
|---|---|---|
| CI `static` (ubuntu-latest) | `just ci-static` | all, as today |
| CI `static-windows` (windows-latest) | `just ci-static windows` | all but `requirements-lint`, `audit`, `requirements-report` |
| local `just preflight`, Windows | `just ci-static` | all, as today |
| local `just preflight`, Linux or macOS | `just ci-static` | all, as today |
| local, any host | `just ci-static windows` | the Windows subset |

Before the push, on the coder's machine (Windows, set up by `just dev`):

- `just release-tests`: the tests above pass; the two adapted tests and the new ones fail on the
  current `justfile` and `ci.yml` (shown by running them on `origin/main` or by reverting the change
  locally).
- `just ci-static windows`: its log shows the 14 `check` steps, no `requirements-lint` line, no
  `npm ... audit`, the `sphinx-check` pytest run, no `okfreq generate-report`, then
  `ci-static: passed`.
- `just ci-static unknown`: the refusal message, exit 1.
- `just preflight`: passes (it runs the full `just ci-static` and `just ci-security` on Windows).

Only the first CI run can prove (the runner differs from the local machine: a 4-vCPU
`windows-latest` image with its own Git for Windows, uv and npm caches):

- `static-windows` is green running `just ci-static windows`, with the steps above in its log;
- its job and `ci-static` step durations, set against the baseline (487 s and 410 s), the gain of
  `check` from the freed CPU included; the figures go in the PR body;
- `static` is green with the same steps and about the same duration as the baseline (280 s);
- `checks` is green.

## Questions for the Chief of Staff

1. `requirements-report` is not named in the request, but it falls under the request's rule (it is
   okfreq, OS-independent by the same proof) and is the largest sure gain (about 96 s of the 410 s).
   This specification moves it off Windows. Confirm, or keep it there.
2. `check-no-merge-commits` and the justfile format check stay on Windows (about 1 s together, the
   first a bash script). Keep them there, or move them to Linux only as well?
3. `static-windows` has `timeout-minutes: 20`; CI rule 11 asks for about twice the healthy duration,
   15 for most jobs. After this change the healthy duration should be about 6 min. Lower it to 15 in
   this CR, or leave it for a later one once the new duration is measured?
4. The Windows run of the Sphinx contract test never loads the source-origins map (backslashes make
   the JSON invalid, `_load_origins` returns `{}`), so it tests a fallback there. File it as a
   separate CR?
