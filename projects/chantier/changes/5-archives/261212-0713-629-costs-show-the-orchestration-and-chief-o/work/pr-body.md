## Summary

The batch's cost now shows two shares wherever it is read: what orchestration costs (the steering session and the CR, release and stack Drivers) and what the Chief of Staff costs, each as a percentage of the batch's spend, with its trend in points since the previous closed batch. A rising share is red, a falling one green. Before, the receipt showed amounts only, the Home showed nothing, and `chantier cost` printed `not measured` for orchestration on T3 Code.

## Deliverables

- One computation of both shares in the CLI (`commands/cost/shares.py`), read by the `cost` text, the receipt (new `shares` key, kept in the closed record) and the board. Floors read `at least N %` with their cause; a share with no figure to give reads `not measured`, never `0 %`.
- Which Driver roles count as orchestration is role data (`orchestration: true` in `roles.yaml` on the CR, release and stack drivers), and the agent-to-role mapping is one shared function used by `context_size` and the cost code.
- The trend against the previous closed batch (`board/cost_trend.py`), shown in the receipt, the top of the Costs page and the Home (not the Batch page); a paused batch with no receipt yet shows a dash and `not computed yet`.
- English and French words, DESIGN.md section, docs updated.
- No screenshot: the first trend can only show once a closed batch has measured shares, which no existing batch has.

## Blast radius

Grade: 2. Cost code shared by `cost`, `close` and the board, plus roles data; a revert restores the previous behaviour, closed records keep the extra `shares` key harmlessly.

## Autonomous decisions

- A T3 Driver row is matched to the record by the agent id `agents set` recorded.
- The Home mini grid has three columns for its six cells.

## Known gaps

- No screenshots: see Deliverables.
- The web trend reads `▲ 2 pts since <batch>` and `= same as <batch>`, without the sign and the `= since` wording the design asked for; the arrow carries the direction.

<details>
<summary>Details</summary>

## Changes

Roles data and loader, shared role mapping, shares computation, receipt and `cost` text, trend, web client model, views and styles, tests.

## Human decisions

Orchestration is the steering session and the CR, release and stack Drivers; QA and study drivers are out. The Chief of Staff's share is its two lines outside the budget. Trend in points since the previous closed batch; no trend where a share is not measured.

## Impacts

Users see the two shares and trends on the receipt, the Costs page and the Home; the old orchestration ratio line is gone from `cost`.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `9e78f69`: `just check-changed origin/main` pass, `just roles` pass, long gate `just scenario` pass
- [x] Evidence: after at `9e78f69` (render tests under Node; no screenshot)
- [x] Review: approved at `a22c3c4` and `9e78f69`
- [x] Verified at `9e78f69`
- [x] CI green at `9e78f69` (ubuntu and windows `just check`, both `eval-dry-run`, `just scenario`; macOS still running)

</details>

## Internal references

CR-629, batch-35.
