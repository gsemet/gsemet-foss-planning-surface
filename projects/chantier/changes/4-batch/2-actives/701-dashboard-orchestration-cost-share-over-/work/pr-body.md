## Summary

Chantier Web gave the share of the spend that goes to orchestration for one batch and its change since the previous one, but nothing showed how it moves over time. The Dashboard's Spending tab now draws it, one point per closed batch.

## Deliverables

- A tile "Orchestration share of the spend", between "Spend per batch" and the ranking: a line with one point per closed batch, and a headline over the chosen range, weighted by cost. It reads the Foreman plus the CR Drivers, as recorded when the batch was closed.
- A batch with no recorded share cuts the line and reads "no figure"; a share that may be higher reads "at least".
- On "All projects", a batch number held by several projects is pooled, weighted by cost.

Screenshots (made-up shares in a temporary copy of the demo):

**Spending tab, laptop**: before at `e716089`, then after at `c4cce63`.

![before, Spending tab, laptop](https://github.com/user-attachments/assets/629e7c87-0956-4ebb-8924-8ebfaf32c503)

![after, Spending tab, laptop](https://github.com/user-attachments/assets/7582c6ba-f2a5-4560-ba72-c60af09d0de0)

**Spending tab, phone**: before at `e716089`, then after at `c4cce63`.

![before, Spending tab, phone](https://github.com/user-attachments/assets/9911f4dc-f4eb-4515-b0a1-918656f4c838)

![after, Spending tab, phone](https://github.com/user-attachments/assets/ec462346-d83e-41bd-bfdc-abb79e35339b)

**All projects, laptop**: before at `e716089`, then after at `c4cce63`.

![before, All projects, laptop](https://github.com/user-attachments/assets/f4734d9c-c289-4120-a927-9b9917efea2a)

![after, All projects, laptop](https://github.com/user-attachments/assets/57acce50-e620-4bcd-bbb4-52c9bd7e5993)

**All projects, phone**: before at `e716089`, then after at `c4cce63`.

![before, All projects, phone](https://github.com/user-attachments/assets/43893fda-eebe-4585-abc8-01bdea3d830b)

![after, All projects, phone](https://github.com/user-attachments/assets/6153f26e-f3b4-41ef-ac13-a94d416863a4)

## Blast radius

One Dashboard tile, one new key in the `dashboard.get` answer and an optional floor marker in the shared line chart. Nothing new is written; a plain revert restores the previous behaviour.

Grade: 1

## Autonomous decisions

- The tile's place, words and colour were proposed by the specification; no new token, component or style rule.

## Known gaps

- Batches closed before the share was recorded have no point.
- **UNVERIFIED:** the local Windows `scenario` run has not passed on this change, and failed twice on time limits on a loaded machine. Before the last rebase three scenarios were killed; at `c4cce63` only `stack` was. The `scenario` job of CI passed at `c4cce63`; the Windows run is owed by the change stacked on top of this one.

<details>
<summary>Details</summary>

## Changes

- `board/dashboard_spend.py`: `spending.orchestration` (`values`, `floors`, `covered`, `pct`, `floor`); pooled figures are the cost-weighted mean of the recorded whole percentages, rounded half up.
- `clients/web/js/views/dashboard-spend.js`: the tile. `clients/web/js/ui/chart.js`: an optional `floors` part of a chart's spec, used only in a point's reading. English and French words.
- `clients/web/DESIGN.md` and `docs/chantier-web.md`.

## Human decisions

- One point per batch, on the Dashboard; the share is the Foreman plus the CR Drivers, computed by the CLI; the Chief of Staff is not counted (in a batch steered directly, the steering done inside the batch counts, as the recorded share does).
- The headline is the share over the whole range, weighted by cost.
- The short start is accepted: older records do not hold what tells the CR Drivers from the other agents.

## Impacts

The Spending tab has one more tile. The other charts read as before.

## Test plan

- [x] New or changed tests, checked at `c4cce63`: the new ones fail on the previous code, except the guard that the other charts read as before
- [ ] Local gates at `c4cce63`: CI of the PR is the pre-push gate; the local `scenario` run failed on time limits (see Known gaps)
- [x] Evidence: before at `e716089`, after at `c4cce63`
- [x] Review: approved at `c4cce63` (carried from `2abebe7`)
- [x] Verified at `c4cce63`
- [x] CI green at `c4cce63`

</details>

## Internal references

CR-701, batch-38.
