# CR-519 investigation

Read at head e0349df (CR-518 final, PR 612), the real base. Worktree clean, nothing run but reads.

## Files and smallest change

The specification stands. Its design needs no change to a CR-518 source file.

- `.github/workflows/ci.yml`: `report` needs `perf` and downloads its artifact after the acceptance step (about line 857); `pages` (about line 1047) needs `perf`, and `reports_from_caller` requires its success; update the `pages` comments.
- `justfile` `ci-report` (about line 687): copy `out/ci-artifacts/perf/perf/` over `out/reports/perf/`, between `select-acceptance-attempts.mjs` and `e2e-campaign.mjs report`.
- `.github/workflows/pages.yml`: two comments. `scripts/select_e2e_run.py`: `REQUIRED_JOBS`, `STAGE_ARTIFACTS`, docstring.
- New `test/site/perfPage.ts` and `perfPage.test.ts` (picked up by `test:unit`). `test/site/buildSite.ts`: page, CSS, manifest, new `writeVideosAndManifest` parameter. `test/site/siteHeader.ts`: link and JSDoc.
- Requirements (new proposed SwRS, CORE-076, CORE-086, `log.md` section `## 2026-12-06`), `ci.guidelines.md`, `CONTRIBUTING.md`, glossary, CHANGELOG.

Helpers that exist: `escapeHtml` (`socialCard.ts`), `REPOSITORY_URL`, `relativeFolderLink` (`siteLinks.ts`), `loadRequirementsModel` (`requirementsViewer/model.ts`), `requirementDir` (`requirementsViewer/urls.ts`).

## The three open questions

**1. Names are kept.**
- Job `perf`: no `name:`, no matrix, no legs, `needs: release-check`, no `continue-on-error`.
- Output `artifact` and upload name: `e2e-perf-attempt-<run_attempt>`, path `out/reports/`, uploaded `if: always()`.
- `out/reports/perf/kpi.json`: `{schema: 1, commit (full sha), runId ("local" off CI), startedAt, machine: {os, cpuModel, cpus}, launches: 3, kpis: [{id, title, requirement, samples, medianMs, maximumMs, ratio, met}]}`. Written before any verdict.
- Writer: `writeScores` in `test/integration/perfKpiCampaign.ts`, not exported. `run(args, io)`, `CampaignIo` and `defaultIo` are. The page test can produce real writer output with `run([], io)` on a temp `perfRoot` (pattern in `test/build/perfKpi.test.ts`), reverse order via `io.kpis`.
- `PERF_KPIS` (`test/shared/perfKpi.ts`): `{id, title, series, requirement: "SwRS-MDOKFSTUDIO-REVIEW-231#S<n>", maximumMs}`; `comment-selection` 40 ms, `comment-create` 1170 ms.
- CORE-076 scenario added: **S14** "The performance KPI job" (S13 is superseded PR runs). CONTRIBUTING section: **"### Performance KPIs"**.
- **One difference:** `maximumMs` and `ratio` may be `null` (uncalibrated KPI). The specification refuses non-numbers, so such a writer output would fail the site build and the `gallery` job. Recommended: accept the pair as `null` and show "none yet" / "-" / "no maximum", recorded as a deviation. Otherwise keep the refusal knowingly. For the Driver or Chief of Staff to decide.

**2. Header order.** Current: Home, Contributing, How we ship, How we test, Gallery, Videos, Requirements. The specified order fits; the code gives no reason against it.

**3. Settled: `perf` is not advisory.** `tag-release` needs `perf` and tags only on success; no `continue-on-error`. It never fails `report` or `checks`. The reuse rule stands. Noise protection is "Re-run failed jobs" and maximums at twice the pooled median (headroom only 1.35 on `comment-create`).

## Where the specification no longer matches, or misses

Tests that will break (the specification does not name them):
- `test/build/test_perf_workflows.py` line 56: asserts that only `tag-release` needs `perf`. Now `report`, `pages`, `tag-release`; still not `checks`.
- `test/build/test_workflows.py`: `test_report_merges_each_stage_from_the_attempt_that_produced_it` (about 1329-1372, six patterns, step unpacking); `test_pages_reuses_the_reports_of_the_release_run_when_its_heavy_jobs_are_green` (about 1213, `green` lacks `perf`). Optional `perf` row at about 1275.
- `test/build/test_select_e2e_run.py`: `LEGS`/`GOOD_JOBS` (21-22), hardcoded artifact lists (about 255 and 305-403), heavy-job rejection cases (150-178), message test (about 407).
- `test/site/requirementsViewer/write.test.ts` 22 and 68 (Videos next to Requirements); `requirementsViewer/pages.test.ts` 40 (known site pages lacks `performance.html`); `siteTheme.test.ts` 51-53; `siteLinks.test.ts` 34-36.
- `test/site/videoGalleryPage.test.ts` 130 and 137: call signature and `manifest.pages`.

Statements to correct:
- `report` needs four visual jobs (`visual` to `visual-4`), plus `integration` (still two parts) and `acceptance`.
- `test_workflows.py` is 1476 of 1500 lines (not 1492). Put the new Python tests in `test_perf_workflows.py` (199 lines). A new Python file would also have to be added to the `release-tests` list in the `justfile`, or `just check` never runs it.
- `just preflight` does run the campaign (`just ci-perf compare`, outside Windows). A local site can then show a `local` run, possibly over the CI maximum, while `ci-report` prints `no perf artifact`. Update the preflight comment "Neither ci-report nor ci-gallery reads the perf run" and the matching comment in `test_workflows.py` (about 627).
- The perf artifact holds `perf/` (with the launch files `perf/runs/launch-<k>/`), `probe/` and `e2e/hang-dumps/post-step/`. Copying only `perf/` is right; the launch files get published under the site's `reports/perf/`.
- CORE-076 S1 and S10 already speak of four heavy jobs including `perf`; S4 and S5 too.
- CORE-076 S6 keeps a row "run made before the parts ... selected: yes", and `test_a_run_made_before_the_split_is_still_selected` (about 385-403) tests it. Such runs have no `perf`, so "no legacy exception" empties that path. Smallest: keep the legacy code, add the `perf` job and artifact to that fixture, qualify the row.
- `select_e2e_run.py` `jobs_problem`: with `perf` in `REQUIRED_JOBS` the message reads "'integration' and 'stress' and 'perf' of a run made before the split". Reword it, although the specification says no other change.
- `report` needing `perf` means "Re-run failed jobs" on a red `perf` also re-runs `report` and `checks`. `ci.guidelines.md` recovery item 3 says "(after an integration or acceptance failure)", which becomes incomplete although the specification leaves item 3 alone. Add `perf` to item 4's list and to the CORE-076 S3 artifact-output row.
- CORE-076 S14: add the new `report`/`pages` facts there and tag the new tests `#S14`.

Seen, not in scope: the hang-diagnostics paragraph of `CONTRIBUTING.md` says the `perf` step is limited to 12 minutes; `ci.yml` says 11 (CR-518 text).

## Risks

- "Seven links" becomes eight: `siteHeader.ts` JSDoc, CORE-086 description, normative text, S1 and S2, and the tests above.
- A strict reader fails the whole site build (`gallery`, `pages`, local preflight outside Windows) on a malformed `kpi.json`.
- Eight header links at narrow width: none found in `siteLayout.browser.test.ts`; check in the screenshot.
- `docs/how-we-test.md` "Performance KPIs" (about line 210) does not mention the page; nothing there becomes false.

## Questions for the user

None.

## Evidence plan

Kind: CI wiring, a new site page, requirements and docs. Screenshots per `pull-request.guidelines.md`: before on a detached worktree of the base (e0349df, not `origin/main`), after at the pushed head, none showing a user name or home folder.

| Shows | Before | After |
| --- | --- | --- |
| Page and header (`just dev`, `just site-assemble`) | no `performance.html`, seven links | screenshot of the page with a score table (wide and narrow), eight links, manifest `"performance": true` |
| No run | none | same build without `out/reports/perf/kpi.json`: "No performance run in these reports.", `false` |
| Page rules | none | `perfPage.test.ts` on writer output: order, over maximum, refusals, escaping |
| Wiring | existing tests pass without `perf` | Python tests: `report`/`pages` needs and flag, the copy step run on prepared folders (both log lines), run selection |
| Requirements | none | `just requirements-update`, `just requirements-lint` |
| Real CI | `report` log has no perf line | heavy run on the branch (`gh workflow run ci.yml --ref <branch> -f heavy=true`): log `perf stage: report of the perf job`, `studio-reports-attempt-<n>` holds `perf/kpi.json`, the site artifact holds `performance.html`, `just site-run <repo> <sha>` selects that run |

Take the screenshot's `kpi.json` from the `e2e-perf-attempt-<n>` artifact of that heavy run (the calibration runs predate the maximums, so theirs are likely `null`; not checked). Gate: `just preflight` (static and security stages only on Windows).

Cannot be shown before a release: `pages` taking the calling run's reports, and the published page.
