## Summary

CI measures how long the preview takes to react to a selection and to a new comment, and compares each time with a maximum, but those figures only live in the CI logs and artifacts. The published project site now has a "Performance" page with the scores of the heavy CI run the site was built from.

## Deliverables

A new `performance.html` page, linked from the header of every site page between "Videos" and "Requirements". Per measured KPI (key performance indicator, here one timed user action) it shows the median time, the maximum, their ratio (1 or less meets the maximum) and whether it is met.

```mermaid
flowchart LR
  perf["CI job perf<br/>kpi.json"] --> report["CI job report<br/>merged reports"]
  report --> build["site build<br/>perfPage.ts"]
  build --> page["performance.html"]
  perf -. "must be green to reuse<br/>the run's reports" .-> pages["Pages deploy"]
```

## Changes

- The `report` job downloads the artifact of the `perf` job, and `just ci-report` copies only its `perf/` folder into the merged reports. A red or missing `perf` does not fail `report`.
- The Pages deploy reuses the reports of a run only when its `perf` job succeeded too and its artifact is still there (`scripts/select_e2e_run.py`, `ci.yml`).
- The site build writes the page from `perf/kpi.json` (`test/site/perfPage.ts`). Without that file the page says there is no performance run; a file it cannot read fails the build and names the reason.
- Requirements, CI guideline, contributing guide, glossary and changelog follow.

## Impacts

Site readers see the new page and one more header link. The page shows the latest run only, with no history. A run made before the `perf` job is no longer reused by the Pages deploy: the test suite runs instead, and that site has no scores. The published site also carries the whole performance report folder, launch files included, under `reports/perf/`, since the build copies all merged reports. For the same reason `just site-from-run`, and the selection of a run by its id, now refuse a run that has no `perf` report artifact.

Screenshots: to be added.

## Blast radius

Grade: 3

It changes the CI report job and the condition under which the Pages deploy reuses a run's reports. A plain revert restores the previous behaviour; the release-time reuse path can only be observed at a release.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
  - `SwRS-MDOKFSTUDIO-CORE-100` (new): `test/site/perfPage.ts`, `test/site/buildSite.ts`; tests `test/site/perfPage.test.ts`, `test/site/videoGalleryPage.test.ts`
  - `SwRS-MDOKFSTUDIO-CORE-076` (changed): `scripts/select_e2e_run.py`, `.github/workflows/ci.yml`, `justfile`; tests `test/build/test_select_e2e_run.py`, `test/build/test_perf_reports.py`, `test/build/test_perf_workflows.py`, `test/build/test_workflows.py`
  - `SwRS-MDOKFSTUDIO-CORE-086` (changed): `test/site/siteHeader.ts`; tests `test/site/siteTheme.test.ts`, `test/site/siteLinks.test.ts`, `test/site/requirementsViewer/write.test.ts`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates:
- [ ] Review
- [ ] CI green

## Known gaps

- A KPI that has no maximum yet makes the site build fail instead of showing the time alone; every KPI measured today has a maximum.
- The published page and the reuse of a release run's reports can only be observed at the next release.

## Human decisions

- Each score is shown as the median time in milliseconds with its ratio to the maximum.
- The page shows the latest run only, with no history.

## Autonomous decisions

- The page also refuses a report whose header fields (commit, run id, date, machine, launch count) or a KPI's title and requirement have the wrong type, so that a broken file never renders as a half-empty page.
- A KPI listed twice in the report is refused too, so that one of the two entries is never dropped silently.
- Median and maximum times are shown with at most two decimals, to keep the table readable.
- The selection of older runs that used the integration job names from before their split is kept in the code, but such a run now also needs a green `perf` job and its artifact, like any other run.
- The CI guideline's re-run recovery step now names `perf` among the failures that re-run the report job, a step the change's plan had meant to leave alone, because the old text had become incomplete.
- A KPI without a maximum stays refused by the page, as planned (see Known gaps).

## Internal references

CR-519 perf-kpi-pages.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
