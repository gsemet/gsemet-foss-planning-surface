# CR-629 investigation

Paths under `skills/chantier/scripts/cli/src/chantier/` (CLI) unless noted. Nothing run; read only.

## Files and entry points

1. Role data: `skills/chantier/roles.yaml` (header comment line 14 lists optional fields; `study_pr: true` at ~167, ~204 is the pattern), `roles_data.py` (`OPTIONAL` line 34, `Role` ~71, `_flag(where, raw, "study_pr")` ~157; copy it for `orchestration`, plus the `kind: driver` check), `scripts/roles_check.py`.
2. Shared Driver-role mapping: `commands/context_size.py:_unit` (line 60) returns `(role, record)`. Move the role part to one function (e.g. in `core/`, next to `BatchRecord`) read by `context_size._unit` and the cost code. For the cost code, apply it to every agent id in `breakdown._cr_agents` (reads `agent` events, so replaced Drivers keep their unit). Note `_cr_agents` maps QA agents to the QA order's CR folder and skips `stack`; the new role lookup must be built from the record (`d.crs`, `d.stack_agent`, `d.orders`) plus those events, not from `_cr_agents`' values.
3. Shares: new module in `commands/cost/` (e.g. `shares.py`), called by `receipt.py` (`cost_receipt`, `_unsteered`, `unread_receipt` gain `shares`). `cost_receipt` has `rows`, `d`, `chief` but no `repo`: the agent-to-role map needs the events, so either pass it in (`close_cost.py:101` and `board/costs.py:compute` both call it, with a `repo`) or compute the Driver ids first and pass a set. `breakdown.orchestration()` (line ~338) and `command.cost()` (line ~148, `orchestration(d, rows, shares, un)`) must read the receipt's `shares`; `cost()` does not build a receipt today, so it needs `cost_receipt(...)` (or the shares function) with `chief_read` once (it already calls `chief_line(repo, d)`, which calls `chief_read` internally: pass `read=` to avoid reading twice).
4. Orchestration numerator: rows with `cost_kind(r) == "Foreman"` (includes `own` rows, S5) plus own rows of agents whose role is `orchestration`, excluding their workers. In `cost_kind`, a Driver is `"parent" in r and not r["parent"]`, which is the thing to replace by an id match. Floor causes: `t3rows.UNTIED` rows with spend; `cost_groups(..., "cr")` already marks `may hold all of it` on a started CR with no row (lines 79-85), reuse that test. Copilot: rows have no `parent` key, keep `not measured (no parent link on this host)`.
5. Chief share: `commands/cost/chief.py` `chief_outside` (line 278) returns grill + steering; `steering None` counts as zero. The T3 missed parts: `_t3_chief` (line 231) adds `found[...][2]` to `whole_un` only; keep them apart on `_Chief` (new field) and carry them out through `chief_outside` or the shares function.
6. Closed record: `commands/close_archive.py` keeps the whole receipt (`cost_receipt`, line 206): nothing to change but a test. Live: `board/costs.py:compute` passes the receipt, so it carries `shares` for free.
7. Trend: `board/dashboard_records.py` gets `shares_of(rec)`; the trend function goes beside it or in a new `board/cost_shares.py`. Previous record = `closed_records(history)` with the highest `number_of` below the shown one. The older-record Chief share reads `cost_receipt.outside` and `cost_usd` (see `dashboard_spend.py:154`, `_outside_of`, line ~154 there). The payload route: `board/api/ops.py` `costs.get` -> `reads.costs_data`; `clients/web/js/model/live.js:withLive` overlays `live.receipt` as `batch.cost_receipt`, so the trend must be placed where the Costs page and Home get both (the board state's `batch` and history; a trend on the receipt object would be lost on live overlay unless added to `live` too). Smallest: compute the trend in the server for the shown batch and attach it as a sibling of `shares` in `live` and in the state's batch/history entries.
8. Web: `clients/web/js/views/costs-receipt.js`, `js/model/receipt.js` (`'pending'` state, line ~48), `css/views/costs-receipt.css`, `js/views/costs.js` (`figures`, line 78: add two `kpi` tiles before the amount tiles), `js/views/home-batch.js` (line 63 `mini` row, add two cells next to `Spent`), `js/i18n/en-costs.js`, `fr-costs.js` and the Home words files, `DESIGN.md` (read first, update if a tone is added). `costs-image.js` copies the receipt node, so no code.
9. Old wording to update (grep `Orchestration (steering`): `skills/chantier/references/status-layout.md` (line 78 + the Copilot paragraph), `docs/costs.md`, `scenario/run_scenario.py` (~5590), `tests/test_cost_reading.py` (105, 287), `tests/test_cost_copilot.py` (121). `evals/results/*.md` quote it too: historical, leave.

## Smallest change
The spec's sections 1-8 are already the minimum. One computation (`shares`) feeds text, receipt, record and board.

## Risks
- `cost()` text and the receipt must give identical figures: build both from one function; today the text line is derived from the printed line shares (`apportion`), the new one from dollars, so a figure may move by a point against old tests (update asserts, no stale value elsewhere: search `% of the batch's spend`).
- T3 rows: confirm in `t3rows.TaskWalk.read` that a Driver row's `agent` id equals the id `agents set` recorded in `d.crs[].agent`; if the id forms differ, the match fails silently and the share undercounts. The Coder must verify this on a test with real-shaped rows, not only a synthetic one.
- Direct batch: steering row is `agent == "main"` with type `chief-of-staff`, counted in orchestration; `outside.steering None` is zero, not unknown.
- `_unsteered` / `unread_receipt` must carry `shares` (both `pct: null`, with their cause) or the web client sees a missing key on those; the client should treat a missing `shares` (older record) as nothing to show.
- Receipt JSON is stored in closed records: older ones have no `shares`; every JS read must tolerate that.
- `roles.yaml` has two hosts' agent files that must stay identical (`agents/` and `com.github.copilot/agents/`): untouched here.
- Test budget: `just test` must stay within +30 s; parametrize.

## Questions for the user
None.

## Evidence plan
- Kind: CLI output + board UI + data.
- Before/after: `chantier cost` text on prepared batches (one per host plus direct) via the new/updated tests; `batch-NN.json` holds `cost_receipt.shares` (test); trend cases (test, items 8).
- UI: screenshots before and after of the receipt, the Costs page top and the Home, by `.agents/guidelines/screenshots.guidelines.md` (the technique and PR placement are in that file; no username or home folder in the image, floor 8).
- Cannot be shown: a real T3 Code batch's shares and a real trend (batch-34 is a floor, so no trend in batch-35; first trend in batch-36); Copilot stays not measured.
