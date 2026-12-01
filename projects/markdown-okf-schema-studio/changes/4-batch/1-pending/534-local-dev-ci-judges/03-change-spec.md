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

Place: batch-11, stack mode (`02-answers.md`, header and item 5). The stack is CR-529, then CR-530
(`split-heavy-ci-jobs`), then this CR.

**Base: CR-530's head.** The Coder starts from the head of CR-530's branch, which sits on CR-529's
head. This specification was read on `origin/main` 0e7bcf5f (fetched 2026-12-01), on CR-529's
branch `chantier/batch-11/cr-529-fix-the-hol-scan-findings-and-add-a-secu` at 3aa38348, and in
CR-530's specification (`4-batch/1-pending/530-split-heavy-ci-jobs/03-change-spec.md`); CR-530 had
no branch yet. A line number below is main's unless it says otherwise, and is only a hint: the
Coder finds each place by its job, recipe, function, test or heading name, and writes on the
wording that CR-529 and CR-530 leave there (see "Overlap").

## What changes

### 1. `just check` runs its steps in parallel (`justfile`, a runner script)

On main (justfile line 179):

```
check: format compile check-min-vscode check-boundaries check-limits check-exports check-markers check-settings clip-kit-test unit contracts security release-tests release-notes-check requirements-lint
```

These are just dependencies, so they run one after another and stop at the first failure. The
Coder recounts the steps at the base; neither CR-529 nor CR-530 changes this line in its
specification.

**Dependencies between the steps** (read on main):

- `format` (`just --unstable --fmt`) rewrites the justfile, and other steps read the justfile
  (`test/build/test_workflows.py` parses it). So it runs alone, first.
- `compile` (`tsc -p .`, `outDir` `out`, `rootDir` `.`) writes `out/src/` and `out/test/`.
  - `unit`, `contracts` and `security` run the compiled files (`out/test/...`), so they need it.
    CR-530 adds test files to `unit`; that does not change the order.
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
- The steps are the same as at the base: none added, none removed.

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
- **Interrupt.** On INT or TERM the runner stops the process tree of each child it started itself,
  then exits non-zero. A step is `just`, which starts `npm`, `node`, `uv` and `python`, so stopping
  only the child leaves its descendants running:
  - **Windows (Git Bash):** for each child it started, the runner reads the child's Windows pid
    (in bash, `/proc/<pid>/winpid` of the `$!` it kept; in Node, `child.pid` is already the Windows
    pid) and runs `taskkill //T //F //PID <winpid>`, which stops that process and its descendants.
  - **Linux:** each child is started as the leader of its own process group (`setsid` in bash,
    `detached: true` in Node), and the runner sends the signal to that group (`kill -TERM -- -<pid>`).
  - The runner acts only on the pids it recorded when it started its children. It never looks a
    process up by name or by pattern (`taskkill //IM`, `pkill`, `killall` and the like are not
    used).
- **Not chosen: just's `[parallel]` attribute.** It interleaves the outputs, keeps no per-step log
  and gives no time per step.

**pytest with pytest-xdist (`release-tests`, main line 215; on CR-529's branch line 234):**

- `release-tests` keeps the file list it has at the base (CR-529 adds
  `test/build/test_security_scan_summary.py`) and becomes
  `uv run --no-sync --group docs --group release --group requirements pytest -n <N> <the files>`.
- `<N>` is `auto` unless the measurement favours a fixed number; the PR says which and why.
- `--no-sync` is new and is needed. On main this is the only syncing `uv run` among the steps of
  `check`. While it runs, it could rewrite `.venv` under `okfreq` and `python` processes that are
  running at the same moment. On Windows that fails on locked files.
- After this change, no step of `check` changes `.venv`. The environment comes from `just dev` (or
  `just dev-ci` in CI).
- **Probe.** Before pytest, the recipe runs one line with the same `uv run --no-sync` groups,
  `python -c "import xdist"`. When it fails, the recipe prints
  `release-tests: pytest-xdist is not installed; run \`just dev\`` and exits 1. That is a stop with
  a clear cause, not a fallback: pytest never runs without `-n`.
- A test that fails only under xdist is fixed at its cause (shared path, order dependence). It is
  never kept off xdist. The Coder names each such fix in the PR.

**The dependency.** `pytest-xdist` goes into the `docs` group of `pyproject.toml`, next to `pytest`,
with a floor at the version uv locks (`>=<locked version>`, like the other entries).

- The Coder edits `pyproject.toml`, then runs `just dev`. Its `uv sync` updates `uv.lock`, which
  should add only `pytest-xdist` and `execnet`; the diff of `uv.lock` in the PR shows that.
- Not `just update`: it upgrades every dependency, which this CR does not ask for.
- Both are PyPI packages pinned by the lock file (constitution, section 5). The owner allowed
  adding the dependency (answers, item 3).
- CI installs it through `just dev-ci` (`uv sync --group docs ...`, main line 52). No workflow change
  is needed for it.

**Text that follows the new behaviour:**

- The comment of the recipe (main line 178).
- AGENTS.md "Main targets": the `just check` bullet says the independent steps run in parallel,
  with one log per step under `out/reports/check/`.
- CONTRIBUTING.md (main line 105 area and the `just check` block, main line 260) says the same,
  and how to read a failure.
- `docs/how-we-test.md`, "Release and tooling" (main line 118): `just release-tests` runs pytest
  with pytest-xdist.

### 2. The visual jobs run on a pull request only when in scope (`.github/workflows/ci.yml`)

**Why not a workflow-level `paths:` filter.** The only required status check of `main` is `checks`
(branch protection, read 2026-12-01: `contexts: ["checks"]`). A workflow skipped by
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
    `origin/main` (main line 302).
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
- **The last line on stderr is the verdict:** `ci-visual-scope: visual=true` or
  `ci-visual-scope: visual=false` on success, and the merge-base error line on failure, so the
  job log ends on what was decided.

**The scope list: `scripts/visual-scope-paths.txt`.** One entry per line, `#` for comments. An entry
that ends with `/` is a folder and covers everything under it; any other entry is one exact file.
Prefix matching only, no glob, so the bash target and the guarding test read it the same way.

The Coder starts from the list below. It is what the visual stage reads on main:

- `ci-visual`, then `test:visual`, then `visual:render` (`package.json`): `compile`, `bundle`
  (`node esbuild.mjs`), then `node --import ./scripts/register-myst-patches.mjs
  out/test/visual/renderFixtures.js`; then `capture.py`;
- `test:breakout`: `scripts/node-test.mjs` on five `test/page/*` files;
- `merge_parts.py`.

The list:

- **Folders:**
  - `src/core/`, `src/page/`, `src/node-services/`, `src/session/`, `src/host-api/`,
    `src/host-memory/`: everything in `src/` except `src/host-vscode/` and `src/extension.ts` (see
    the closure test for why these two stay out);
  - `test/visual/`, `test/page/`, `test/shared/`.
- **Files:**
  - `test/reportPaths.ts`;
  - `esbuild.mjs`, `tsconfig.json`;
  - `package.json`, `package-lock.json`, `pyproject.toml`, `uv.lock`, `.nvmrc`, `.python-version`;
  - `.gitattributes`: it decides which fixtures and reference images are LFS files and which
    keep their line endings byte for byte, so a change there changes what the visual stage reads;
  - `justfile`;
  - `scripts/page-bundle.mjs`, `scripts/register-myst-patches.mjs`, `scripts/myst-patches.mjs`,
    `scripts/myst-patch-hooks.mjs`, `scripts/js-yaml-shim.mjs`, `scripts/node-test.mjs`,
    `scripts/e2e-campaign.mjs`;
  - `scripts/visual-scope-paths.txt` itself.

**Closure test: the list covers what the visual stage imports.** A test in `test/build/` computes
the import closure of the entries below with esbuild (`bundle: true`, `metafile: true`,
`write: false`, `node_modules` external), takes every input path of the metafiles inside the
repository, and fails on any path that no entry of the list covers, naming the path and the entry
it came from.

- **Entries it covers** (at main; the test reads them at the head):
  - every build of `esbuild.mjs`, whatever function builds it: on main the page runtime
    `src/page/main.ts` (`pageBundleOptions`), `src/page/modules/mermaidPreview.ts`
    (`mermaidBundleOptions`), `src/page/modules/vegaPreview.ts`,
    `src/page/modules/plantumlPreview.ts`, `src/core/preview/pageBuildEntry.ts`,
    `src/node-services/renderWorker.ts`, and the lazy modules of `lazyModuleOptions`
    (`lazy/highlight` = `src/core/render/highlight.ts`, `lazy/katex`);
  - `test/visual/renderFixtures.ts`;
  - the five `test:breakout` files, read from the `test:breakout` script of `package.json`
    (`out/test/page/<name>.test.js` maps to `test/page/<name>.test.ts`);
  - **the build tools themselves:** `esbuild.mjs` (it imports `scripts/myst-patches.mjs` and
    `scripts/page-bundle.mjs`), `scripts/register-myst-patches.mjs`, `scripts/node-test.mjs` and
    `scripts/e2e-campaign.mjs`, bundled as Node scripts, so a file they import (for example
    `scripts/myst-patch-hooks.mjs`, `scripts/js-yaml-shim.mjs`) must be in the list too.
- **Not missing a new build.** The test collects the `entryPoints` and `outfile` values of
  `esbuild.mjs` and `scripts/page-bundle.mjs` from their text. Every entry found must be either
  covered above or one of the two named exclusions; a new build of `esbuild.mjs` fails the test
  until it is added to one side.
- **Excluded by name, with the reason in a comment of the test:**
  - `out/bundle/extension.js` (`extensionBundleOptions`, entry `src/extension.ts`, which imports
    `src/host-vscode/`);
  - `out/test/bundle/mystRenderer.js` (entry `src/core/render/mystRenderer.ts`), used only by the
    integration tests in the extension host.

  Both are built by `npm run bundle` in the visual stage, but no visual scenario loads them. A
  change under `src/host-vscode/` or to `src/extension.ts` that breaks them is still caught: `static`
  runs `compile` on every pull request, and the push to `main` runs the visual stage and the
  real VS Code jobs. That is why `src/host-vscode/` and `src/extension.ts` stay out of the list.
  (`src/core/render/mystRenderer.ts` is under `src/core/`, so it is in scope anyway.)
- **Files read outside imports.** The Coder lists in the PR every file the stage reads without
  importing it: what `capture.py` and the `capture_*.py` files open, the fixtures, `node_modules`
  through the lock file. The Coder adds each of them to the list, or says which entry already
  covers it.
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
- **`visual` and `visual-2`:** `needs: visual-scope`,
  `if: needs.visual-scope.outputs.visual == 'true'`. Nothing else changes in them. The plain `if`
  keeps the implicit success: when `visual-scope` fails, both are skipped, and `checks` fails on
  the `visual-scope` result.
- **`report`:**
  - `needs` gains `visual-scope` (CR-530 changes its integration download step and its comment;
    this CR changes only `needs` and `if`);
  - `if: ${{ !cancelled() && needs.visual-scope.outputs.visual == 'true' }}`.

  On a push and on a dispatch (heavy or not), scope is always `true`, so `report` runs as at the
  base, CR-530's "a red part fails `report`" included. On a pull request out of scope,
  `ci-report visual` would fail with no visual artifact, so `report` is skipped. No later job reads
  its artifact on a pull request.
- **`checks`:**
  - `needs` gains `visual-scope`. At the base it reads
    `[static, static-windows, security, visual, visual-2, viewer-graph, report]` (CR-529, line 748
    of its branch); it becomes that list plus `visual-scope`.
  - **Its step keeps `RESULTS: ${{ join(needs.*.result, ' ') }}`**, so every job in `needs`,
    including one added later, is checked without editing a list. It gains two inputs:
    - `VISUAL: ${{ needs.visual-scope.outputs.visual }}`;
    - `VISUAL_RESULTS: ${{ needs.visual.result }} ${{ needs.visual-2.result }} ${{ needs.report.result }}`.
  - **The rule in the script:**
    - when every entry of `RESULTS` is `success`, it passes;
    - otherwise it passes only when `VISUAL` is `false`, `VISUAL_RESULTS` is exactly
      `skipped skipped skipped`, `RESULTS` holds exactly three `skipped`, and every other entry of
      `RESULTS` is `success`;
    - anything else fails: a `failure` or `cancelled` anywhere, a `skipped` job outside the three
      named ones (the count of `skipped` would exceed three), or a skip while `VISUAL` is `true`.
  - It prints `RESULTS`, `VISUAL_RESULTS` and the scope. A failed `visual-scope` is a non-`success`
    entry of `RESULTS`, so `checks` fails.
- **Comments:** the comment above `checks` and the one above `visual-2` say when the visual jobs run.
- **Not touched:** `static`, `static-windows`, `security`, `viewer-graph`, `release-check`,
  `integration`, `acceptance`, `stress`, `toc-loop`, `perf-547`, `gallery`, `tag-release`,
  `release`, `pages`, the inputs, and the lines CR-529 and CR-530 change.

**What follows on a push to `main`, unchanged:** `visual-scope` says `true`, so `visual`,
`visual-2`, `report`, `gallery`, `tag-release` and `pages` run on the same conditions as at the
base. If `visual-scope` itself fails on a push, `report` is skipped and `checks` fails, so a
version change is not tagged. That is the safe side.

### 3. The process guideline and the project guidelines

**`.agents/guidelines/change-requests-lifecycle.guidelines.md`** (process guideline; CR-529 and
CR-530 do not touch it):

- **"Project bindings", row "Visual evidence"** (main line 28) becomes:

  > the visual jobs of CI (`visual`, `visual-2`) at the pushed head: those of the pull request, or of
  > `gh workflow run ci.yml --ref <branch>` when the pull request is out of their scope; locally,
  > only the visual scenarios of the touched area (`npm run test:visual -- --scenario <id>` or
  > `-- --group <id>`), never the whole visual stage as a gate; otherwise the e2e group that covers
  > the change

- **"Project rules on top of chantier's steps", bullet "Early heavy CI"** (main lines 108 to 147).
  It becomes **"Local work, CI judges"**, for every change request, not only those that touch
  visual, integration or stress scenarios (answers, item 1). In order:
  1. **Local:** the tests of the touched files (their unit test files, the visual scenarios of the
     touched area, one acceptance group), then `just check` once before the push. No local run of
     the whole visual stage (`just ci-visual`) or of a real-window stage proves a change: CI runs
     them.
  2. **Early push after round 1, whatever the verdict:** the steps of today, unchanged (checkpoint
     commit, rebase, `just check` at the rebased head, push without `just preflight`, draft pull
     request with a provisional body). The pull request CI runs while the review runs. The **heavy
     dispatch** (`-f heavy=true`) keeps its trigger: the round 1 diff touches `test/integration/`
     or `test/shared/stressPlan.ts`, or the specification asks for real-window scenarios, or rule
     13 of `ci.guidelines.md` asks for it (extension host, webview). The sentence "On Windows,
     `just preflight` runs only the static stage..." stays as the reason. A change with visual
     effect whose pull request is out of the visual scope gets the plain dispatch
     `gh workflow run ci.yml --ref <branch>`.
  3. **Review:** the reviewer reads the CI result of the pushed head (the run whose `headSha` is
     that head, as "Reading the run" says) and does not run the suites again.
  4. **Proof:** a proof worth keeping is a test in the repository. No long throwaway comparison
     (old and new runs side by side, a full campaign on a detached worktree of the base) unless
     `03-change-spec.md` asks for it.

  The sub-bullets "Stack", "Open-pull-request cap", "Reading the run", "Re-dispatch" and
  "Unchanged" stay; their wording follows the new trigger. `just preflight` stays the gate before
  ready (constitution, section 4). The sentence that overrides the chantier Driver card's "gate
  before the first push" now holds for every change request.
- **Bullet "Verify"** (main line 152), per answers item 5, ruling 4:
  - A claim that a CI job proves is proved by that job's result at the pushed head (run id, job,
    conclusion), not by running the suite again.
  - The before and after images come from the scenarios that show the change: a targeted local
    run, or the visual artifacts of CI (`e2e-visual-*`) of the head and of the last push run of the
    base. They never come from a full local visual run.

**`.agents/guidelines/pull-request.guidelines.md`, "Screenshots in the PR"** (main line 122), per
ruling 4: "from the e2e/visual run" becomes "from a targeted run of the scenarios that show the
change, or from the visual artifacts of CI". This file is a project rule:
`test/build/test_guideline_isolation.py` forbids it to link to the process guideline or to name its
roles (Chief of Staff, Foreman, Driver, Inspector, Coder); "Verifier" is already there and allowed.

**`.agents/guidelines/ci.guidelines.md`:**

- **Rule 13**, on the wording CR-530 leaves (the leg names, "a red part fails `report`"): its
  pull-request sentences say that a pull request runs the static checks and `security`, and the
  Playwright/Chromium visual tests only when it changes a path of `scripts/visual-scope-paths.txt`
  (job `visual-scope`, `just ci-visual-scope`). Otherwise `visual`, `visual-2` and `report` are
  skipped and `checks` accepts it. A push to `main` and a dispatch always run them. CR-530's
  sentences stay as they are.
- **Rule 7** (main line 30) gains: `visual-scope` only decides and runs no check. Preflight runs the
  visual stage every time, so CI adds no step that preflight lacks.
- **Rule 6:** no change. `checks` keeps its name and stays the only required check.

**`docs/how-we-test.md`** (CI rule 16: a change of when a level runs), next to the integration and
stress rows CR-530 changes:

- the bullet "Every pull request" (main line 39);
- the "Simulated bench" row of the table (main line 53, "every pull request" becomes "pull request
  in the visual scope, push to `main`, dispatch");
- its section (main line 134);
- the diagram `images/how-we-test/test-levels.svg`, if its lane says the bench runs on every pull
  request.

The page names the new job `visual-scope`, or `test/site/howWeTest.test.ts` fails (it fails on any
CI job the page does not name).

**AGENTS.md** "Main targets", the CI jobs bullet: at the base it carries CR-529's wording ("A pull
request runs only the simulated jobs and `security`;", `just ci-security`) and CR-530's
(`just ci-integration [PART]`, `just ci-stress [REPEAT] [SHARD]`). This CR adds
`just ci-visual-scope` (job `visual-scope`) and says that on a pull request the visual jobs run
only in scope, keeping every word the two CRs added. **CONTRIBUTING.md**, the passage that says
what a pull request runs (main line 300, "On a pull request, CI runs only the simulated tests..."),
says the same; CR-530's integration and stress passages and its target-list paragraph stay as
they are.

### 4. Requirements

- **`SwRS-MDOKFSTUDIO-CORE-076`** (`req_lifecycle: proposed`). Scenario S12, at the base titled by
  CR-530 "Parts of the visual, integration and stress jobs", gains rows next to CR-530's; no new
  scenario ID (CR-518 takes S13):
  - a pull request that changes no path of the scope list: `visual-scope` outputs `visual=false`,
    `visual`, `visual-2` and `report` are skipped, and `checks` passes when its other jobs pass;
  - a pull request that changes a path of the list, a push to `main`, a dispatch: `visual=true`, and
    the stage runs as the rows above say;
  - `visual-scope` fails (no merge base): `checks` fails.

  `// @implements_req SwRS-MDOKFSTUDIO-CORE-076` goes on the scope logic, and `@tests_req ...#S12`
  on its tests.
- **`just check` in parallel: a new proposed SwRS in the CORE family** (answers item 5, ruling 2).
  No SwRS describes `check` itself: CORE-075 and CORE-078 cite it only as a method. The Coder takes
  the next free CORE ID at the base when writing it (the highest on main is CORE-098; CR-529 and
  CR-530 may take some), and follows `requirements/guidelines/project.guidelines.md` "During a
  change":
  - title: "`just check` runs its independent steps at the same time and names each step's result";
  - scenarios: all steps pass (one line each, summary, exit 0); one step fails (named, its log
    whole, exit 1, the others still run to their end); `compile` fails (the steps that need it are
    reported not run, exit 1); an interrupt stops the process trees of the steps it started.
  - `@implements_req` on the runner and the recipe, `@tests_req` on the runner tests and the
    recipe guard.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

### 5. Tests on the head (constitution, section 3)

- **CORE-078 S3:** `test_the_repository_check_includes_the_release_notes`
  (`test/build/test_workflows.py`, main line 280) reads the `check:` dependency line, which no
  longer exists. It is rewritten to read the step list of the new recipe. Its intent does not
  change: `check` runs `release-notes-check`. The PR says why the assertion changed.
- **CORE-076 S12:** `test_the_visual_stage_runs_in_two_jobs_each_within_its_time_budget` (main line
  390) asserts `"needs" not in job and "if" not in job` ("on every run"). That assertion becomes:
  both jobs have exactly `needs: visual-scope` and the same scope `if`, and no other dependency.
  "On every run" becomes "on every run in scope". The assertion that each visual job is in
  `_needs(jobs["report"])` and in `_needs(jobs["checks"])` (main line 398) stays as it is, and so
  does the rest of the test. The PR says why the changed assertion changed.
- **CORE-076 S5:** `test_every_job_after_a_skippable_job_opts_out_of_the_implicit_success` (main line
  186) **stays unchanged**. With this CR, `visual` and `visual-2` become skippable (a plain `if`),
  so `report` and `checks` count as after a skippable job:
  - `report` opts out with `!cancelled()` and is in `REPORTS_WHATEVER_HAPPENED`;
  - `checks` opts out with `!cancelled()` and still holds `join(needs.*.result`, which the test
    accepts (main line 195).
- **`REPORTS_WHATEVER_HAPPENED = {"report"}`** (main line 151) keeps its name; its comment gains one
  sentence: on a pull request out of the visual scope, `report` is skipped on purpose (its `if`
  reads `needs.visual-scope.outputs.visual`); whenever it runs, it merges whatever artifacts exist.
- **`test_every_needs_reference_names_a_job_the_job_needs`** (CORE-076 S3) passes unchanged
  because `report` and `checks` both need `visual-scope`.

## Overlap

The stack is CR-529, then CR-530, then this CR (answers item 5). This CR is written on the head of
CR-530, so it rebases on whatever CR-529 and CR-530 leave; it never edits their lines.

| File | CR-529 (`security-scan-ci-job`) | CR-530 (`split-heavy-ci-jobs`) | This CR |
| --- | --- | --- | --- |
| `.github/workflows/ci.yml` | new job `security`; `checks.needs` becomes `[static, static-windows, security, visual, visual-2, viewer-graph, report]` | `integration` and `stress` in parts, `report` (integration download step, comment), `heavy` input | new job `visual-scope`; `needs` and `if` of `visual`, `visual-2`; `needs` and `if` of `report`; `visual-scope` added to `checks.needs`; the `checks` step (`security` is checked through `join(needs.*.result)`, nothing to name) |
| `justfile` | `ci-security`, `security-scan`, `dev`/`dev-ci`/`update`, `preflight`, a file added to `release-tests` | `ci-integration [PART]`, `ci-stress [REPEAT] [SHARD]`, `ci-report` | `check`, `release-tests` (`--no-sync`, `-n`, the probe; its file list as at the base), new `ci-visual-scope` |
| `esbuild.mjs` | a 2-line edit | none | none; the closure test reads it at the head |
| `pyproject.toml`, `uv.lock` | groups `security`, `plugin-scanner`, `[tool.uv] conflicts` | none | `pytest-xdist` in `docs`; `uv.lock` comes from `just dev` at the base, never merged by hand, and its diff holds only `pytest-xdist` and `execnet` |
| `test/build/test_workflows.py` | tests of `security`, the uv groups, preflight; `test/build/test_security_scan_summary.py` (new file, in `release-tests`) | tests of the parts and targets | tests of `visual-scope`, `checks`, `check`, the closure test; the changes of section 5 |
| Node tests in `unit` | none | new test files | none (the runner only orders `unit`) |
| `.agents/guidelines/ci.guidelines.md` | none | rules 11, 12, 13 (leg names, "a red part fails `report`"), recovery item 4 | rules 7 and 13 (the pull-request sentences, on CR-530's wording) |
| `SwRS-MDOKFSTUDIO-CORE-076` | none | S2, S3, S6, S12 (retitled "Parts of the visual, integration and stress jobs", integration and stress rows) | S12 gains the visual-scope rows; plus a new CORE SwRS |
| AGENTS.md CI bullet | "A pull request runs only the simulated jobs and `security`;", `just ci-security` | `[PART]`, `[REPEAT] [SHARD]` | `just ci-visual-scope`, visual jobs only in scope; the `just check` bullet |
| CONTRIBUTING.md, `docs/how-we-test.md` | `security` row and bullet | integration and stress passages and rows, target-list paragraph | `check`, the pull-request passage, the simulated bench row and section, `visual-scope` named |

## Decisions (`02-answers.md`)

1. **Item 1, all 4 points:** section 3, the process guideline and its bindings. The local headless
   visual run is no longer a gate.
2. **Item 2, "only if paths touched":** section 2. The paths are listed and proved (scope list,
   closure test). The visual jobs always run on a push to `main`. A docs-only or CI-only pull
   request skips them and `checks` passes.
3. **Item 3, "yes, measured":** section 1, with the measurement under "Evidence". The output
   stays readable step by step: failing step named, its log whole.
4. **Item 4:** the overlap is named above.
5. **Item 5, the Chief of Staff's rulings:**
   1. `viewer-graph` stays on every pull request (out of scope).
   2. The parallel `just check` gets a new proposed CORE SwRS (section 4).
   3. No throwaway draft pull request: the skip is proved by the tests at the head (section 5 and
      "Evidence"), then by the first docs-only pull request after the merge, which the Chief of
      Staff watches ("What only CI can prove").
   4. The screenshots of a change come from targeted runs or CI artifacts, and the guidelines say
      so ("Verify", `pull-request.guidelines.md`).
   5. Stack order CR-529, CR-530, this CR; base CR-530's head.

## Out of scope

- The heavy jobs and their split (CR-530), and the `security` job (CR-529).
- `viewer-graph`: it still runs on every pull request (ruling 1).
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
  - the logs are written under the log folder;
  - an interrupt: a stub step that starts a child process which sleeps; the test interrupts the
    runner and checks that the runner exits non-zero and that the child's child is gone (by the
    pid the stub wrote to a file), on Linux and on Windows.
- **Recipe guard.** A test reads the `check` recipe at the head and checks:
  - its steps are exactly those of the base's `check` line;
  - `format` runs alone first;
  - `unit`, `contracts` and `security` start only after `compile`;
  - `release-tests` runs `uv run --no-sync`, `-n`, and the `import xdist` probe before pytest.
- **Scope tests** (`ci-visual-scope` on a scratch git repository, like the existing
  `git init --quiet` tests of `test_workflows.py`):
  - docs only gives `false`;
  - `.github/workflows/ci.yml` only gives `false`;
  - `src/page/...` gives `true`;
  - `.gitattributes` gives `true`;
  - a mix gives `true`;
  - a rename out of the list from inside it gives `true`;
  - `GITHUB_EVENT_NAME=push` gives `true` without a diff;
  - an unknown base gives exit 1, the message, and an empty stdout;
  - stdout holds only the `visual=` line, and the last stderr line is `ci-visual-scope: visual=<v>`.
- **Closure test** of the scope list (section 2), reading `scripts/visual-scope-paths.txt`,
  `esbuild.mjs`, `scripts/page-bundle.mjs` and `package.json` at the head.
- **Workflow tests** (`test/build/test_workflows.py`, reading `.github/workflows/ci.yml` at the
  head):
  - the `visual-scope` job: steps, pins, no LFS, `fetch-depth: 0`, output, no `if`;
  - the `needs` and `if` of `visual`, `visual-2` and `report`, and `checks` needs `visual-scope`;
  - the new `if`s evaluated with `_run_if` (main line 800) and `_context`, for a pull request with
    scope `true` and with scope `false`, a push to `main`, and a dispatch with and without
    `heavy`: `visual`, `visual-2` and `report` run in every case except the pull request out of
    scope;
  - the `checks` step script, run with `bash -e -c` and stubbed environment, on the model of the
    `tag-release` refusal-step test (`subprocess.run([_bash(), "-e", "-c", refuse["run"]], ...)`,
    main line 1079). Its env names are read from the step, as that test does. Cases:
    - all green: passes;
    - `visual`, `visual-2`, `report` `skipped` and `VISUAL` `false`, every other result `success`:
      passes;
    - the same with `VISUAL` `true`: fails;
    - `VISUAL` `false` and a fourth `skipped` in `RESULTS` (a job outside the three): fails;
    - `visual-scope` `failure`: fails;
    - `visual` `failure`: fails;
  - a guard that the step's `RESULTS` is still `${{ join(needs.*.result, ' ') }}`, so a job added
    to `checks.needs` later is required to pass without a test change.
- **Existing tests.** The tests of `tag-release`, `pages`, `gallery`, `security` and the visual
  artifacts pass unchanged, apart from the changes of section 5.
- **Measurement of `just check`**, same PC, same conditions (no other heavy process):
  - before: a detached worktree of CR-530's head (this CR's base), after `just dev`, one warm-up
    run, then 3 timed runs;
  - after: the head of this CR, the same.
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
  - the `static` and `static-windows` durations of this run next to those of the last pull request
    run at CR-530's head (its PR's run, which already holds CR-529's `release-tests` file and
    CR-530's `unit` tests), with both run ids; run 45947061700 is quoted only as history;
  - the step summary of `check` from both jobs' logs.

**What only CI can prove** (after the merge, owned by the Chief of Staff):

- the real durations on the runners;
- that GitHub reports the skipped jobs as `skipped` in `needs.<job>.result`;
- that branch protection accepts the green `checks` of a run with skipped jobs. The first
  docs-only pull request after the merge shows it: `visual-scope` with `visual=false`, `visual`,
  `visual-2` and `report` skipped, `checks` green. The Chief of Staff watches that run and reports
  its id; a red or pending `checks` there is a bug of this CR.

No host or default matrix applies: no product behaviour changes.
