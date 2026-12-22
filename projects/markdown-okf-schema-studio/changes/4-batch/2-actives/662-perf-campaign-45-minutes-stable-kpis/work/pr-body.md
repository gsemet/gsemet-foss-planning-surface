## Summary

The performance campaign took from 1 h 37 min to 4 h 22 min on the maintainer's machine and produced many figures with no way to tell which could be trusted. The default run now keeps only the most revealing cases, has a time budget, and opens its report with a short list of KPIs, each with its limit and the difference below which a change is noise.

## Deliverables

```
just perf-campaign                                   before                         after
  documents launched                                 500 kB and 2 MB mix, 3 each    2 MB mix, 3 launches
  variants and work session                          started on their own           only when named
  whole run                                          no limit                       38 min (--budget-minutes)
  wait for a quiet machine, per launch               up to 30 min, load under 20 %  up to 2 min, load under 25 %
  summary.md                                         detailed tables                KPI table first, then the tables
```

Every dropped case still runs by name (`--document`, `--journey`, `--journey session` included); the table of dropped cases and their reasons is in `CONTRIBUTING.md`, "Performance campaign".

## Changes

- `test/integration/perfCampaign.ts`: the default plan comes from the KPI list; a total budget caps each wait and launch timeout; a launch that cannot fit is recorded as not run; launches that start on a loaded machine are marked `noisy`.
- `test/integration/perfCampaignReport.ts`: one exported KPI list; the KPI table in `summary.md`; `kpis` in `report.json` (`schema` 2).
- `test/build/perfCampaign.test.ts`, `CONTRIBUTING.md`, `docs/how-we-test.md`, `AGENTS.md`, `justfile` (comment only).

## Impacts

No visual change: this is measurement tooling. The CI performance job (`just ci-perf`) and its limits are unchanged, and so is the way each figure is measured.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- KPIs: eight figures, all on the 2 MB mix document; time budget 38 minutes for the campaign, leaving 7 for `just perf-kpi` and compilation; a quiet machine is a load under 25 % with at most 2 minutes of wait; two campaign medians may differ by 15 % at most, computed as |a-b| / min(a,b).
- When the budget ends a run, it exits 0 if every KPI has at least one launch, else 1.
- `--journey` given alone still measures both mixed documents, as before.
- A launch cut by the capped timeout counts as a failure.

## Known gaps

- **UNVERIFIED:** the repeat margins. The two campaigns that set them on the maintainer's machine are not run yet, and the report says so.
- Only proven on Windows.
- Memory leaks no longer show in the default run; `just perf-campaign --journey session` still measures them.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: no behaviour change of the extension
- [ ] Changelog: no user-facing change
- [ ] Local gates:
- [ ] Review
- [ ] CI green

## Internal references

CR-662, batch-16.
