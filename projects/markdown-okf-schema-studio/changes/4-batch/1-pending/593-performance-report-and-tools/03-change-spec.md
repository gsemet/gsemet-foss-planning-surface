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
the study's report and `experiments/` as they are at that moment. The study's `03-change-spec.md` is
the reference for the documents, the journeys and the thresholds (answer 4). It is an ordinary CR
that opens one pull request.

## What changes

### 1. The report, under `docs/performance/`

- New folder `docs/performance/`, holding one file:
  `docs/performance/<YYYY-MM-DD>-performance-analysis.md` (answer 8), where the date is the day the
  campaign ran, as the study report gives it.
- Its content is the study's `04-study-report.md`, kept whole in its measures, findings and
  conclusions. Only these edits are allowed, each listed in the PR body:
  - a header line with the date of the campaign and the full 40-character SHA of the commit measured
    (the study names `2a9a2de780ea74d7d439bf1f78394e45b49f9dd3` as `main` at the grill; the report's
    own value wins), plus the machine, versions, PlantUML engine and load the report already records;
  - paths to the study's `experiments/` rewritten to the paths of the tools in the repository
    (sections 3 and 4), so the report says how to replay it from the repository;
  - links into the planning surface (a CR folder, a brief, a work file) replaced by the plain name
    of the CR they point to (for example `toolbar-float-has-rule-slows-huge-pages`): the repository
    holds no path of the planning surface;
  - any user name, home path or personal data removed (study intent: no user name, home path or
    personal data).
- The report is in English (constitution, section 7); the owner's verbatim French quotes, if the
  report carries any, stay as quotes with their English sense.

### 2. Not on the site (answer 5)

- `test/site/buildSite.ts`, `renderedMarkdownFiles()`: today it renders every Markdown file under
  `docs/` except a clip's sources (`isClipSource`, `test/site/siteClips.ts`). It also leaves out
  every Markdown file under `docs/performance/`, through a small named predicate beside
  `isClipSource` (for example `isPerformanceReport(repoRelativePath)`), so a later dated report is
  left out too.
- No site page, menu, card or link points to `docs/performance/`. The site's Performance page
  (`performance.html`, `test/site/perfPage.ts`, SwRS-MDOKFSTUDIO-CORE-100) is unchanged: it keeps
  showing the CI KPI scores only.
- Requirement: no existing SwRS owns which `docs/` files become site pages. A new SwRS is created
  with `okfreq new` in the `rendering-core` scope, derived from `StRS-MDOKFSTUDIO-CORE-008` like
  SwRS-MDOKFSTUDIO-CORE-095, stating that the built site renders no Markdown file of
  `docs/performance/`, with an S1 (a report under `docs/performance/` is not a page) and an S2 (the
  other `docs/` pages are still rendered). `@implements_req` at the predicate, `@tests_req` at its
  test; `just requirements-update` run; a dated entry in `requirements/tiers/log.md`.

### 3. The generator of complex documents

- Brought from the study's `experiments/` into `test/probe/`, beside `perf547Document.ts` and
  `largeChapter.ts`, as TypeScript compiled by the project's build (`just compile`), for example
  `test/probe/complexDocument.ts`. If the study's generator is already TypeScript, its structure is
  kept; a script in another language is ported, with the same output.
- It produces the documents of the study's reduced matrix (answer 4, study perf-Q24): two mixed
  documents of about 500 KB and 2 MB, each with the same mix of many diagrams (Mermaid, PlantUML,
  Vega, draw.io), nested blocks (admonitions, grids, tabs, tables, include), sheer length and many
  saved comments (a comments sidecar, some threads in table cells); and three one-factor variants at
  about 2 MB only (diagrams only, nesting only, comments only). The included files and images are
  generated too.
- Deterministic: a fixed seed, the same bytes on every call, as `perf547Document()` does. A
  generated document contains no real text and no personal data.
- Its header comment states the shape of each document (size, counts of each diagram kind, nesting
  depth, comment threads), as `perf547Document.ts` does.
- Repository limits hold: at most 1 500 lines per file in `test/` (constitution, section 2),
  `just check`'s unused-exports and import-boundary checks.

### 4. The manual command that replays the campaign: `just perf-campaign`

- A new justfile recipe, `just perf-campaign` (answer 8), beside `perf-kpi`: manual, never in
  `check`, `preflight` or CI (perf-Q10: no new blocking threshold in CI).
- It replays the study's campaign at the current checkout, as the study's `experiments/` scripts it
  and its `03-change-spec.md` describes it, through the existing `perf-547` real-window harness
  (`test/integration/perf547.ts`, `test/integration/perfLaunch.ts`, `run-tests.js`, real mouse and
  keyboard over the CDP connection of `test/integration/realInput/harness.ts`), over 3 launches,
  median and p95 with the sample count:
  - reading: opening the side preview, to the first readable content shown and to the preview
    complete with every diagram drawn; scrolling the preview;
  - annotation: text selection to the Comment button shown; comment creation from Save to the
    highlight drawn;
  - editing: a keystroke in the preview's edit mode to the character shown; a keystroke in the
    source editor to the live update shown in the preview; a block commit to the block re-rendered;
  - the work session of 10 minutes in cycles (open several previews, edit, comment, close), memory
    read after each cycle, then 2 minutes of rest for the CPU (answer 4).
  Every journey runs on both mixed documents; a one-factor variant runs the journeys whose figure on
  a mixed document is over its threshold, as in the study. PlantUML uses the built-in engine, the
  default (study perf-Q22). Its scenario code goes under `test/integration/` next to `perf547.ts`.
- Its parameters let a fix be measured before and after on a subset: at least the document and the
  journey; with none, it replays the whole campaign (about one hour, study perf-Q23).
- Output: under `out/reports/perf-campaign/` (git-ignored, as `out/` is): one JSON report with the
  commit SHA, the machine and versions, and per journey and document the median, p95 and sample
  count, and the CPU and memory figures the study took (extension host, webview JS heap and element
  count, child processes, memory per cycle and its slope, CPU at rest); and a Markdown summary of the
  same figures. Each figure is printed next to its threshold from the study (perf-Q9: a gesture over
  100 ms, the source-editor live update included; an edit commit or a comment creation over 500 ms;
  an opening to the first readable content over 2 s, the complete preview reported with none; memory
  that grows and does not come back; CPU at rest), as information: a figure over a threshold never
  fails the command (perf-Q10). The command fails (exit 1) only when a launch or the measure itself
  fails.
- It opens real windows: it starts with `_require-unlocked-screen` as `perf-kpi` does (exit 3 on a
  locked screen it can detect, before any launch), and it leaves `out/reports/e2e/` and
  `out/reports/perf/` alone, as `ci-perf` leaves the e2e campaign alone.
- CPU profiles (answer 7): if the study's `experiments/` scripts the CPU profile of a figure over its
  threshold, it comes in as an option of the command, off by default, its files under
  `out/reports/perf-campaign/`. If the study did not script it, the command has no such option.
- Systems (answer 6): the command is proven on Windows only, with Git for Windows' bash as every
  recipe. The documentation says Linux and macOS are untested.

### 5. Documentation

- `CONTRIBUTING.md`, after "Performance KPIs": a section "Performance campaign" that says what the
  generator produces, how to run `just perf-campaign` and its parameters, how long it takes, where
  the reports go, how to compare a before and an after, that it opens real windows (an unlocked,
  idle machine), that it enforces nothing, that it is proven on Windows and untested on Linux and
  macOS (answer 6), and the CPU profile option if there is one; it links the dated report under
  `docs/performance/`.
- `AGENTS.md`, "Main targets": one line for `just perf-campaign` (manual, real VS Code windows,
  Windows only proven, not in `check` or `preflight`), next to `just perf-kpi`.
- `docs/how-we-test.md`: a row in the test levels table (`just perf-campaign`, CI job none, manual,
  proves no SwRS, marker none), and a short section beside "Performance KPIs"; its drift test
  `test/site/howWeTest.test.ts` stays green.
- `CHANGELOG.md`, "Unreleased": one line in the wording the file already uses for test-only lines
  ("Test-only:"), naming the CR and the PR.

## Decisions of the grill

1. perf-Q10, measurement tools: the generator of complex documents and a manual command that
   replays the campaign are kept in the repository; no new blocking threshold in CI. Sections 3
   and 4.
2. perf-Q11, report location: under `docs/`, reviewed by a pull request, dated, not published on the
   site. Sections 1 and 2.
3. perf-Q18, perf-Q19, why a second CR: a study opens no pull request; this ordinary CR brings its
   report and tools in by one pull request. The whole CR.
4. The reduced campaign (study perf-Q23, perf-Q24): mixed documents of about 500 KB and 2 MB,
   one-factor variants at 2 MB only, a 10-minute work session; the study's `03-change-spec.md` is
   the reference for documents, journeys and thresholds. Sections 3 and 4, evidence E3.
5. perf-tools-Q2, off the site: the report is under `docs/performance/`, with a small exclusion in
   the site builder, its SwRS and its test. Section 2, evidence E2.
6. perf-tools-Q3, systems: the command is proven on Windows only; the documentation says the others
   are untested. Sections 4 and 5, evidence E4.
7. perf-tools-Q4, CPU profiles: if the study scripted them, they come in as an option of the
   command, off by default. Section 4, evidence E4.
8. perf-tools-Q5, names: `just perf-campaign` and
   `docs/performance/<YYYY-MM-DD>-performance-analysis.md`. Sections 1 and 4.
9. From the study's intent, which this CR carries: no performance fix, no user name, home path or
   personal data. "Out of scope" and evidence E6.

## Out of scope

- Any performance fix, and any change in `src/`. The findings of the report are filed as CRs by
  the study, not here.
- Any new CI job, any change of `.github/workflows/`, of `ci-perf`, `perf-kpi`, the KPIs of
  `test/shared/perfKpi.ts` or their maximums.
- The backlog items `edit-mode-restyle-after-a-live-update`, `toolbar-float-has-rule-slows-huge-pages`
  and `deep-analysis-review`: the report gives its proposal for each; this CR changes none.
- Publishing the report on the site, or a Performance page section about it.
- The sizes of about 100 KB and 1 MB, variants at other sizes, a 20-minute session (study perf-Q24).
- Proving the command on Linux or macOS (answer 6).
- The PlantUML JAR pipeline (study perf-Q22).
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
- E3, generator: a unit test calls the generator for each mixed document and each variant and
  asserts its determinism (two calls, same bytes), its size within the stated band (about 500 KB and
  2 MB; the variants about 2 MB), and the counts its header states (diagrams of each kind, nested
  blocks, comment threads). It runs in `just check` and opens no window.
- E4, command: on the Windows PC, with the screen unlocked, a short run of `just perf-campaign` on
  the 500 KB document and one journey ends with exit 0 and writes the JSON and Markdown reports
  under `out/reports/perf-campaign/`, the commit SHA in them equal to `git rev-parse HEAD`; the
  Markdown summary is quoted in the PR body (no path of the home folder in it). If the CPU profile
  option exists, a second short run without it writes no profile, and one with it on a figure over
  its threshold writes one. The recipe's behaviour without a window is tested in
  `test/build/test_perf_workflows.py` (already in the justfile's `release-tests` list), as it tests
  `perf-kpi` with stubs: a locked screen stops it with exit 3 before any launch, a failed launch
  gives exit 1, a figure over a threshold does not change the exit code, it does not touch
  `out/reports/e2e/` or `out/reports/perf/`, and the CPU profile option, if any, is off by default.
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

None. The five questions of the first draft were answered by perf-tools-Q2 to perf-tools-Q5 and
answer 4.
