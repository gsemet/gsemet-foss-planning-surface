## Summary

Performance of the preview on a large document was measured once, by hand, with no limit. Nothing
stopped a regression from reaching a release. This PR adds a heavy CI job, `perf`, that measures two
paths on the large generated document of issue #547 in a real VS Code window (text selection and
comment creation), scores each as a median time and its ratio to a maximum, and turns the job red
when a median is over its maximum. A red `perf` on a version change stops the release tag.

## Deliverables

The campaign makes three window launches, pools their samples and scores them:

```mermaid
flowchart LR
  J[just ci-perf] --> L1[launch 1]
  J --> L2[launch 2]
  J --> L3[launch 3]
  L1 --> R[runs/run-k.json]
  L2 --> R
  L3 --> R
  R --> C[perfKpiCampaign]
  K[PERF_KPIS maximums] --> C
  C --> O[perf/kpi.json and kpi.md]
  C --> V{--enforce}
  V -->|over a maximum| F[exit 1: job red]
  V -->|compare mode| P[exit 0]
```

Each score, as printed and written to `out/reports/perf/kpi.md`:

```
comment-selection: median <m> ms, maximum <M> ms, ratio <r> (met) [42 samples]
comment-create: median <m> ms, maximum <M> ms, ratio <r> (met) [27 samples]
```

## Changes

- `test/shared/perfKpi.ts`: the two KPIs, `scoreKpi` (median, ratio, met) and `calibrateKpi`.
- `test/integration/perfKpiCampaign.ts`: scores the three launches, writes `kpi.json` and `kpi.md`
  before any verdict, `--enforce` for CI, `calibrate` to propose a maximum from several runs.
- `just ci-perf [enforce|compare]`: three launches, then the campaign. `just preflight` runs it in
  `compare` mode on Linux and macOS and never fails on a maximum.
- The perf launches write under `out/reports/perf/` only, so they leave the integration, acceptance
  and visual reports alone (`--perf-only --launch <k>`, `STUDIO_PERF_LAUNCH`).
- CI: new heavy job `perf` (every push to `main`, heavy dispatch, never a pull request), added to
  `tag-release`'s gates, not to `checks`. The one-off `perf-547` job, its input and `ci-perf-547` are
  replaced.
- Requirements: a new SwRS with the maximum of each path; the heavy-job SwRS names `perf`.
- Docs: CI guidelines, contributing guide, the testing page and its diagram, glossary.

## Impacts

No change for users of the extension. For maintainers: a new heavy job and a new gate on a version
change; its scores are in the job's artifact (`perf/kpi.json`, `perf/kpi.md`).

## Blast radius

Grade: 3. CI and release gating change: a wrong maximum or a noisy runner turns `perf` red and blocks
a release tag. Roll back with a revert; a red `perf` on a version push is recovered by "Re-run failed
jobs", and a maximum is recalibrated by the procedure in the contributing guide.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: No user-facing change
- [ ] Local gates: pending
- [ ] Review
- [ ] CI green

## Known gaps

- Maximums are not yet calibrated: they are `null` until the calibration runs on the CI runner.
- Real-window `ci-perf` and `just preflight` cannot run on the Windows development machine; the
  stub-based tests and CI prove them.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
