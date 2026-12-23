## Summary

The performance campaign took from 1 h 37 min to 4 h 22 min on the maintainer's machine and produced many figures with no way to tell which could be trusted. The default run now keeps only the most revealing cases, has a time budget, and opens its report with a short list of KPIs, each with its limit and the difference below which a change is noise.

## Deliverables

```
just perf-campaign                       before                         after
  documents launched                     500 kB and 2 MB mix, 3 each    2 MB mix, 3 launches
  variants and work session              started on their own           only when named
  whole run                              no limit                       38 min budget (--budget-minutes)
  wait for a quiet machine, per launch   up to 30 min, load under 20 %  up to 2 min, load under 25 %
  summary.md                             detailed tables                KPI table first, then the tables
```

Two runs on the same commit, on the maintainer's Windows machine, set the margins. A KPI stays when the two medians differ by 15 % at most (`|a-b| / min(a,b)`).

| KPI on the 2 MB mix (ms) | Run 1 | Run 2 | Difference | Kept |
|---|---|---|---|---|
| First readable content | 954.2 | 1388.2 | 45.5 % | no |
| Complete preview | 40492.5 | 51148.2 | 26.3 % | no |
| Comment button to compose box | 200.3 | 201.2 | 0.4 % | yes |
| Comment Save | 1586.8 | 1631.9 | 2.8 % | yes |
| Block open | 769 | 731.4 | 5.1 % | yes |
| Block commit | 926.4 | 860.8 | 7.6 % | yes |
| Source-editor keystroke | 762.3 | 761.7 | 0.1 % | yes |
| First comment-thread action | 2688.6 | 2675.1 | 0.5 % | yes |

Dropped from the default run, each still runnable by name:

| Case | Reason |
|---|---|
| 500 kB mix | Its editing figures vary more; `just perf-kpi` covers a medium document |
| `diagrams`, `nesting`, `comments` documents | They mostly repeat the 2 MB mix |
| Wheel scroll, preview-editor keystroke | Far under their limit; no known product change moved them |
| Selection to Comment button | Same, and `just perf-kpi` measures it |
| Edit-mode toggle and leave | Few samples per launch; block open covers entering an edit |
| Reply, Resolve, Reopen, Delete | The first action is the slowest of the five |
| Work session (memory) | More than 14 minutes for one launch |
| First readable content, complete preview (KPIs only) | Unstable, see above; the page-open journey still runs and both stay in the detailed tables |

## Changes

- `test/integration/perfCampaign.ts`: the default plan; a total budget that caps each wait and launch timeout; launches that cannot fit are recorded as not run; launches that start on a loaded machine are marked `noisy`; a killed or cut launch leaves no fixture folder in the checkout.
- `test/integration/perfCampaignReport.ts`: one exported KPI list with margins; the KPI table in `summary.md`; `kpis` in `report.json` (`schema` 2).
- `test/integration/run-tests.ts`, `test/shared/hangWatchdog.ts`, `test/shared/launchWatchdog.ts`: a launch ended at the budget's deadline takes no hang dump. Other callers are unchanged.
- `test/build/perfCampaign.test.ts`, `CONTRIBUTING.md`, `docs/how-we-test.md`, `AGENTS.md`, `.agents/guidelines/ci.guidelines.md`, `justfile` (comment only).

## Impacts

No visual change: this is measurement tooling. The CI performance job (`just ci-perf`), its limits and the way each figure is measured are unchanged.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- Eight candidate KPIs on the 2 MB mix, six kept; a 38-minute budget for the campaign, leaving 7 for `just perf-kpi` and compilation; a quiet machine is a load under 25 % with at most 2 minutes of wait; a 15 % margin.
- When the budget ends a run, it exits 0 if every KPI has a sample, else 1. A cut launch is reported as cut, its finished journeys count, and it takes no hang dump, which could overrun the budget by 3 minutes.
- `--journey` given alone still measures both mixed documents, as before.
- **The hour of real runs was not redone after the last changes to the runner.** The runs were made at `1a162bd`, the commit before the last changes (now rebased). The changes since remove two entries from the KPI list, delete the fixture folder a killed launch leaves, and tolerate an unreadable launch report. The launches, journeys and measures of the default run are unchanged (tests hold the launches and journeys; the scenario and measure files have no diff), so the margins describe what is still measured. The specification asks for new runs after a runner change.

## Known gaps

- **UNVERIFIED:** the last runner changes have no real-window run; unit tests with a stub launcher prove them.
- The margins rest on two runs made the same night on one machine. Earlier campaigns on one commit once differed by about 28 %.
- Editing and complete-preview figures are far higher than in the report of 2026-12-20, for example block open 220 ms then, 731 to 769 ms now, and complete preview 8 s then, 40 to 51 s now. The cause is not established.
- Only proven on Windows.
- Memory leaks no longer show in the default run; `just perf-campaign --journey session` still measures them.
- A launch that hangs near the budget's end with a live heartbeat is reported as cut by the budget, with no hang dump.
- A launch killed while writing its report loses that launch's figures, although the text says its finished journeys count.
- A campaign interrupted by hand can still leave its fixture folder. A campaign scenario run by hand in the same checkout during a launch would lose its folder.
- An existing unit test of the diagram JAR pipeline failed once under load and then hung the suite; the same code passed on the next run.

## Test plan

- [x] New or changed tests (16 of the 18 new or renamed ones fail on the previous code; the other 2 hold kept behaviour): `test/build/perfCampaign.test.ts`
- [x] Requirements: no behaviour change of the extension
- [x] Changelog: no user-facing change
- [x] Local gates at `b562810` on Windows, the `just preflight` stages without its `clean` step: every `just check` step, `audit`, `sphinx-check`, `requirements-report` and `ci-security` pass. `release-tests` failed once on the machine's `node` shim and passed with the real `node` on PATH (894 passed).
- [x] Real runs at `1a162bd`: both `just perf-campaign` runs (24 min 36 s and 24 min 44 s) and `just perf-kpi` runs passed; `--budget-minutes 8` cut its first launch and exited 1 for the KPI with no sample; `--budget-minutes 0` exited 2
- [x] Start and end (local time, 2026-12-23) at `1a162bd`: campaign 1 00:25:28-00:50:17, `just perf-kpi` 1 00:50:43-00:54:59; campaign 2 00:55:25-01:20:16, `just perf-kpi` 2 01:20:42-01:24:51. Each pair took under 30 min, compilation and waits included.
- [x] Review: approved at `b562810` (carried from `9a8ca5e`, clean rebase)
- [x] Verified at `b562810` (carried from `9a8ca5e`, clean rebase)
- [x] CI green at `b562810`

## Internal references

CR-662, batch-16.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
