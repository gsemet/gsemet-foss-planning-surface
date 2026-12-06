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

Each score, as printed in the job log (`out/reports/perf/kpi.md` holds the same figures as a table):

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
- The perf launches write their reports under `out/reports/perf/` (and the scenario's raw report
  under `out/reports/probe/`), so they leave the integration, acceptance and visual reports alone
  (`--perf-only --launch <k>`, `STUDIO_PERF_LAUNCH`).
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

Calibration of the maximums, three runs of the `perf` job on the CI runner (`ubuntu-latest`, virtual
screen), each a median over three window launches:

| Path | Run medians (ms) | Pooled median | Maximum | Margin | Headroom over slowest run |
| --- | --- | --- | --- | --- | --- |
| Text selection | 17.9, 17.25, 17.75 | 17.65 ms | 40 ms | 2.27 | 2.23 |
| Comment creation | 549.6, 868.7, 448.1 | 584.5 ms | 1170 ms | 2.00 | 1.35 |

Runs 47680158592 (AMD EPYC 9V74), 47680166332 (AMD EPYC 7763), 47680174332 (AMD EPYC 9V45). The
job took 5 to 6 minutes, so its timeouts are 13 minutes (job) and 11 (step).

- [x] New or changed tests (they fail on the previous code): KPI scoring and calibration, the
      campaign script, the perf launch arguments and report paths, the workflow and justfile tests
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: No user-facing change
- [x] Local gates: `just preflight` passed at e0349df (static and security stages on Windows)
- [x] Review: approved at e0349df (last round, one requirement line); earlier rounds and the
      rebase conflict resolutions approved
- [x] CI green: pull request checks at e0349df (static, static-windows, security, viewer-graph,
      four visual parts, report, checks)
- [x] Full heavy run at e0349df (run 47699635701): `perf`, integration, acceptance and stress
      green; `perf` ratios 0.44 (selection, 17.5 ms of 40) and 0.39 (creation, 461.7 ms of 1170);
      its artifact holds no integration manifest

## Autonomous decisions

- `perf` has no `continue-on-error`, unlike `stress`: a median over its maximum shows as a red job
  on the push that causes it.
- Job and step timeouts are 13 and 11 minutes, about twice the calibration durations.

## Known gaps

- The real-window stages (`ci-perf`, and `just preflight`'s comparison on Linux and macOS) cannot
  run on the Windows development machine: CI runs `ci-perf`, while the preflight comparison is
  proved by stub-based tests only. No real run has exceeded a maximum; the unit tests prove that
  failure path.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
