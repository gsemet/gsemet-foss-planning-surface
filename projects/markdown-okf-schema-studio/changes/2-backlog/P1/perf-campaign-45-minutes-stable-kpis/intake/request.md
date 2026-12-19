# The performance campaign fits in 45 minutes and reports stable, impactful KPIs

Owner's words (2026-12-19): "Tu mettras une CR en P1 aussi pour donner un budget maximum de 45 minutes pour les tests de performance, qui doivent se concentrer uniquement sur les cas les plus révélateurs, qui permettent de sortir des KPI stables et impactants."

## Target
- The performance campaign (`just perf-campaign`, with `just perf-kpi`) takes 45 minutes at most, end to end, on the owner's Windows machine.
- It keeps only the most revealing cases: the ones whose figures move when a real user-visible behaviour changes, and whose figures are stable from one run to the next.
- Its output is a short list of KPIs, each stable (a repeat run lands within a stated margin) and impactful (a user feels the difference).

## Facts known today (to be measured again by the grill, not trusted)
- The 2026-12-19 and 2026-12-20 campaigns each took about 1 h 30 to 3 h. Per launch about 4 to 5 minutes of measure, with many launches (500 kB and 2 MB, variants diagrams / nesting / comments / editing, 3 launches pooled each), plus a wait for the machine load to drop under 20 % before each launch (waits of 1 to 21 minutes were seen; a launch starts anyway after 30 minutes, above the threshold), plus an 11-minute memory run, plus `just perf-kpi`.
- Several launches began above 20 % load, so some figures are noisy. The campaign never says how large the noise is.
- Source of the method: `docs/performance/2026-12-11-performance-analysis.md`, `2026-12-19-performance-analysis.md`, `test/probe/perfComplexDocument.ts`, `test/integration/perfCampaignReport.ts`, `test/integration/perfCampaign.ts` (the load wait is near lines 153-159).

## What the grill must establish, with measures
- For each case of the campaign: its time per launch, how much its figure moves between launches and between campaigns (spread, p95 against median), and whether a real change in the product ever moved it (CR-600, CR-648, CR-649 changed figures: which cases showed it).
- Which cases are redundant (same code path, same answer) and which user journeys no case covers yet (the thread journey was not measured until CR-648).
- How to keep the machine quiet enough: shorter waits, a quiet-machine check up front, fewer launches with a better statistic (for example a fixed number of rounds inside one launch), a load threshold that fits the machine.
- The list of KPIs to keep, each with its limit (see the CI maximums of `just ci-perf`), and the cases dropped, with the reason for each.

## Constraints
- A dropped case is a decision listed for the owner; nothing is removed silently.
- Figures stay measured and say "one run" when they are. A KPI called stable needs at least two campaigns' evidence.
- Real VS Code windows, proven on Windows only. The CI performance job (`just ci-perf`, `enforce` in CI) keeps its meaning; any change of its limits is an owner decision.
- Overlaps with the P1 item `perf-findings-after-campaign-2026-12-19` (older findings; the grill merges or closes it) and with `normal-cr-in-40-minutes-to-green-ci` (cycle speed; this one is only about the performance campaign).

## Out of scope
- Making the product faster; the 1.18.0 release.
