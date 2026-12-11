# CR-593 investigation

Worktree HEAD = origin/main = `170f3d3d7b088c82eb21a7023def3e3a4933ba70`. No `node_modules` yet: `just dev` first.
No questions for the user.

## 1. Smallest change

No `src/` change, no `.github/` change.

| Where | What |
| --- | --- |
| `docs/performance/2026-12-11-performance-analysis.md` | the study report, edits of section 3 below |
| `test/site/siteClips.ts` (beside `isClipSource`, line 26) | `isPerformanceReport(repoRelativePath)`, with `@implements_req` |
| `test/site/buildSite.ts` `renderedMarkdownFiles()` (line 339) | also filter it out |
| `test/site/siteClips.test.ts` (near line 336) | S1 and S2 of the new SwRS |
| `requirements/tiers/swrs/rendering-core/` | `okfreq new` (derived from StRS-MDOKFSTUDIO-CORE-008, scenarios S1, S2; highest CORE today: 100), `requirements-update`, `tiers/log.md` under `## 2026-12-11` |
| `test/probe/perfComplexDocument.ts`, `test/probe/perfComplexMeasure.ts` | study files 01, 02 |
| `test/integration/perfComplex.ts` | study file 03 |
| new TS under `test/integration/` (e.g. `perfCampaign.ts`, `perfCampaignReport.ts`) | what study files 04 and 06 do |
| `test/shared/runnerArgs.ts`, `perfEnvironment.ts`, `test/reportPaths.ts`, `test/integration/run-tests.ts` | a campaign launch mode, see 1.1 |
| `test/integration/realInput/run.ts` (`single` table, beside `"perf-547"`) | `"perf-complex": () => scenarioPerfComplex(browser, page)` |
| `test/shared/hangWatchdog.ts` `stepBudgetMs` (line ~155) | add `perf-complex` to `["stress", "toc-loop"]` |
| `justfile`, beside `perf-kpi` (line ~742) | `perf-campaign: (_require-unlocked-screen "perf-campaign")` |
| `test/build/` | recipe stubs in `test_perf_workflows.py`; TS tests for runner args, report root, campaign logic, generator |
| `CONTRIBUTING.md` (new `###` before `## Scope`, line 628), `AGENTS.md` "Main targets", `docs/how-we-test.md` (table row after "Performance KPIs", line 60; section before "### Mutation"), `CHANGELOG.md` "Unreleased" (`- Test-only: ... (CR-593 ..., PR #n)`) | section 5 of the spec |

### 1.1 Why a launch mode is needed

`--trusted-only` (what study script 04 uses) writes `out/reports/e2e/` (`integration-manifest.json`, screenshots, heartbeats, hang dumps). `--perf-only` accepts only `perf-547` and writes under `out/reports/perf/runs/`. The spec forbids both folders. Smallest form: a mode beside `--perf-only` (e.g. `--campaign-only`) whose report root is under `out/reports/perf-campaign/runs/<launch>/`, set by `perfEnvironment.ts` before `reportPaths` loads (a second env variable beside `STUDIO_PERF_LAUNCH`, also forwarded in `extensionTestsEnv`), reusing `runPerfLaunch` and `trustedLaunch(undefined)`.

Orchestration (3 launches, variant choice, aggregation, exit code) is better in TS with an injectable launcher, as `perfLaunch.ts` does: the recipe stays `compile && bundle && node ...`, and the logic gets unit tests without a window.

## 2. The six study files

1. `01-perfComplexDocument.ts` -> `test/probe/perfComplexDocument.ts`, structure kept, with its `require.main` writer (`node out/test/probe/perfComplexDocument.js <folder>`). Add to the header the per-document shape S3 asks (size, diagrams per kind, nesting depth: admonitions 3 deep, grid > card, tab-set > tab-item > table; threads) and drop "CR 592".
2. `02-perfComplexMeasure.ts` -> `test/probe/perfComplexMeasure.ts`. `processTree` is Windows only (`powershell.exe`, root `code.exe`). Its `series` differs from the one in `perf547Measure.ts` (p95, count, max).
3. `03-perfComplex.ts` (about 760 lines, under 1 500) -> `test/integration/perfComplex.ts`. `run.ts` changed since `c0d08b2`: apply the README's two edits by hand. Remove the no-op `content.replace(...)` of the second session document; `initRepository`/`openFixtureRepository` duplicate `perf547.ts`.
4. `04-perf-complex.mjs` -> TS runner + justfile recipe (not a `scripts/` file): quiet-machine wait, `STUDIO_LAUNCH_TIMEOUT_MS` 45 min, per-launch log, load record, session once (500 KB, 10 min, 120 s rest). Guard the PowerShell load read by platform.
5. `05-README.md` -> not copied: `CONTRIBUTING.md` section, `AGENTS.md` line, how-we-test row and section.
6. `06-aggregate.py` -> TS report module: pooled median/p95/count (keys `open.firstContent`, `open.complete`, `scroll.wheelToFrame`, `select.releaseToButton`, `comment.buttonToBox`, `comment.saveToHighlight`, `type.editModeToggle` (a list), `type.blockOpen`, `type.keyToCharacter`, `type.commitToRender`, `live.keyToPreview`), JSON + Markdown with thresholds. Do not port its hard-coded campaign launch names.

### What the study scripts do not yet do (S4)

- Report JSON has no commit SHA, CPU model or Windows build.
- A failed journey is caught and stored as `{failed}` and the launch passes; script 04 never exits non-zero. Both must give exit 1. `complete = -1` (open timeout) is silent: treat as a measure failure.
- Memory per cycle is recorded, no slope is computed.
- Variants are manual: S4 wants them run only for journeys over threshold on a mixed document.
- Output folder is `perf-complex`; the spec says `out/reports/perf-campaign/`.
- Parameters are a JSON env value: the command needs at least document and journey as arguments; none = whole campaign.

### CPU profiles: the study scripted them, so the option is due

`03` `profiled()` (extension host, `node:inspector`, 1 ms) and `02` `profileRenderer` / `hotSpotsOf` / `summariseTrace` (Chromium trace with `v8.cpu_profiler`), turned on by `"profile": true`; `04` passes it through `one`; `05` documents it. A profiled launch replaces the timed samples and keeps summaries inside the JSON. Option: off by default; when on, an extra launch per document for the over-threshold journeys, summaries written as files under `out/reports/perf-campaign/`.

## 3. Report: what section 1 edits (line numbers of `04-study-report.md`)

- Under the title: add one header line with 2026-12-11 and `c0d08b2fbf665b5f54eb7c2d3c3d2ddf57bacdfa` (the report's value wins; it is a commit and an ancestor of origin/main) plus machine, versions, engine, load, all already recorded further down.
- Lines 36-37: `experiments/01-perfComplexDocument.ts`, `experiments/05-README.md`, `experiments/06-aggregate.py` -> repo paths and `just perf-campaign` / the CONTRIBUTING section.
- Lines 149-150: `"profile": true` and "the command in the README" -> the new option.
- Seen: no planning-surface link, user name, home path or French quote. Backlog items are already plain names. "Another batch's Driver used the same machine" (line 41) is not personal data.
- Flag, not an allowed edit: the row "admonition stacks" (line 66) shows 36/144, which count admonitions (12/48 stacks of 3).

## 4. Risks: values derived elsewhere

- `renderedMarkdownFiles()` also feeds `renderedPages` (link rewriting) and `markdownPages` (`writeLastPages`): the exclusion reaches both. A link from CONTRIBUTING or how-we-test to the report becomes a GitHub `blob/main` URL (`siteLinks.ts`), not a site page. That satisfies S5 and S2 together; no `buildSite` link change.
- Step budget `real-input` = 10 min and launch deadline = 15 min: the 2 MB journeys and the 10 min + 2 min session exceed them. Both the `stepBudgetMs` list and `STUDIO_LAUNCH_TIMEOUT_MS` are needed.
- Report roots: every constant derived from `E2E_REPORT_ROOT` (screenshots, `hang-dumps`, heartbeats, manifests) must move with the campaign mode, in launcher and extension host alike.
- `--perf-only` refusals and `test/build/{runnerArgs,reportPaths,perfLaunch}.test.ts` must stay as they are.
- Scenario name: it is a single scenario, so `realInputNames.ts` and the 101 default names do not change.
- `.secrets.baseline` scan: detect-secrets flags quoted hex strings. The backticked SHA of the report is as in `docs/release-evidence.md` (not flagged); if the generator test pins digests, do not quote long hex without `// pragma: allowlist secret`.
- `howWeTest.test.ts`: links of the new section must resolve; no new `test/` folder, CI job or group.
- Stack: another CR may take the same CORE id: `just requirements-ids-check`.
- S4 "CPU and memory ... per journey": port what script 03 records; no new measures.

## 5. Evidence plan

Kind: test tooling, documentation and a site-builder exclusion. No UI change, so no screenshot: command output, generated files and tests.

| | Before | After | How |
| --- | --- | --- | --- |
| E1 | no `docs/performance/` | report at head | `git cat-file -e c0d08b2f...^{commit}`; `git diff --no-index <study report> docs/performance/<file>` shows only section 3's edits, listed in the PR body |
| E2 | the new test fails | passes | unit test: predicate true/false; `renderedMarkdownFiles()` has nothing under `docs/performance/`, still has `docs/user/settings.md` and `docs/how-we-test.md`. Run it once without the filter to show red |
| E3 | no generator | passes | unit test, no window: two calls same bytes, size bands, counts. The port can be shown identical to the study: sizes 507387, 2026526, 1992470, 1992658, 1992900 bytes, SHA-256 prefixes 86725b6a, 36efa232, f7ccadb1, 89a43d93, 4ba3bce9 |
| E4 | no recipe | short real run | below |
| E5 | | empty | `git diff origin/main...HEAD -- .github/`; `ci-perf`, `perf-kpi`, `perfKpi.ts` unchanged |
| E6 | | nothing found | search of added/changed files with the spec's generic patterns (command in PR body); `just security-scan` |
| E7 | | green | `just check`, `just preflight` (Windows: static and security), `requirements-update` without diff, okfreq validate `--check-links` |

### E4 on this Windows PC

1. `just dev` in the worktree. Commit everything first, so the SHA is the PR head's and the tree is clean.
2. Screen unlocked, PC idle, no other VS Code test window (no other Driver running one). Windows has no lock detection: only `STUDIO_SCREEN_LOCKED=1` triggers exit 3; the Coder cannot prove the screen state, the passing run does.
3. Put a sentinel file in `out/reports/e2e/` and in `out/reports/perf/`; list both folders before and after: identical.
4. Run `just perf-campaign` for the 500 KB document, journey `comment` (3 launches). That journey is over threshold in the study (Save to highlight 1605 ms > 500 ms). Allow for the quiet-load wait (up to 30 min per launch): run in the background with a long timeout.
5. Show: exit 0; JSON and Markdown under `out/reports/perf-campaign/`; SHA in both = `git rev-parse HEAD`; over-threshold figure printed with its threshold; no profile file. Quote the Markdown summary in the PR body after the E6 pattern search on it (profile summaries and process names carry file basenames only; check anyway).
6. Same run with the profile option: exit 0 and profile files present.
7. Over-threshold variant selection and "failed journey = exit 1" have no real-window proof in a short run: TS unit tests with a stub launcher. `test_perf_workflows.py` (stubs, cannot depend on `out/`) shows: locked screen exit 3 before any launch, failed launch exit 1, sentinels untouched, profile off by default.

Cannot be shown: Linux and macOS; real lock detection on Windows; the full one-hour campaign (variants and session included), which the spec leaves out. The session path is therefore unproven by E4 unless the Coder adds one short session run with reduced minutes; say so in the PR body.
