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

Site readers see the new page and one more header link. The page shows the latest run only, with no history. A run made before the `perf` job is no longer reused by the Pages deploy: the test suite runs instead, and that site has no scores.

Screenshots: to be added.

## Blast radius

Grade: 3

It changes the CI report job and the condition under which the Pages deploy reuses a run's reports. A plain revert restores the previous behaviour; the release-time reuse path can only be observed at a release.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates:
- [ ] Review
- [ ] CI green

## Known gaps

- A KPI that has no maximum yet makes the site build fail instead of showing the time alone; every KPI measured today has a maximum.
- The published page and the reuse of a release run's reports can only be observed at the next release.

## Autonomous decisions

- The page also refuses a report whose header fields (commit, run id, date, machine, launch count) have the wrong type.

## Internal references

CR-519, stacked on the performance KPI job.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
