# The site shows the performance KPI scores of the latest heavy run

## Goal

The owner asked for performance KPI scores on complex rendering cases, shown on the project's GitHub
Pages site (`intake/request.md`). The KPI job, its maximums and their requirement come first, in the
CR below this one, `518-perf-kpi-real-window-tests`. This CR takes that job's score output to the
site: a "Performance" page with the scores of the latest heavy run, linked from the site header.

Each score is shown as the median time in milliseconds and its ratio to the maximum, 1 or less
meaning met. The page shows the latest run only, with no history.

Written against main 8d44f0bf (version 1.15.1). It replaces the batch-09 text of this file;
`intake/from-split-spec.md` is kept only as history.

## Place in the stack

- Stacked directly above `518-perf-kpi-real-window-tests` (`02-answers.md`, update of 2026-12-06).
  That CR's scope is now the CI KPI job only; the local Windows command moved to
  `perf-kpi-local-command`, which this CR does not need and does not wait for.
- The CI stack ahead of CR-518 (`ci-concurrency-pr`, `visual-four-parts`, `integration-three-parts`)
  edits the same files as this CR: `.github/workflows/ci.yml` (`report`, `pages`),
  `scripts/select_e2e_run.py`, the `ci-report` recipe of the `justfile`,
  `test/build/test_select_e2e_run.py`, `SwRS-MDOKFSTUDIO-CORE-076` (S6, S12) and
  `.agents/guidelines/ci.guidelines.md` (rule 13, recovery item 4). Every change below is additive
  (a new entry, a new step, a new need) and names no visual or integration part, so a rebase over
  any of them keeps its meaning; the Coder rebases onto the head of CR-518 as it stands, never
  copies its text.
- What this CR reads from CR-518, as CR-518's specification defines it (its batch-09 text named
  these; its rewrite of 2026-12-06 is the one that counts, see question 1):
  - `test/shared/perfKpi.ts`: `PERF_KPIS` (one entry per KPI, each with `id`, `title`,
    `requirement` as `<SwRS id>#S<n>`, and `maximumMs`) and `scoreKpi`.
  - `out/reports/perf/kpi.json` (and `kpi.md`), written by the KPI campaign:
    `{ "schema": 1, "commit", "runId" (`STUDIO_E2E_RUN_ID`, which `ci.yml` sets to
    `github.run_id`, or "local"), "startedAt", "machine": { "os", "cpuModel", "cpus" }, "launches",
    "kpis": [ { id, title, requirement, samples, medianMs, maximumMs, ratio, met } ] }`.
  - The heavy KPI job of `ci.yml` (named `perf` below), with an `artifact` output naming its upload
    of `out/reports/` (`e2e-perf-attempt-${{ github.run_attempt }}` below), uploaded `if: always()`,
    and a need of `tag-release`.
  - CR-518 does not touch `report`, `ci-report`, `pages`, `pages.yml` or
    `scripts/select_e2e_run.py`: bringing its output into the merged reports and the site is this
    CR's.
- Where CR-518's final text names the job, its artifact, its leg names (if it has a matrix) or the
  report path differently, this CR uses CR-518's names; nothing else in this specification changes.

## Decisions (from `02-answers.md`)

1. Score form (perf-kpi-Q5, "A. ms et ratio (reco.)"): the page shows, per KPI, the median time in
   ms, the maximum in ms and the ratio measured / maximum; 1 or less means met.
2. Two CRs (perf-kpi-Q8, "A. Deux CR (reco.)"): the page is its own CR, above the KPI job; the job,
   maximums and requirement merge without waiting for it.
3. History (the text before the questions, no objection): the site shows the latest run only, no
   history.
4. Items 3 to 8 of `02-answers.md` (the batch-09 night, the delivery of CR-516 and CR-517, the local
   test lightening, the move to backlog P1) are history of batch-09: they no longer set this CR's
   destination, round limit or heavy run. The update of 2026-12-06 replaces them: rewrite against
   main 8d44f0bf, stack on CR-518, build on its score output.
5. Round budget (update of 2026-12-06, "3 rounds, set by the specification"): **3 rounds**. A
   finding still open after round 3 goes to the Chief of Staff, never into a fourth round.

The Chief of Staff settled (2026-11-26) that the parts that only serve the site are in this CR: the
perf download in `report`, the copy in `ci-report`, `pages` and `reports_from_caller` needing `perf`,
and `scripts/select_e2e_run.py` requiring `perf` and `e2e-perf`, with their requirement text, CI
guideline lines and tests.

## What changes

### The perf report into the merged reports: `.github/workflows/ci.yml` (`report`) and the `justfile` (`ci-report`)

- `report`: `needs` gains `perf` (today `[release-check, visual-scope, visual, visual-2, integration,
  acceptance]`). Its `if` (`!cancelled() && needs.visual-scope.outputs.visual == 'true'`) is
  unchanged: a failed or skipped `perf` never skips `report`, and a pull request (no heavy job)
  behaves as today.
- A new step after "Download the acceptance stage reports", in the form of the others: "Download the
  perf stage reports", `if: needs.perf.outputs.artifact != ''`, `actions/download-artifact` at the
  same pinned commit as the other steps (`d3f86a10...`), `pattern: ${{ needs.perf.outputs.artifact
  }}`, `path: out/ci-artifacts/perf/`, `merge-multiple: true` (one exact name, so the artifact's
  tree lands in that folder and `kpi.json` is at `out/ci-artifacts/perf/perf/kpi.json`). Not into
  `out/reports/`: the perf upload holds its own `e2e/hang-dumps/` and `probe/` folders, which must
  not overwrite the integration stage's. A comment above the step says so.
- `ci-report` (both `STAGES` values), after `node scripts/select-acceptance-attempts.mjs` and before
  `node scripts/e2e-campaign.mjs report`, one step that never sets `failed`:
  - `out/ci-artifacts/perf/perf/` exists: it replaces `out/reports/perf/` with a copy of that folder
    only and prints `perf stage: report of the perf job`;
  - else it leaves `out/reports/perf/` as it is and prints `perf stage: no perf artifact`.
  A missing or red `perf` never fails `ci-report`: the red of an exceeded maximum belongs to `perf`
  and `tag-release` (CR-518). The batch-09 text had a third, "local report" branch for a `just
  preflight` that ran the KPI campaign; preflight runs no KPI campaign on main 8d44f0bf or in
  CR-518's new scope, so that branch is dropped; the "leave it as it is" branch keeps a local
  `kpi.json` intact anyway.
- `checks` is unchanged and does not need `perf` (CI rule 13: real-window jobs are not required
  checks).

### The Pages report selection: `.github/workflows/ci.yml` (`pages`), `.github/workflows/pages.yml`, `scripts/select_e2e_run.py`

- `pages` in `ci.yml`: `needs` gains `perf` (`[tag-release, integration, acceptance, stress, perf,
  report]`); `reports_from_caller` becomes `needs.integration.result == 'success' &&
  needs.acceptance.result == 'success' && needs.stress.result == 'success' && needs.perf.result ==
  'success'`. The comments above `needs` and `reports_from_caller` name `perf`.
- `pages.yml`: only the comment above "Find the end-to-end reports of this commit" changes ("after its
  heavy jobs (integration, acceptance, stress and perf) succeeded"), and the comment above "Fetch the
  end-to-end reports of the calling run" names the perf stage among what the merged artifact holds.
  The fallback suite (`just site`) does not run `perf`: the site then has no `kpi.json` and the page
  says so.
- `scripts/select_e2e_run.py`:
  - `REQUIRED_JOBS` gains `"perf": ("perf",)` (the job's own name; its legs if CR-518 gives it a
    matrix). `jobs_problem` needs no other change: a missing or non-green `perf` makes the run
    unusable and the message names it.
  - A new constant `PERF_ARTIFACT = "e2e-perf"`, added to `STAGE_ARTIFACTS` (so to
    `REQUIRED_ARTIFACTS`): the run needs a live `e2e-perf-attempt-<n>`, and its newest
    `studio-reports` attempt must not be older than its newest `e2e-perf` attempt.
  - A run made before the `perf` job has no `perf` job: it is not selected and the suite runs, as for
    a run made before the second visual part. No legacy exception is added (unlike the integration
    split's).
  - The module docstring names `perf` among the heavy jobs and `e2e-perf` among the report artifacts.
    The existing `@implements_req SwRS-MDOKFSTUDIO-CORE-076` stays.

### The page body: `test/site/perfPage.ts` (new)

- `readKpiReport(reportsRoot: string): unknown | undefined` reads `<reportsRoot>/perf/kpi.json`:
  `undefined` when the file is absent; a file that is not JSON throws an error naming `perf/kpi.json`
  and the parse error.
- `perfPageBody(report: unknown | undefined, model: ViewerModel | undefined): string`, pure, no I/O.
- With a report, the body holds, in this order:
  - `<h1>Performance</h1>`;
  - one line: "Latest heavy run: commit `<first 7 characters of commit>`, run `<runId>`,
    `<startedAt as YYYY-MM-DD>`, `<machine.os>, <machine.cpus> CPUs`". The run id links to
    `<REPOSITORY_URL>/actions/runs/<runId>` (`REPOSITORY_URL` of `test/site/siteLinks.ts`), except
    `local`, which is plain text;
  - the sentence "Median time of `<launches>` window launches; a ratio of 1 or less meets the
    maximum." (`launches` from the file, never a written number);
  - a table `<table class="perf-table">` with the header KPI | Median (ms) | Maximum (ms) | Ratio |
    Met, one row per KPI in `PERF_KPIS` order (not the file's order). The ratio has two decimals.
    Met reads "met" for `met: true`; a row with `met: false` reads "over its maximum" and carries
    `data-met="false"`. The KPI title links to its requirement's page in the requirements viewer: the
    requirement id without its `#S<n>` part, looked up in `model.byId`; when that requirement is
    active, the link is `relativeFolderLink("performance.html", requirementDir(requirement))`
    (`test/site/siteLinks.ts`, `test/site/requirementsViewer/urls.ts`). No model, an unknown id or a
    retired one: the title is plain text.
- Without a report: `<h1>Performance</h1>` and `<p class="status">No performance run in these
  reports.</p>` (the `.status` rule of `pageDocument` exists).
- Refusals, each an error naming `perf/kpi.json` and the reason, which fails the site build: a
  `schema` other than 1; a KPI id unknown to `PERF_KPIS`; a KPI of `PERF_KPIS` missing from the file;
  a KPI entry without a number `medianMs`, `maximumMs` or `ratio`, or without a boolean `met`.
- Every text from the file is escaped (`escapeHtml` of `test/site/socialCard.ts`).
- Carries `@implements_req <the new CORE SwRS>` (see "Requirements").

### The site build: `test/site/buildSite.ts`

- `main()` reads the report with `readKpiReport(REPORTS_ROOT)` and the viewer model with
  `loadRequirementsModel(REQUIREMENTS_REPORT_PATH(EXTENSION_ROOT))`
  (`test/site/requirementsViewer/model.ts`), and writes `out/site/performance.html` with
  `pageDocument("performance", "performance.html", perfPageBody(report, model))`. No social card.
- The `pageDocument` stylesheet gains `.perf-table` (borders in `--line`, number cells right-aligned
  with `font-variant-numeric: tabular-nums`) and `.perf-table [data-met="false"]` in `--ref` (the
  colour of the failed capture status).
- `site-manifest.json` (written by `writeVideosAndManifest`): `pages` lists `performance.html`, and a
  new key `"performance": <true when kpi.json was read, else false>`. `writeVideosAndManifest` takes
  that boolean as a new parameter; `test/site/videoGalleryPage.test.ts`, its one other caller, is
  updated.
- The file (365 lines) stays under the 1 500-line limit of `scripts/check-file-sizes.mjs`.

### The site header: `test/site/siteHeader.ts`

- A "Performance" link to `performance.html` (`relativeSitePath(currentPage, "performance.html")`),
  after "Videos" and before "Requirements": Home, Contributing, How we ship, How we test, Gallery,
  Videos, Performance, Requirements (see question 2). The JSDoc lists the links in that order. Every
  page, the requirements viewer included, carries it.

### Requirements (okfreq)

Run as `uv run --no-sync --group requirements okfreq`; IDs from `okfreq new`, never by hand. Then
`just requirements-update` and a dated entry in `requirements/tiers/log.md` under the date of the
change.

- New SwRS in scope `rendering-core`, `--lifecycle proposed`, derives from
  `StRS-MDOKFSTUDIO-CORE-008` ("A reviewer reads the published site and its requirements",
  proposed). Title: "The published site shows the performance KPI scores of its heavy run".
  Normative text: when a maintainer builds the Pages site, the site SHALL hold a Performance page
  that shows, for each KPI of the latest heavy run's `kpi.json`, the median time, the maximum, their
  ratio and whether the maximum is met. Scenarios:
  - `S1 (nominal): The scores of a heavy run` - GIVEN a `kpi.json` of schema 1 with every KPI of
    `PERF_KPIS` - WHEN the site is built - THEN `performance.html` shows the short commit, the run id
    linked to its Actions run, the date and machine, and one row per KPI in `PERF_KPIS` order with
    the median, the maximum, the ratio with two decimals and "met", the KPI title linked to its
    requirement's page.
  - `S2 (boundary): No performance run` - GIVEN reports without `perf/kpi.json` - WHEN the site is
    built - THEN the page says "No performance run in these reports." and the manifest has
    `"performance": false`.
  - `S3 (boundary): A KPI over its maximum` - GIVEN a KPI with `met: false` - WHEN the page is
    written - THEN its row reads "over its maximum" and is marked.
  - `S4 (refusal): A report the page cannot read` - GIVEN a `kpi.json` that is not JSON, of another
    schema, with an unknown KPI, a KPI of `PERF_KPIS` missing or a KPI field of the wrong type -
    WHEN the site is built - THEN the build fails and names `perf/kpi.json` and the reason.
  `verification_method: test`; criteria: the unit tests of `test/site/perfPage.test.ts`.
- `SwRS-MDOKFSTUDIO-CORE-076` (proposed):
  - Normative text: the reuse of a tag's reports names the KPI job among the heavy jobs that must
    succeed, and `report` merges the perf stage when it ran.
  - S6: "`integration (1)`, `integration (2)`, `stress (1)`, `stress (2)` and every acceptance shard
    (S11) succeeded" gains `perf` in the two "yes" rows; the "no" row gains `perf` among the jobs
    "skipped, failed or absent"; the stale-report row lists `e2e-perf` among the stage artifacts; a
    new row "a run made before the `perf` job (no `perf` job) | no; the suite runs".
  - S1 and S10 ("only when `checks` and the three heavy jobs succeed ... `pages` take the reports of
    the calling run"): the reuse of the calling run's reports also needs `perf` green.
  - The scenario CR-518 adds for the KPI job (S13 in its batch-09 text): its THEN gains "`report`
    takes the perf stage from `out/ci-artifacts/perf/` and a missing perf report does not fail it".
    If CR-518's final text adds no scenario to CORE-076, this line goes in S3 as a row instead.
  - Verification notes: `test/build/test_select_e2e_run.py` also checks the perf job; the new
    `test/build/test_perf_reports.py` checks the perf download of `report`, the perf step of
    `ci-report` and the perf need of `pages`. `implemented_in_files` and `tested_in_files` follow
    from `just requirements-update`.
  - New tests carry `@tests_req SwRS-MDOKFSTUDIO-CORE-076#S6` (selection) or the scenario of the
    report line above.
- `SwRS-MDOKFSTUDIO-CORE-086` (proposed): the description, normative text, S1 and S2 name
  "Performance" between "Videos" and "Requirements"; "the seven links" becomes "the eight links";
  S1's GIVEN gains "the Performance page".
- No approved requirement's authored text changes (CORE-008, CORE-076 and CORE-086 are `proposed`),
  so no owner agreement is needed.

### CI guideline: `.agents/guidelines/ci.guidelines.md`

- Rule 13, after "a red `integration` or a red `acceptance` shard fails `report`, then `checks`": one
  sentence, "`report` also merges the stage of the KPI job `perf` when it ran; a red or missing
  `perf` never fails `report`."
- Recovery section, item 4: `perf` joins the jobs whose `artifact` output a consumer downloads, with
  one sentence: "`report` downloads the perf artifact into `out/ci-artifacts/perf/` and `ci-report`
  copies only its `perf/` folder into the merged reports, so the perf job's hang dumps do not
  overwrite the integration stage's"; and Pages (`reports_artifact`, or `scripts/select_e2e_run.py`)
  reuses a run's reports only when its `perf` job succeeded too.
- Rule 14 and recovery item 3 are CR-518's (it adds `perf` to `tag-release`); this CR does not touch
  them.

### Docs and glossary

- `CONTRIBUTING.md`, in the section CR-518 adds for the KPI job (or, if it adds none, under
  "Preview performance probe"): one sentence, "The published site's Performance page shows the scores
  of the latest heavy run (`performance.html`, built by `test/site/perfPage.ts` from the
  `perf/kpi.json` of the merged reports)."
- `.agents/glossary/common.md`: **Performance page** (the page `performance.html` of the published
  site: the KPI scores of the latest heavy run, from `out/reports/perf/kpi.json`).
- `CHANGELOG.md`, `## Unreleased`: one line for the page, in the form of the pull request guideline
  ("CHANGELOG line"); commit type `feat`.
- `docs/how-we-test.md` is not touched: this CR adds no CI job, test folder or e2e group (CI rule
  16).
- The writing skill `skills/writing-for-markdown-okf-schema-studio/` is not touched: no rendered
  syntax changes.

## Out of scope

- The KPI job itself, the campaign, the maximums and their calibration, `kpi.json` and `kpi.md`,
  `perf` in `tag-release` and its timeouts, the KPI SwRS (CR-518).
- The local comparison command, on any system (`perf-kpi-local-command`).
- A history of scores across runs or releases (decision 3); a mark out of 100 (decision 1).
- A social card for the Performance page.
- Running `perf` in the Pages workflow's fallback suite.
- When the Pages site deploys: it stays on a release tag, from that tag's heavy run, so "the latest
  heavy run" on the published site is the heavy run of the latest release.

## Evidence

- Unit (`just check`):
  - `test/site/perfPage.test.ts`, with `@tests_req <the new CORE SwRS>#S1` to `#S4`, on a `kpi.json`
    written in a temporary folder by CR-518's own writer of `kpi.json` (exported if it is not, its
    output unchanged), from `scoreKpi` results of the shipped `PERF_KPIS`, so the page reads the
    shipped producer's output at the head under test:
    - S1: the heading, the short commit, the run link `.../actions/runs/<id>`, the date, the
      machine, one row per shipped KPI in `PERF_KPIS` order (the file written in the reverse order),
      ratios with two decimals, "met", each title linked to the requirement's viewer folder (relative
      from `performance.html`) when a model holds it as active, plain text with no model; a `runId`
      of `local` gives no link. The test never hard-codes the number of KPIs.
    - S2: `readKpiReport` on a folder without `perf/kpi.json` gives `undefined`, and the body says
      "No performance run in these reports.".
    - S3: a KPI scored above its maximum gives "over its maximum" and `data-met="false"`.
    - S4: a file that is not JSON, schema 2, an unknown KPI id, a missing KPI and a `medianMs` that
      is a string each throw an error naming `perf/kpi.json` and the reason. These are prepared texts,
      since the shipped writer cannot produce them, paired with the S1 check on the writer's output.
      A title holding `<` is escaped.
  - `test/site/videoGalleryPage.test.ts`: the manifest lists `performance.html` and has
    `"performance"`.
  - `test/site/siteTheme.test.ts` (line 53) and `test/site/siteLinks.test.ts` (line 34): the expected
    header lists gain "Performance" between "Videos" and "Requirements", on a main page and on a
    viewer page; "Performance" resolves to `performance.html` from the root and to the right relative
    path from a viewer page.
  - `test/build/test_perf_reports.py` (new: `test/build/test_workflows.py` is at 1 492 of its 1 500
    lines), on the shipped `.github/workflows/ci.yml`, `pages.yml` and `justfile` at the head under
    test:
    - `report` needs `perf`; its perf download step has `if: needs.perf.outputs.artifact != ''`,
      `pattern` equal to `${{ needs.perf.outputs.artifact }}`, `path: out/ci-artifacts/perf/` and
      `merge-multiple: true`; the existing check of `test_workflows.py` that every download names the
      `artifact` output of a job it needs still passes.
    - `pages` needs `perf`, and `reports_from_caller`, evaluated over the results, is true only when
      `integration`, `acceptance`, `stress` and `perf` are all `success` (each other `perf` result
      gives false); `checks` does not need `perf`.
    - The perf step of `ci-report`, run with `bash` on prepared folders in a temporary directory:
      with `out/ci-artifacts/perf/perf/kpi.json` and an artifact `e2e/` folder, it copies the `perf/`
      folder to `out/reports/perf/`, leaves `out/reports/e2e/` untouched and prints `perf stage:
      report of the perf job`; without it, it leaves an existing `out/reports/perf/` as it is and
      prints `perf stage: no perf artifact`; neither case makes the step fail. The step's place, after
      `select-acceptance-attempts.mjs` and before `e2e-campaign.mjs report`, is checked on the
      recipe's text. If extracting the step to run it is not practical, the recipe's text is checked
      for both branches and the order, and the PR says so.
  - `test/build/test_select_e2e_run.py`: the parametrized "every green heavy job" test gains `perf`
    (skipped, failed, absent: not selected); a run with a green `perf` and a live
    `e2e-perf-attempt-<n>` is selected; a green `perf` without its artifact, an expired one, or
    `studio-reports` older than the newest `e2e-perf` attempt is not; the shipped `REQUIRED_JOBS` and
    `STAGE_ARTIFACTS` name `perf` and `e2e-perf`; the fixtures of the existing "selected" cases gain
    the perf job and artifact.
- Requirements: `just requirements-update`, `just requirements-lint`, `just check-markers`.
- Site build: `just site-assemble` with a `kpi.json` copied from a heavy run's `e2e-perf-attempt-<n>`
  artifact into `out/reports/perf/`: `out/site/performance.html` shows every KPI row and the header
  link; `out/site/site-manifest.json` has `"performance": true`. Without the file: the "No
  performance run" text and `false`. A screenshot of the page goes in the PR (pull request
  guideline), with no username or home folder in it.
- Heavy run on the branch (`gh workflow run ci.yml --ref <branch> -f heavy=true`), at the PR's final
  head: the `report` log prints `perf stage: report of the perf job`; `studio-reports-attempt-<n>`
  holds `perf/kpi.json`; the `studio-site-attempt-<n>` artifact of `gallery` holds `performance.html`
  with every KPI row and the run's commit and id. Then `just site-run gsemet/markdown-okf-schema-studio
  <head sha>` prints that run's id and its `studio-reports` name. The run id goes in the PR's test
  plan. This proves the `report` job's runner side (download layout, `cp` on ubuntu-latest), which no
  local run can.
- `just preflight` (on Windows the static and security stages; CI runs the others).
- What only a release proves: `pages` taking the calling run's reports with `perf` green, and the page
  on the published site, at the next release tag's Pages deploy.

No host or default matrix: nothing in this CR depends on the agent host or on a shipped default
versus a configured setting.

## Open questions for the Chief of Staff

1. CR-518 is being re-specified now (its `work/specifying`). This specification relies on its
   batch-09 contract: a job `perf` whose `artifact` output is `e2e-perf-attempt-<n>`, a `kpi.json` of
   schema 1 at `out/reports/perf/kpi.json` with the fields listed in "Place in the stack", and
   `PERF_KPIS` with `requirement` as `<SwRS>#S<n>`. Does CR-518's new text keep these names? If not,
   this CR follows CR-518's names (as said above); please confirm that is enough, or have this file
   updated once CR-518's specification is final.
2. The header position: the batch-09 text put "Performance" after "Gallery" and before
   "Requirements", before the Videos link existed. This specification puts it after "Videos" (Home,
   Contributing, How we ship, How we test, Gallery, Videos, Performance, Requirements), which keeps
   both earlier constraints. Is that the order wanted?
3. Pages reuse needs `perf` green, because CR-518's batch-09 text made `perf` block `tag-release`, so
   a tag implies a green `perf`. CR-518's update asks it to "say how a release is protected from a
   noisy red". If its answer lets a release be tagged with a `perf` that is not green (advisory, or
   excluded from the tag gate), the reuse rule here must follow, or every such release would rebuild
   its site by running the suite, without a Performance score. Which rule does CR-518 settle?
