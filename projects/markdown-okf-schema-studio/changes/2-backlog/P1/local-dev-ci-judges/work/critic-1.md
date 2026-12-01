# Spec critic, round 1: `ldj` (local-dev-ci-judges)

Read: `01-intent.md`, `02-answers.md` (items 1 to 5), `03-change-spec.md`, `intake/request.md`;
`origin/main` 0e7bcf5f (fetched 2026-12-01: `justfile`, `.github/workflows/ci.yml`,
`esbuild.mjs`, `scripts/page-bundle.mjs`, `test/visual/*`, `test/build/test_workflows.py`, the
guidelines the spec edits); CR-529's branch
`chantier/batch-11/cr-529-fix-the-hol-scan-findings-and-add-a-secu` at 3aa38348; CR-530's spec
(`4-batch/1-pending/530-split-heavy-ci-jobs/03-change-spec.md`).

Verdict: **not ready**. 4 blocking findings, 6 minor. The design is sound, and the line
references I checked against `main` hold (justfile 179, 215, 52, 302; ci.yml 131, 194, 591, 721;
process guideline 28, 108, 152; pull-request guideline 122; CI rules 7 and 13; test_workflows 280
and 390).

## Blocking

### B1. The rulings of `02-answers.md` item 5 are not in the specification

The spec was written before item 5 (spec 21:43, answers 22:25) and still contradicts it:

- "Open points (for the Chief of Staff)" is still there, with all four questions open. Replace it
  with the settled answers: `viewer-graph` stays on every PR; a new proposed CORE SwRS; no
  throwaway PR; screenshots from targeted runs or CI artifacts, and the guideline says so.
- "Evidence", "After the push", "A skipped pull request" still asks for a throwaway draft PR.
  Ruling 3 forbids it. The skip case is proved by the tests (scope tests, `checks` step tests,
  `if` tests), then after the merge by the first docs-only PR, which the Chief of Staff watches.
  Say that the Verifier proves the skip case by the tests only, and move "the first docs-only PR
  after the merge" under "What only CI can prove", owned by the Chief of Staff.
- Section 4 still says "See open point 2" and "for example" for the new SwRS. Ruling 2 settles
  it: a new proposed SwRS in the CORE family (ID: see M3).
- "Decisions" lists items 1 to 4 only; add item 5.

### B2. Stack order, base and overlap are stale

The spec says "The CRs do not depend on each other. Suggested stack order: CR-529 (already
active), then this CR. `split-heavy-ci-jobs` is not in batch-11", and calls that CR "backlog P1,
being revised". Ruling 5: CR-529, then CR-530 (`split-heavy-ci-jobs`, now
`4-batch/1-pending/530-split-heavy-ci-jobs`, fully specified), then this CR. The spec must state:

- **Base:** this branch starts from CR-530's head (which sits on CR-529's head). Line numbers of
  `main` become hints; the Coder finds each place by job, recipe or heading name, as CR-530's spec
  says for itself.
- **Written on the wording of both CRs below it:**
  - `AGENTS.md` CI-jobs bullet: CR-529 rewords it (`just ci-security`, "A pull request runs only
    the simulated jobs and `security`;"), CR-530 adds `[PART]` and `[REPEAT] [SHARD]`. This CR
    edits that wording, not `main`'s lines 87 to 93.
  - `SwRS-MDOKFSTUDIO-CORE-076` S12: CR-530 retitles it "Parts of the visual, integration and
    stress jobs" and adds rows; this CR's visual-scope rows go into that table. CR-530 notes that
    CR-518 takes S13, so "no new scenario ID" must stay.
  - `ci.guidelines.md` rule 13: CR-530 adds the leg names and "a red part fails `report`"; this CR
    edits the pull-request sentences of the same paragraph.
  - `ci.yml` `report`: CR-530 changes its integration download step and the comment above the
    downloads; this CR changes its `needs` and `if`. Separate lines, same job.
  - `ci.yml` `checks.needs`: CR-529's `security` is in it (branch line 748:
    `[static, static-windows, security, visual, visual-2, viewer-graph, report]`).
  - `justfile` `release-tests`: CR-529's line (branch line 234) adds
    `test/build/test_security_scan_summary.py`; this CR adds `--no-sync -n <N>` and its runner test
    file to that line.
- **Overlap table:** replace "whichever lands later rebases" with the order above; add a CR-530
  column (`report`, rule 13, S12, `AGENTS.md`, CONTRIBUTING.md, `docs/how-we-test.md`) and CR-529's
  `esbuild.mjs` edit (2 lines; `esbuild.mjs` is in this CR's scope list and closure test).
- **Measurement baseline:** "at the base (a detached worktree of `origin/main`)" measures other
  step content: CR-529 adds a 343-line pytest file to `release-tests`, CR-530 adds tests to `unit`.
  Measure the base at the parent branch's head (CR-530's head), same PC. Same for the CI "before"
  of `static` and `static-windows`: take the parent PR's run next to run 45947061700, or say why
  `main`'s run is the fair one.

### B3. The closure test contradicts the scope list

The spec says the closure test bundles "the entries of `esbuild.mjs`". The first build of
`esbuild.mjs` is `extensionBundleOptions()`, whose entry is `src/extension.ts`
(`scripts/page-bundle.mjs` line 51), which imports `src/host-vscode/`. The list excludes both on
purpose, so the test as written fails, or the Coder must put `src/host-vscode/` back in scope
(every extension-host PR would then run the visual jobs). The spec must:

- name the entries the visual stage loads: `test/visual/renderFixtures.ts`, the `test:breakout`
  files, and the page bundles the pages read (`src/page/main.ts`,
  `src/page/modules/mermaidPreview.ts`, `vegaPreview.ts`, `plantumlPreview.ts`,
  `src/core/preview/pageBuildEntry.ts`, the lazy `src/core/render/highlight.ts` and katex); and
  exclude by name `out/bundle/extension.js` and `out/test/bundle/mystRenderer.js` (integration
  only), with one line on why: `npm run bundle` still builds the extension in the visual job, and
  a host-vscode change that breaks that build is caught by `static` (`compile`) and on the push to
  `main`;
- put in the closure the imports of the build tools themselves (`esbuild.mjs` imports
  `scripts/myst-patches.mjs` and `scripts/page-bundle.mjs`; also `scripts/node-test.mjs`,
  `scripts/e2e-campaign.mjs`, `scripts/register-myst-patches.mjs`). An esbuild metafile of the
  entries does not see them, so the `scripts/` files of the list are guarded by nothing today.

### B4. The new `checks` step loses its automatic coverage, and an existing test is not named

- Today `RESULTS: ${{ join(needs.*.result, ' ') }}` checks every job of `checks.needs`, so a job
  added there (CR-529's `security`, any later one) is checked with no other edit. Two
  hand-written lists (`RESULTS`, `VISUAL_RESULTS`) check only the names written in them: a job
  added to `needs` and forgotten in the lists passes silently. Keep a source that covers all of
  `needs` (keep `join(needs.*.result, ' ')`, or `toJSON(needs)`), and allow `skipped` only for
  `visual`, `visual-2` and `report`, by name, only when `VISUAL` is `false`; or add a guard test
  that every name of `checks.needs` is in exactly one list.
- `test_every_job_after_a_skippable_job_opts_out_of_the_implicit_success` (CORE-076 S5,
  `test_workflows.py` line 186) accepts `checks` only because its job text contains
  `join(needs.*.result` (line 195). With `visual` and `visual-2` gaining a plain `if`, they become
  skippable, and `checks` and `report` are downstream of them. If the step drops
  `join(needs.*.result`, that test fails. Say which: the step keeps it (test unchanged,
  preferred), or the test becomes a third rewritten test in section 5, with its reason.
- `report` passes that test only through `REPORTS_WHATEVER_HAPPENED = {"report"}` (line 151),
  whose name stops being true on an out-of-scope PR: say whether it is renamed or commented.
- "like the existing tests at lines 982 to 994" points at the wrong tests: those evaluate `if`
  expressions with `_run_if` (line 800). The pattern that runs a step's script in bash is the
  refusal-step test at line 1079. The new `if` of `visual`, `visual-2` and `report` should also be
  evaluated with `_run_if` for `pull_request` (scope `true` and `false`), `push` and
  `workflow_dispatch`.

## Minor (fix in the same edit; not blocking alone)

- **M1. Interrupt on Windows.** "Stops the child processes it started, by their process ids" in
  Git Bash kills the MSYS process, not the native tree (`just` -> `npm` -> `node`, `tsc`), which
  can keep files of `out/` locked. Say how (for example `taskkill //T //F //PID` on the Windows pid
  from `/proc/<pid>/winpid`), or state the limit.
- **M2. A stale `.venv` after the rebase.** With `--no-sync`, every existing worktree whose
  `.venv` predates the change fails `release-tests` on `-n` until `just dev`. pytest's message
  does not name `just dev`; a one-line probe in the recipe (`import xdist` fails -> "run
  `just dev`") makes the log say so, as the spec promises ("Its log says so").
- **M3. The SwRS ID.** The highest CORE ID on `main` is CORE-098. Take the next free ID when
  writing (backlog CRs such as CR-518 and CR-519 may claim some), and keep the title and scenarios
  the spec gives.
- **M4. CI rule 8** (each `ci-*` target ends with a pass/fail line): say that the last stderr line
  of `ci-visual-scope` is that line (for example `ci-visual-scope: visual=true`), since stdout
  carries only `visual=`.
- **M5. Scope list and LFS.** The visual jobs check out with LFS and run `git lfs fsck`; a
  `.gitattributes` change can change what they read. Add it to the list, or say why not.
- **M6. The S12 rewrite.** `test_workflows.py` line 398, inside the S12 test the spec rewrites,
  asserts each visual job is in `_needs(jobs["report"])` and `_needs(jobs["checks"])`: keep that
  assertion.

## Checked and fine

- `release-tests` is the only syncing `uv run` among the steps of `check` (`release-notes-check`
  and `okfreq` are `--no-sync`). CR-529's nested `.venv/security` and `.venv/plugin-scanner` are
  synced only by its own targets, not by `check`.
- No check script writes under `out/src` or `out/test`; `check-boundaries` writes only
  `out/boundaries/`; `scripts/node-test.mjs` writes `out/reports/<suite>/`.
- The visual fixtures are under `test/visual/fixtures/`; the `capture*.py` files import only each
  other.
- `ci-visual-scope` on a PR: `actions/checkout` with `fetch-depth: 0` fetches every branch, so
  `origin/<GITHUB_BASE_REF>` exists for a stacked PR too.
- On a push where `visual-scope` fails, `checks` fails and the refusal step of `tag-release` keeps
  a version change untagged, so `pages` does not run: the spec's "safe side" claim holds.