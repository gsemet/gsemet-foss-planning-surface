# Quick local checks, CI judges: parallel check, visual jobs on scope

## Goal

The owner (`intake/request.md`): "Il faut un système où tu peux dev en local efficacement et la CI
sanctionne. 1h de test visuel c'est intéressant uniquement si ça apporte quelque chose." Three
changes make that true:

1. **The local rule.** Agents run the tests of what they touched, then `just check` once before
   the push. They push after round 1, so CI runs while the review runs. The reviewer reads the CI
   result instead of running the suites again. A proof worth keeping is a test in the repository.
   The local headless visual run is no longer a gate.
2. **Visual jobs on scope.** On a pull request, `visual` and `visual-2` run only when the pull
   request changes a path the visual stage reads. They always run on a push to `main` and on a
   dispatch. A pull request that skips them still gets a green `checks`, the only required check.
3. **A parallel `just check`.** Its independent steps run at the same time, and pytest runs with
   pytest-xdist. The output stays readable: each step gets one line with its result and time, and
   a failing step's log is printed whole. The time before and after is measured on the same PC.

Measured before this change (`intake/request.md`, 2026-11-27):

- Pull request run 45947061700, durations in minutes: `static-windows` 8.4, `visual-2` 7.8,
  `visual` 7.4, `static` 5, `viewer-graph` 1.7.
- `just check` on the owner's PC (16 logical cores): about 4 to 5 min for 15 steps run one after
  another. Inside it, the Node unit tests take about 53 s (files already run in parallel) and pytest
  about 97 s (one test at a time).
- On CR-516, three local `just ci-visual` runs of about 13 min each gave the same 6 failures as the
  unchanged head.

Written against `origin/main` 0e7bcf5f (fetched 2026-12-01). Every path, line and job below was read
there.

Place: batch-11 (stack mode), by the owner's word (`02-answers.md`, header). For the overlap with
CR-529 and `split-heavy-ci-jobs`, see "Overlap" below.

## What changes

### 1. `just check` runs its steps in parallel (`justfile`, a runner script)

Today (justfile line 179):

```
check: format compile check-min-vscode check-boundaries check-limits check-exports check-markers check-settings clip-kit-test unit contracts security release-tests release-notes-check requirements-lint
```

These are just dependencies, so they run one after another and stop at the first failure.

**Dependencies between the steps** (read on `origin/main`):

- `format` (`just --unstable --fmt`) rewrites the justfile, and other steps read the justfile
  (`test/build/test_workflows.py` parses it). So it runs alone, first.
- `compile` (`tsc -p .`, `outDir` `out`, `rootDir` `.`) writes `out/src/` and `out/test/`.
  - `unit`, `contracts` and `security` run the compiled files (`out/test/...`), so they need it.
  - `clip-kit-test` runs `.mjs` sources and does not need it.
- No other step reads `out/src` or `out/test`:
  - `check-min-vscode`: `tsc --noEmit`.
  - `check-boundaries`: its own esbuild tree under `out/boundaries/`.
  - `check-limits`, `check-markers`, `check-exports`, `check-settings`: they read the sources and
    write only with `--update`, which `check` never passes.
  - `release-notes-check`.
  - `requirements-lint`: okfreq, `scripts/check_main_paths.py`, `check:diagrams`.
  - `release-tests`: pytest. Its subprocess tests run in `tmp_path`, with
    `just --working-directory <tmp>`.
- Each Node test suite writes its own folder, `out/reports/<suite>/` (`scripts/node-test.mjs`).

**The new `check`.** A bash recipe, so that it runs the same with Git for Windows `bash`:

- **Wave 0:** `just format`, alone.
- **Wave 1, all started together:** `compile`, `check-min-vscode`, `check-boundaries`,
  `check-limits`, `check-exports`, `check-markers`, `check-settings`, `clip-kit-test`,
  `release-tests`, `release-notes-check`, `requirements-lint`.
- **After `compile`:** `unit`, `contracts` and `security` start together as soon as `compile`
  passes. They do not wait for the rest of wave 1. If `compile` fails, they do not start, and the
  summary reports them as `not run (compile failed)`.
- Each step runs as `just <step>`, so every step stays a target you can run on its own.
- The 15 steps are the same as today: none added, none removed.

The Coder may group the steps differently if measuring shows a gain, for example to keep the two
`tsc` runs apart on a 4-core runner. Two rules hold whatever the grouping:

- a step never starts before a step it reads from;
- two steps running at the same time never write the same file.

The grouping and its timings go in the PR.

**The runner.** It lives in a script, for example `scripts/run-steps.sh`, called by the recipe, so
that tests can drive it with stub steps. Bash (the recipe language) or Node is the Coder's call; it
must behave the same on Linux and on Windows Git Bash:

- **Logs.** Each step writes its stdout and stderr to `out/reports/check/<step>.log`. The
  `static` and `static-windows` jobs already upload `out/reports/`, so CI keeps the logs. Nothing
  is interleaved on the console.
- **One line per finished step**, as it finishes:
  - `check: <step> passed (<s> s)`;
  - or `check: <step> FAILED (<s> s), log: out/reports/check/<step>.log`, followed by the whole log
    between two marker lines that name the step.
- **The ending:** a summary with one row per step (result and seconds) and the total wall time,
  then `check: passed` (exit 0) or `check: FAILED (<failed steps>)` (exit 1).
- **No early stop.** Every started step runs to its end, so one run reports every failure, like
  `ci-visual` (`failed=1` pattern).
- **Interrupt.** On INT or TERM the runner stops the child processes it started, by their process
  ids, then exits non-zero. It never matches processes by name.
- **Not chosen: just's `[parallel]` attribute.** It interleaves the outputs, keeps no per-step log
  and gives no time per step.

**pytest with pytest-xdist (`release-tests`, justfile line 215):**

- `release-tests` becomes
  `uv run --no-sync --group docs --group release --group requirements pytest -n <N> <same files>`.
- `<N>` is `auto` unless the measurement favours a fixed number; the PR says which and why.
- `--no-sync` is new and is needed. Today this is the only syncing `uv run` among the steps of
  `check`. While it runs, it could rewrite `.venv` under `okfreq` and `python` processes that are
  running at the same moment. On Windows that fails on locked files.
- After this change, no step of `check` changes `.venv`. The environment comes from `just dev` (or
  `just dev-ci` in CI). A machine without pytest-xdist fails `release-tests` on the `-n` option. Its
  log says so, and AGENTS.md "Setup" already says to run `just dev` first.
- A test that fails only under xdist is fixed at its cause (shared path, order dependence). It is
  never kept off xdist. The Coder names each such fix in the PR.

**The dependency.** `pytest-xdist` goes into the `docs` group of `pyproject.toml`, next to `pytest`,
with a floor at the version uv locks (`>=<locked version>`, like the other entries).

- The Coder edits `pyproject.toml`, then runs `just dev`. Its `uv sync` updates `uv.lock`, which
  should add only `pytest-xdist` and `execnet`; the diff of `uv.lock` in the PR shows that.
- Not `just update`: it upgrades every dependency, which this CR does not ask for.
- Both are PyPI packages pinned by the lock file (constitution, section 5). The owner allowed
  adding the dependency (answers, item 3).
- CI installs it through `just dev-ci` (`uv sync --group docs ...`, line 52). No workflow change is
  needed for it.

**Text that follows the new behaviour:**

- The comment of the recipe (line 178).
- AGENTS.md "Main targets": the `just check` bullet says the independent steps run in parallel,
  with one log per step under `out/reports/check/`.
- CONTRIBUTING.md (line 105 area and the `just check` block at line 260) says the same, and how to
  read a failure.
- `docs/how-we-test.md`, "Release and tooling" (line 118): `just release-tests` runs pytest with
  pytest-xdist.

### 2. The visual jobs run on a pull request only when in scope (`.github/workflows/ci.yml`)

**Why not a workflow-level `paths:` filter.** Today the only required status check of `main` is
`checks` (branch protection, read 2026-12-01: `contexts: ["checks"]`). A workflow skipped by
`on.pull_request.paths` reports nothing, so `checks` would stay pending and the PR could not
merge. The filter is therefore one small job whose output the visual jobs read. `checks` always
runs and passes when the visual jobs were skipped because they were out of scope.

**New target `just ci-visual-scope BASE=""`.** CI rules 1 and 2 hold: the logic lives in the
justfile, and the target runs locally the same way.

- With `GITHUB_EVENT_NAME` set to anything other than `pull_request`, it prints `visual=true` on
  stdout. On stderr it prints `ci-visual-scope: <event>, the visual stage runs on every run that is
  not a pull request`.
- Otherwise:
  - The base is `BASE`, or by default `just _merge-check-base`: `origin/<GITHUB_BASE_REF>`, or
    `origin/main` (line 302).
  - It computes `git merge-base <base> HEAD`. On a pull request, the checkout is the merge commit,
    whose first parent is the base tip, so the merge base is that tip.
  - It lists `git diff --name-only --no-renames <merge-base> HEAD`, so both the old and the new
    path of a rename count.
  - It prints `visual=true` when at least one changed path is in the scope list, and
    `visual=false` otherwise (an empty diff included).
  - On stderr it prints the matching paths (at most 20, then a count), or
    `ci-visual-scope: no changed path is read by the visual stage (<n> files changed)`.
- No merge base (a shallow checkout, an unknown base) is an error. It prints
  `ci-visual-scope: cannot find the merge base of <base> and HEAD; fetch the base`, prints nothing
  on stdout and exits 1. It never falls back to `true` or `false`.
- Stdout carries only the `visual=` line, so the job can append it to `$GITHUB_OUTPUT`.

**The scope list: `scripts/visual-scope-paths.txt`.** One entry per line, `#` for comments. An entry
that ends with `/` is a folder and covers everything under it; any other entry is one exact file.
Prefix matching only, no glob, so the bash target and the guarding test read it the same way.

The Coder starts from the list below. It is what the visual stage reads on `origin/main`:

- `ci-visual`, then `test:visual`, then `visual:render`:
  - `compile` and `bundle` (`esbuild.mjs`);
  - `test/visual/renderFixtures.ts` (it imports `src/core`, `src/node-services`, `test/shared`,
    `test/reportPaths.ts`);
  - `capture.py`;
  - `test:breakout` (`test/page/*`);
  - `merge_parts.py`.

The list:

- **Folders:**
  - `src/core/`, `src/page/`, `src/node-services/`, `src/session/`, `src/host-api/`,
    `src/host-memory/`: everything in `src/` except `src/host-vscode/` and `src/extension.ts`, which
    the layer rules keep out of the page and the render pipeline;
  - `test/visual/`, `test/page/`, `test/shared/`.
- **Files:**
  - `test/reportPaths.ts`;
  - `esbuild.mjs`, `tsconfig.json`;
  - `package.json`, `package-lock.json`, `pyproject.toml`, `uv.lock`, `.nvmrc`, `.python-version`;
  - `justfile`;
  - `scripts/page-bundle.mjs`, `scripts/register-myst-patches.mjs`, `scripts/myst-patches.mjs`,
    `scripts/myst-patch-hooks.mjs`, `scripts/js-yaml-shim.mjs`, `scripts/node-test.mjs`,
    `scripts/e2e-campaign.mjs`;
  - `scripts/visual-scope-paths.txt` itself.

**Proof that the list is complete:**

- A test computes what the visual entry points import, and fails if any imported file is outside
  the list. The entry points are `test/visual/renderFixtures.ts`, the entries of `esbuild.mjs`,
  and the `test:breakout` files. For example, the test runs esbuild with `metafile: true` and
  `write: false` on those entries.
- The Coder lists in the PR every file the stage reads outside imports: what `capture.py` and the
  `capture_*.py` files open, the fixtures, `node_modules` through the lock file. The Coder adds each
  of these files or folders to the list, or explains why it already falls under an entry.
- Removing an entry needs the same proof.

**Out of scope on purpose:**

- `.github/` is not in the list: a CI-only pull request skips the visual jobs (answers, item 2). A
  change to the visual jobs themselves is proved by `gh workflow run ci.yml --ref <branch>`: a
  dispatch is not a pull request, so the visual jobs run.
- Docs, `requirements/`, `skills/`, `.agents/`, `test/build/`, `test/integration/` and `sphinx/`
  are not in the list either.

**The workflow** (only these jobs change):

- **New job `visual-scope`:**
  - `runs-on: ubuntu-latest`, `permissions: contents: read`, `timeout-minutes: 15` (CI rule 11, the
    value for the jobs it does not name);
  - `actions/checkout` at the pinned SHA, with `fetch-depth: 0` (as `static`, so `origin/<base>`
    exists) and no LFS;
  - `extractions/setup-just` as in the other jobs. No Node, no uv, no `just dev-ci`: the target needs
    only `git` and `bash`, so CI rule 4 holds;
  - one step, with `id: scope`: `just ci-visual-scope >> "$GITHUB_OUTPUT"`;
  - output `visual: ${{ steps.scope.outputs.visual }}`;
  - it runs on every event (no `if`).
- **`visual` and `visual-2`** (lines 131, 194): `needs: visual-scope`,
  `if: needs.visual-scope.outputs.visual == 'true'`. Nothing else changes in them.
- **`report`** (line 591):
  - `needs` gains `visual-scope`;
  - `if: ${{ !cancelled() && needs.visual-scope.outputs.visual == 'true' }}`.

  On a push and on a dispatch, scope is always `true`, so `report` runs as today. On a pull request
  out of scope, `ci-report visual` would fail with no visual artifact, so `report` is skipped. No
  later job reads its artifact on a pull request.
- **`checks`** (line 721):
  - `needs` gains `visual-scope`;
  - its step gets two result lists and the scope:
    - `RESULTS` holds `static`, `static-windows`, `viewer-graph` and `visual-scope`; every one must
      be `success`;
    - `VISUAL_RESULTS` holds `visual`, `visual-2` and `report`. They must all be `success`, or, only
      when `VISUAL` (`needs.visual-scope.outputs.visual`) is `false`, all `skipped`;
    - it prints the results and the scope.

  The step stays an inline check of results, as today. A failed `visual-scope` fails `checks`.
- **Comments:** the comment above `checks` (lines 717 to 720) and the one above `visual-2` say when
  the visual jobs run.
- **Not touched:** `static`, `static-windows`, `viewer-graph`, `release-check`, `integration`,
  `acceptance`, `stress`, `toc-loop`, `perf-547`, `gallery`, `tag-release`, `release`, `pages`, the
  inputs, and every job another CR adds.

**What follows on a push to `main`, unchanged:** `visual-scope` says `true`, so `visual`,
`visual-2`, `report`, `gallery`, `tag-release` and `pages` run on the same conditions as today. If
`visual-scope` itself fails on a push, `report` and `checks` fail, so a version change is not
tagged. That is the safe side.

### 3. The process guideline and the project guidelines

**`.agents/guidelines/change-requests-lifecycle.guidelines.md`** (process guideline):

- **"Project bindings", row "Visual evidence"** (line 28) becomes:

  > the visual jobs of CI (`visual`, `visual-2`) at the pushed head: those of the pull request, or of
  > `gh workflow run ci.yml --ref <branch>` when the pull request is out of their scope; locally,
  > only the visual scenarios of the touched area (`npm run test:visual -- --scenario <id>` or
  > `-- --group <id>`), never the whole visual stage as a gate; otherwise the e2e group that covers
  > the change

- **"Project rules on top of chantier's steps", bullet "Early heavy CI"** (lines 108 to 147). It
  becomes **"Local work, CI judges"**, for every change request, not only those that touch visual,
  integration or stress scenarios (answers, item 1). In order:
  1. **Local:** the tests of the touched files (their unit test files, the visual scenarios of the
     touched area, one acceptance group), then `just check` once before the push. No local run of
     the whole visual stage (`just ci-visual`) or of a real-window stage proves a change: CI runs
     them.
  2. **Early push after round 1, whatever the verdict:** today's steps, unchanged (checkpoint
     commit, rebase, `just check` at the rebased head, push without `just preflight`, draft pull
     request with a provisional body). The pull request CI runs while the review runs. The **heavy
     dispatch** (`-f heavy=true`) keeps today's trigger: the round 1 diff touches
     `test/integration/` or `test/shared/stressPlan.ts`, or the specification asks for real-window
     scenarios, or rule 13 of `ci.guidelines.md` asks for it (extension host, webview). The
     sentence "On Windows, `just preflight` runs only the static stage..." stays as the reason. A
     change with visual effect whose pull request is out of the visual scope gets the plain
     dispatch `gh workflow run ci.yml --ref <branch>`.
  3. **Review:** the reviewer reads the CI result of the pushed head (the run whose `headSha` is
     that head, as "Reading the run" says) and does not run the suites again.
  4. **Proof:** a proof worth keeping is a test in the repository. No long throwaway comparison
     (old and new runs side by side, a full campaign on a detached worktree of the base) unless
     `03-change-spec.md` asks for it.

  The sub-bullets "Stack", "Open-pull-request cap", "Reading the run", "Re-dispatch" and
  "Unchanged" stay; their wording follows the new trigger. `just preflight` stays the gate before
  ready (constitution, section 4). The sentence that overrides the chantier Driver card's "gate
  before the first push" now holds for every change request.
- **Bullet "Verify"** (line 152):
  - A claim that a CI job proves is proved by that job's result at the pushed head (run id, job,
    conclusion), not by running the suite again.
  - The before and after images come from the scenarios that show the change: a targeted local
    run, or the visual artifacts of CI (`e2e-visual-*`) of the head and of the last push run of the
    base. They never come from a full local visual run.

**`.agents/guidelines/pull-request.guidelines.md`, "Screenshots in the PR"** (line 122): "from the
e2e/visual run" becomes "from a targeted run of the scenarios that show the change, or from the
visual artifacts of CI". This file is a project rule: `test/build/test_guideline_isolation.py`
forbids it to link to the process guideline or to name its roles (Chief of Staff, Foreman, Driver,
Inspector, Coder); "Verifier" is already there and allowed.

**`.agents/guidelines/ci.guidelines.md`:**

- **Rule 13** (line 79), first sentences: a pull request runs the static checks, and the
  Playwright/Chromium visual tests only when it changes a path of `scripts/visual-scope-paths.txt`
  (job `visual-scope`, `just ci-visual-scope`). Otherwise `visual`, `visual-2` and `report` are
  skipped and `checks` accepts it. A push to `main` and a dispatch always run them.
- **Rule 7** (line 30) gains: `visual-scope` only decides and runs no check. Preflight runs the
  visual stage every time, so CI adds no step that preflight lacks.
- **Rule 6:** no change. `checks` keeps its name and stays the only required check.

**`docs/how-we-test.md`** (CI rule 16: a change of when a level runs):

- the bullet "Every pull request" (line 39);
- the "Simulated bench" row of the table (line 53, "every pull request" becomes "pull request in
  the visual scope, push to `main`, dispatch");
- its section (line 134);
- the diagram `images/how-we-test/test-levels.svg`, if its lane says the bench runs on every pull
  request.

The page names the new job `visual-scope`, or `test/site/howWeTest.test.ts` fails (it fails on any
CI job the page does not name).

**AGENTS.md** "Main targets", the CI jobs bullet (lines 87 to 93): it names `just ci-visual-scope`
(job `visual-scope`), and says that on a pull request the visual jobs run only in scope.
**CONTRIBUTING.md** line 300 ("On a pull request, CI runs only the simulated tests...") says the
same.

### 4. Requirements

- **`SwRS-MDOKFSTUDIO-CORE-076`** (`req_lifecycle: proposed`). Scenario S12 ("Parts of the visual
  stage", line 172) gains rows; no new scenario ID:
  - a pull request that changes no path of the scope list: `visual-scope` outputs `visual=false`,
    `visual`, `visual-2` and `report` are skipped, and `checks` passes when its other jobs pass;
  - a pull request that changes a path of the list, a push to `main`, a dispatch: `visual=true`, and
    the stage runs as the rows above say;
  - `visual-scope` fails (no merge base): `checks` fails.

  `// @implements_req SwRS-MDOKFSTUDIO-CORE-076` goes on the scope logic, and `@tests_req ...#S12`
  on its tests.
- **`just check` in parallel** is a behaviour change of a project tool. No SwRS on `main` describes
  `check` itself: CORE-075 and CORE-078 cite it only as a method. The Coder follows
  `requirements/guidelines/project.guidelines.md` "During a change": a new proposed SwRS in the
  CORE family, for example "`just check` runs its independent steps at the same time and names
  each step's result". Its scenarios: all pass; one step fails (named, log whole, exit 1, the
  others still run); `compile` fails (dependent steps not run). See open point 2.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

### 5. Tests on the head (constitution, section 3)

- **CORE-078 S3:** `test_the_repository_check_includes_the_release_notes`
  (`test/build/test_workflows.py` line 280) reads the `check:` dependency line, which no longer
  exists. It is rewritten to read the step list of the new recipe. Its intent does not change:
  `check` runs `release-notes-check`. The PR says why the assertion changed.
- **CORE-076 S12:** `test_the_visual_stage_runs_in_two_jobs_each_within_its_time_budget` (line 390)
  asserts `"needs" not in job and "if" not in job` ("on every run"). It now asserts that both jobs
  have exactly `needs: visual-scope` and the same scope `if`, and no other dependency. Its intent,
  two parts side by side, stays; "on every run" becomes "on every run in scope". The PR says why.

## Overlap

The three CRs touch some of the same files; each edit stays on its own lines.

| File | CR-529 `security-scan-ci-job` (2-actives) | `split-heavy-ci-jobs` (backlog P1, being revised) | This CR | On rebase |
| --- | --- | --- | --- | --- |
| `.github/workflows/ci.yml` | new job `security`; `checks.needs` gains `security` | `integration`, `stress`, `report` (download steps, comment), `heavy` input | new job `visual-scope`; `needs` and `if` of `visual`, `visual-2`, `report`; `checks.needs` and its step | `checks.needs` is the same line as CR-529: keep both names. CR-529's `security` result goes into `RESULTS` (must be `success`). `report`: different lines from `split-heavy-ci-jobs` |
| `justfile` | `ci-security`, `security-scan`, `dev`/`dev-ci`/`update` lines, `preflight`, and the `release-tests` file list (line 215) | `ci-integration`, `ci-stress`, `ci-report` | `check` (line 179), `release-tests` (line 215: `--no-sync`, `-n`), new `ci-visual-scope` | `release-tests` is the same line as CR-529: keep both (its file plus `--no-sync -n`). This CR touches neither `preflight` nor `dev`/`update` |
| `pyproject.toml`, `uv.lock` | groups `security`, `plugin-scanner`, `[tool.uv] conflicts` | none | `pytest-xdist` in `docs` | `uv.lock` is never merged by hand: after the rebase, run `just dev` (its `uv sync` locks again), then check that the lock diff holds only the intended packages |
| `test/build/test_workflows.py` | tests of `security`, of the uv groups, of preflight | tests of the matrices and targets | tests of `visual-scope`, `checks`, `check`; two rewritten tests (section 5) | all append; no shared test |
| `.agents/guidelines/ci.guidelines.md` | none | rules 11, 12, 13 (leg names), recovery item 4 | rules 7 and 13 (pull request sentences) | rule 13: different sentences of the same paragraph |
| `SwRS-MDOKFSTUDIO-CORE-076` | none | S2, S3, S6, S12 (retitled, gains integration and stress rows) | S12 gains visual-scope rows | same table: keep both sets of rows |
| `AGENTS.md`, CONTRIBUTING.md, `docs/how-we-test.md` | `security` row and bullet | integration and stress rows | `check`, visual-scope, simulated bench row | AGENTS.md's CI bullet (lines 87 to 93) is touched by all three: the last to land keeps every addition |

The CRs do not depend on each other. Suggested stack order: CR-529 (already active), then this CR.
`split-heavy-ci-jobs` is not in batch-11; whichever lands later rebases on the table above.

## Decisions (`02-answers.md`)

1. **Item 1, all 4 points:** section 3, the process guideline and its bindings. The local headless
   visual run is no longer a gate.
2. **Item 2, "only if paths touched":** section 2. The paths are listed and proved (scope list,
   closure test). The visual jobs always run on a push to `main`. A docs-only or CI-only pull
   request skips them and `checks` passes.
3. **Item 3, "yes, measured":** section 1, with the measurement under "Evidence". The output
   stays readable step by step: failing step named, its log whole.
4. **Item 4:** the overlap is named above.

## Out of scope

- The heavy jobs and their split (`split-heavy-ci-jobs`), and the `security` job (CR-529).
- `viewer-graph`: it still runs on every pull request (open point 1).
- `sphinx-check` (its pytest runs outside `check`), `preflight`, `ci-static`'s other steps, and
  every test's content beyond the xdist fixes.
- The chantier role cards: the project guideline binds them; this CR edits no file of chantier.
- No CHANGELOG line: no user-facing change ("No user-facing change" in the PR).

## Evidence

**Environments:**

- **Local:** the owner's Windows 11 PC (16 logical cores, Git for Windows `bash`), where the
  Coder runs. There `just preflight` runs only `ci-static` (which includes `check`).
- **CI:** `static` on `ubuntu-latest`, `static-windows` on `windows-latest`. Both are fresh
  machines set up by `just dev-ci`, with no warm `.venv`. These runners have fewer cores than the
  owner's PC, so the gain of the parallel run there is measured, not assumed.
- `visual-scope` runs on `ubuntu-latest` with a full-depth checkout and nothing installed but
  `just`.

**Before the push, at the head under test:**

- **Runner tests.** A test of the runner with stub steps, run on Linux and on Windows; it is added
  to `release-tests`, so `static-windows` runs it. It covers:
  - all pass: exit 0, one `passed` line per step, the summary, `check: passed`;
  - one step fails: exit 1, the `FAILED` line names it, and its log is printed whole, last line
    included, between the marker lines;
  - the other steps still finish;
  - a failed prerequisite: its dependent steps are reported `not run`, exit 1;
  - two steps that each sleep overlap: the wall time is clearly below their sum;
  - the logs are written under the log folder.
- **Recipe guard.** A test reads the `check` recipe at the head and checks:
  - its steps are exactly the 15 of today;
  - `format` runs alone first;
  - `unit`, `contracts` and `security` start only after `compile`.
- **Scope tests** (`ci-visual-scope` on a scratch git repository, like the existing
  `git init --quiet` tests of `test_workflows.py`):
  - docs only gives `false`;
  - `.github/workflows/ci.yml` only gives `false`;
  - `src/page/...` gives `true`;
  - a mix gives `true`;
  - a rename out of the list from inside it gives `true`;
  - `GITHUB_EVENT_NAME=push` gives `true` without a diff;
  - an unknown base gives exit 1, the message, and an empty stdout;
  - stdout holds only the `visual=` line.
- **Closure test** of the scope list (section 2), reading `scripts/visual-scope-paths.txt` and the
  entry points at the head.
- **Workflow tests** (`test/build/test_workflows.py`, reading `.github/workflows/ci.yml` at the
  head):
  - the `visual-scope` job: steps, pins, no LFS, `fetch-depth: 0`, output;
  - the `needs` and `if` of `visual`, `visual-2` and `report`;
  - `checks` needs `visual-scope`.
  - The `checks` step script, run in `bash` with stubbed results, like the existing tests at lines
    982 to 994: it passes all green; it passes with the three visual results `skipped` and `VISUAL`
    `false`; it fails with them `skipped` and `VISUAL` `true`; it fails with `visual-scope`
    `failure`; it fails with `visual` `failure`.
- **Existing tests.** The tests of `tag-release`, `pages`, `gallery` and the visual artifacts pass
  unchanged, apart from the two rewritten tests of section 5.
- **Measurement of `just check`**, same PC, same conditions (no other heavy process):
  - at the base (a detached worktree of `origin/main`, after `just dev`), one warm-up run, then 3
    timed runs;
  - at the head, the same.
  - The PR gives a table of each run's wall time and the medians, plus the per-step times of the
    new summary. This comparison is asked for here, so it is not a "throwaway comparison"
    (point 4).
- **Stability.** 5 runs of `just check` in a row at the head, all green, which shows that the
  parallel steps do not collide on Windows.
- `just requirements-lint`, then `just preflight` (on Windows, its static stage).

**After the push:**

- **The pull request's own run.** This PR changes `justfile` and `pyproject.toml`, which are in
  scope, so it shows `visual-scope` with `visual=true` and the visual jobs running. `checks` is
  green.
- **The PR body:**
  - the `static` and `static-windows` durations next to run 45947061700 (5 and 8.4 min);
  - the step summary of `check` from both jobs' logs.
- **A skipped pull request.** A throwaway draft pull request, opened on top of this CR's branch,
  that changes one line of a doc only. Its run shows:
  - `visual-scope` with `visual=false`;
  - `visual`, `visual-2` and `report` skipped;
  - `checks` green.

  Its run id goes in the PR body. It is then closed without merging and its branch deleted (open
  point 3).

**What only CI can prove:**

- the real durations on the runners;
- that GitHub reports the skipped jobs as `skipped` in `needs.<job>.result`;
- that branch protection accepts the green `checks` of a run with skipped jobs.

No host or default matrix applies: no product behaviour changes.

## Open points (for the Chief of Staff)

1. **`viewer-graph`** (1.7 min) reads the site and requirements viewer, not the editor. The answers
   name "the visual jobs", so this specification leaves it on every pull request. Should it get its
   own scope too, or stay as it is?
2. **The SwRS for the parallel `just check`:** a new proposed SwRS in the CORE family (section 4),
   or rows on an existing SwRS that the Chief of Staff names?
3. **The skipped pull request of the evidence:** it counts, for a short time, against the owner's
   cap of open pull requests. Is a throwaway draft PR allowed for this proof? If not, the skip case
   is proved only by the tests, and by the first docs-only pull request after the merge.
4. **The screenshots of a PR with a visible change** now come from targeted runs or from the CI
   artifacts (section 3, "Verify" and `pull-request.guidelines.md`), never from a full local run. Is
   that what "the local headless visual run is no longer a gate" means for the evidence images
   too?
