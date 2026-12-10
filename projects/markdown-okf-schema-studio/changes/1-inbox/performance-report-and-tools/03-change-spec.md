# Keep the performance report and tools in the repository

## Goal

The study `performance-analysis` measures where Markdown OKF-Schema Studio is slow or heavy on very
complex documents. A study opens no pull request, so its report (`04-study-report.md`) and its
scripts (`experiments/`) stay in its planning folder. The owner wants them kept in the repository
(02-answers, perf-Q18/perf-Q19: "pardon. etude + CR a coté pour garder les tools"), so that:

- the report is reviewed by a pull request and kept, dated, under `docs/`, without being published
  on the site (perf-Q11);
- a later fix can be measured before and after with the same documents and the same campaign: the
  generator of complex documents and a manual command that replays the campaign (perf-Q10).

This CR starts after the study is accepted (`depends.json`: after `performance-analysis`). It takes
the study's report and `experiments/` as they are at that moment. It is an ordinary CR that opens
one pull request.

## What changes

### 1. The report, under `docs/performance/`

- New folder `docs/performance/`, holding one file:
  `docs/performance/<YYYY-MM-DD>-performance-analysis.md`, where the date is the day the campaign
  ran, as the study report gives it.
- Its content is the study's `04-study-report.md`, kept whole in its measures, findings and
  conclusions. Only these edits are allowed, each listed in the PR body:
  - a header line with the date of the campaign and the full 40-character SHA of the commit measured
    (the study's method names `2a9a2de780ea74d7d439bf1f78394e45b49f9dd3` as `main` at the grill;
    the report's own value wins), plus the machine, versions and load the report already records;
  - paths to the study's `experiments/` rewritten to the paths of the tools in the repository
    (section 2), so the report says how to replay it from the repository;
  - links into the planning surface (a CR folder, a brief, a work file) replaced by the plain name
    of the CR they point to (for example `toolbar-float-has-rule-slows-huge-pages`): the repository
    holds no path of the planning surface;
  - any user name, home path or personal data removed (perf intent: "no user name, home path or
    personal data in the report or the scripts").
- The report is in English (constitution, section 7); the owner's verbatim French quotes, if the
  report carries any, stay as quotes with their English sense.

### 2. Not on the site

- `test/site/buildSite.ts`, `renderedMarkdownFiles()`: today it renders every Markdown file under
  `docs/` except a clip's sources (`isClipSource`, `test/site/siteClips.ts`). It also leaves out
  every Markdown file under `docs/performance/`, through a named predicate beside `isClipSource`
  (for example `isPerformanceReport(repoRelativePath)`), so a later dated report is left out too.
- No site page, menu, card or link points to `docs/performance/`. The site's Performance page
  (`performance.html`, `test/site/perfPage.ts`, SwRS-MDOKFSTUDIO-CORE-100) is unchanged: it keeps
  showing the CI KPI scores only.
- Requirement (project rule "every feature or fix touches an SwRS"): no existing SwRS owns which
  `docs/` files become site pages. A new SwRS is created with `okfreq new` in the `rendering-core`
  scope, derived from `StRS-MDOKFSTUDIO-CORE-008` like SwRS-MDOKFSTUDIO-CORE-095, stating that the
  built site renders no Markdown file of `docs/performance/`, with an S1 (a report under
  `docs/performance/` is not a page) and an S2 (the other `docs/` pages are still rendered).
  `@implements_req` at the predicate, `@tests_req` at its test; `just requirements-update` run; a
  dated entry in `requirements/tiers/log.md`.

### 3. The generator of complex documents

- Brought from the study's `experiments/` into `test/probe/`, beside `perf547Document.ts` and
  `largeChapter.ts`, as TypeScript compiled by the project's build (`just compile`), for example
  `test/probe/complexDocument.ts`. If the study's generator is already TypeScript reusing
  `perf547Document.ts`, its structure is kept; a script in another language is ported, with the same
  output.
- It produces the documents of the study's matrix (perf-Q14): four sizes, about 100 KB, 500 KB,
  1 MB and 2 MB, with the same mix of many diagrams (Mermaid, PlantUML, Vega, draw.io), nested
  blocks (admonitions, grids, tabs, tables, include), sheer length and many saved comments (a
  comments sidecar); plus the one-factor variants (diagrams only, nesting only, comments only).
- Deterministic: a fixed seed, the same bytes on every call, as `perf547Document()` does. A
  generated document contains no real text and no personal data.
- Its header comment states the shape of each variant (sizes, counts of diagrams, nesting depth,
  comment threads), as `perf547Document.ts` does.
- Repository limits hold: at most 1 500 lines per file in `test/` (constitution, section 2),
  `just check`'s unused-exports and import-boundary checks.

### 4. The manual command that replays the campaign

- A new justfile recipe, `just perf-campaign` (name confirmed in the questions below), beside
  `perf-kpi`: manual, never in `check`, `preflight` or CI (perf-Q10: "No new blocking threshold in
  CI").
- It replays the study's campaign at the current checkout: the journeys (opening and reading,
  annotation: selection and comment creation, editing: typing, live update and block commit, and the
  work session of about 20 minutes in cycles followed by 2 minutes of rest) on the generated
  documents, in a real VS Code window with real mouse and keyboard through the existing `perf-547`
  harness (`test/integration/perf547.ts`, `test/integration/perfLaunch.ts`,
  `run-tests.js`), over 3 launches, as the study's method set it. Its scenario code goes under
  `test/integration/` next to `perf547.ts`.
- Its parameters let a fix be measured before and after on a subset: at least the document variant
  and the journey; the default replays the whole campaign.
- Output: under `out/reports/perf-campaign/` (git-ignored, as `out/` is): one JSON report with the
  commit SHA, a dirty flag, the machine and versions, and per journey and document the median and
  p95 latency, the CPU and memory figures the study took (extension host, webview JS heap and
  element count, child processes such as PlantUML, memory slope per cycle, CPU at rest); and a
  Markdown summary of the same figures. Each figure is printed next to the study's thresholds of a
  problem (perf-Q9: a gesture over 100 ms, an edit commit or a comment creation over 500 ms, an
  opening over 2 s, memory that grows and does not come back, CPU at rest), as information: a
  figure over a threshold never fails the command (no new threshold, perf-Q10). The command fails
  (exit 1) only when a launch or the measure itself fails.
- It opens real windows: it starts with `_require-unlocked-screen` as `perf-kpi` does (exit 3 on a
  locked screen it can detect, before any launch), and it leaves `out/reports/e2e/` and
  `out/reports/perf/` alone, as `ci-perf` leaves the e2e campaign alone.
- The CPU profile of a figure over its threshold (perf-Q15) is kept only if the study's
  `experiments/` already scripts it; it is then an option of the command, off by default.
- Machine: it runs on Windows, the machine of the campaign (perf-Q8), with Git for Windows' bash as
  every recipe. Other systems: see the questions.

### 5. Documentation

- `CONTRIBUTING.md`, after "Performance KPIs": a section "Performance campaign" that says what the
  generator produces, how to run `just perf-campaign` and its parameters, where the reports go, how
  to compare a before and an after, that it opens real windows (an unlocked, idle machine), and that
  it enforces nothing; it links the dated report under `docs/performance/`.
- `AGENTS.md`, "Main targets": one line for `just perf-campaign` (manual, real VS Code windows,
  not in `check` or `preflight`), next to `just perf-kpi`.
- `docs/how-we-test.md`: a row in the test levels table (`just perf-campaign`, CI job none,
  manual, proves nothing of an SwRS, marker none), and a short section beside "Mutation"; its drift
  test `test/site/howWeTest.test.ts` stays green.
- `CHANGELOG.md`, "Unreleased": one line, "Tooling only:" or the wording the file already uses for
  test-only lines, naming the CR and the PR.

## Decisions of the grill

1. perf-Q10, measurement tools: the generator of complex documents and a manual command that
   replays the campaign are kept in the repository; no new blocking threshold in CI. Sections 3
   and 4.
2. perf-Q11, report location: under `docs/`, reviewed by a pull request, dated, not published on the
   site. Sections 1 and 2.
3. perf-Q18, perf-Q19, why a second CR: a study opens no pull request; this ordinary CR, beside it,
   brings its report and tools in by one pull request. The whole CR.
4. From the study's intent, which this CR carries: no performance fix, no user name, home path or
   personal data. "Out of scope" and evidence E6.

## Out of scope

- Any performance fix, and any change in `src/`. The findings of the report are filed as CRs by
  the study, not here.
- Any new CI job, any change of `.github/workflows/`, of `ci-perf`, `perf-kpi`, the KPIs of
  `test/shared/perfKpi.ts` or their maximums.
- The backlog items `edit-mode-restyle-after-a-live-update`, `toolbar-float-has-rule-slows-huge-pages`
  and `deep-analysis-review`: the report gives its proposal for each; this CR changes none.
- Publishing the report on the site, or a Performance page section about it.
- Re-running the campaign to produce new figures: the report carries the study's figures. The
  command is proven by a short run (E4), not by a new campaign.

## Evidence

- E1, report: `docs/performance/<YYYY-MM-DD>-performance-analysis.md` exists at the PR head; its
  first lines name the date and a 40-character SHA that `git cat-file -e <sha>^{commit}` finds in
  the repository's history; a diff against the study's `04-study-report.md` shows only the edits
  listed in section 1, listed in the PR body.
- E2, not on the site: a unit test in `test/site/` (beside the one of SwRS-MDOKFSTUDIO-CORE-095 in
  `siteClips.test.ts`) asserts that the predicate is true for `docs/performance/x.md` and false for
  `docs/user/settings.md`, and that `renderedMarkdownFiles()` at the head under test holds no file
  under `docs/performance/` and still holds `docs/user/settings.md` and `docs/how-we-test.md`. It
  fails on the previous code (constitution, section 3). It carries `@tests_req` of the new SwRS.
- E3, generator: a unit test calls the generator for each size and each variant and asserts its
  determinism (two calls, same bytes), its size within the stated band (about 100 KB, 500 KB, 1 MB,
  2 MB), and the counts its header states (diagrams of each kind, nested blocks, comment threads).
  It runs in `just check` and writes no window.
- E4, command: on the Windows PC, with the screen unlocked, a short run of `just perf-campaign` on
  the smallest document and one journey ends with exit 0 and writes the JSON and Markdown reports
  under `out/reports/perf-campaign/`, the commit SHA in them equal to `git rev-parse HEAD`; the
  Markdown summary is quoted in the PR body (no path of the home folder in it). The recipe's
  behaviour without a window is tested in `test/build/` as `test_perf_workflows.py` tests
  `perf-kpi` with stubs: a locked screen stops it with exit 3 before any launch, a failed launch
  gives exit 1, a figure over a threshold does not change the exit code, and it does not touch
  `out/reports/e2e/` or `out/reports/perf/`; that test file is added to the `release-tests` list of
  the justfile if it is a new file.
- E5, no CI change: `git diff origin/main...HEAD -- .github/` is empty, and `ci-perf`, `perf-kpi`
  and `test/shared/perfKpi.ts` are unchanged.
- E6, no personal data: at the PR head, a search of the added and changed files for home paths and
  user names, with generic patterns only (`[A-Za-z]:[\\/]Users[\\/]`, `/home/[^/ ]+`,
  `/Users/[^/ ]+`, `@` addresses other than `noreply@`), finds nothing; `just security-scan` passes
  (it also runs gitleaks on the committed files). The search command is given in the PR body; it
  names no real user.
- E7, gates: `just check` and `just preflight` pass (on Windows, its static and security stages),
  `just requirements-update` leaves no diff, okfreq validate with `--check-links` passes.

## Questions for the Chief of Staff

1. Name of the command: `just perf-campaign` is proposed. Keep it, or take the name the study's
   `experiments/` already uses?
2. Systems: the answers name only the owner's Windows PC. Must `just perf-campaign` also be proven
   on Linux and macOS, as `just perf-kpi` is documented, or is "Windows, others untested" enough in
   CONTRIBUTING?
3. CPU profiles (perf-Q15): if the study's `experiments/` scripts the CPU profile of a figure over
   its threshold, is it brought as an option of the command (section 4), or left in the study?
4. Report file name: `docs/performance/<YYYY-MM-DD>-performance-analysis.md`, dated by the day the
   campaign ran. Acceptable, or a different folder or name?
5. The site exclusion needs a new SwRS (section 2), since no SwRS today owns which `docs/` files
   become site pages. Agreed, or should the report rather live in a `docs/` folder the site already
   leaves out (only clip sources are left out today, so none fits)?
