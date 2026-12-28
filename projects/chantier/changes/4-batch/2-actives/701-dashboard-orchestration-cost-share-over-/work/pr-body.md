## Summary

Chantier Web gave the share of the spend that goes to orchestration for one batch and its change since the previous one, but nothing showed how it moves over time. The Dashboard's Spending tab now draws it, one point per closed batch.

## Deliverables

- A tile "Orchestration share of the spend", between "Spend per batch" and the ranking: a line with one point per closed batch, and a headline over the chosen range, weighted by cost. It reads the Foreman plus the CR Drivers, as recorded when the batch was closed.
- A batch with no recorded share cuts the line and reads "no figure"; a share that may be higher reads "at least".
- On "All projects", a batch number held by several projects is pooled, weighted by cost.

## Blast radius

One Dashboard tile, one new key in the `dashboard.get` answer and an optional floor marker in the shared line chart. Nothing new is written; a plain revert restores the previous behaviour.

Grade: 1

## Autonomous decisions

- The tile's place, words and colour were proposed by the specification; no new token, component or style rule.

## Known gaps

- Batches closed before the share was recorded have no point.

<details>
<summary>Details</summary>

## Changes

- `board/dashboard_spend.py`: `spending.orchestration` (`values`, `floors`, `covered`, `pct`, `floor`); pooled figures are the cost-weighted mean of the recorded whole percentages, rounded half up.
- `clients/web/js/views/dashboard-spend.js`: the tile. `clients/web/js/ui/chart.js`: an optional `floors` part of a chart's spec, used only in a point's reading. English and French words.
- `clients/web/DESIGN.md` and `docs/chantier-web.md`.

## Human decisions

- One point per batch, on the Dashboard; the share is the Foreman plus the CR Drivers, computed by the CLI; the Chief of Staff is not counted.
- The headline is the share over the whole range, weighted by cost.
- The short start is accepted: older records do not hold what tells the CR Drivers from the other agents.

## Impacts

The Spending tab has one more tile. The other charts read as before.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates at `c4cce63`: CI of the PR is the pre-push gate; the local long gate `scenario` is pending
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [x] Review: approved at `c4cce63` (carried from `2abebe7`)
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-701, batch-38.
