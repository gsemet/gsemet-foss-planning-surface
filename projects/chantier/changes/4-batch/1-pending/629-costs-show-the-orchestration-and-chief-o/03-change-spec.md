# Costs: orchestration and Chief of Staff shares, with their trend

## Goal

The user (2026-12-11) wants two percentages to carry much more weight than today, wherever the
batch's cost is shown: what **orchestration** costs (the Foreman and the CR Drivers, which drive
sub-agents) and what the **Chief of Staff** costs, each as a share of the batch's spend, and
whether each share went up or down since the previous closed batch. A rising share is overhead
growing (red); a falling one, green.

Today the web board's receipt shows amounts only, the Costs page has no orchestration share, the
Home none at all, and `chantier cost` prints `Orchestration (steering + Drivers): not measured (no
parent link on this host)` on T3 Code, the host batch-35 runs on.

## Decisions (from `02-answers.md`)

1. **Orchestration** (cost-shares-Q1) = the steering session's spend (the Foreman, its own
   subagents with it, S5) and the **CR Drivers'** own spend. The QA driver and the study
   ("experiment") driver are **not** orchestration, even though they may start exploration
   sub-agents. Workers (Investigator, Coder, Inspector, Verifier, Debugger, Conflict resolver) are
   the work, not orchestration, as today.
   - cost-shares-S1: the **release driver** counts as orchestration.
   - cost-shares-S2: the **stack driver** counts as orchestration.
   - cost-shares-S3: agents **not tied to a CR** on T3 Code (their spend may hold a Driver's): when
     any of them spent money, the share reads `at least N %` (`au moins` in French), with the cause
     in its tooltip; with none, a plain `N %`. Never `not measured` when a figure can be given.
   - cost-shares-S4: in **direct mode** the Chief of Staff's steering inside the batch counts in
     orchestration, and the line then reads `steering + CR Drivers`; the Chief of Staff's own share
     is then only its lines outside the budget.
   - cost-shares-S5: the **Foreman's own sub-agents** (rows marked `own`) stay in orchestration, as
     in today's ratio; only workers are out.
   - cost-shares-S8: which Driver roles count as orchestration (CR, release and stack in; QA and
     study out) is **role data in `roles.yaml`**, not a new exception in `AGENTS.md`.
2. **The Chief of Staff's share** (cost-shares-Q2, A) = the two outside-the-budget lines together,
   `Chief of Staff, steering the batch (outside the budget)` and `Chief of Staff, grill and
   specifications with the user (outside the budget)` (`commands/cost/chief.py`, `STEER_OUT` and
   `GRILL_OUT`), over the batch's spend. It is outside the budget, so it can pass 100 %; it is
   shown as computed.
   - cost-shares-S7: it reads `at least N %` when one of its outside lines has calls not priced
     and the batch's total is fully priced.
3. **The trend** (cost-shares-Q3, A) = against the previous closed batch, in points: `+2 pts since
   batch-34`, `−3 pts since batch-34`, `= since batch-34`.
   - cost-shares-S6: when a share (this batch's or the previous one's) is a floor, the trend is
     still shown in points, marked as a floor in its tooltip.
   - cost-shares-Q5 (A, accepted): batch-34's total is a floor (one worker thread on another
     provider was not read), so both its shares are `not measured` and **no trend shows in
     batch-35**; the first trend can show in batch-36.
4. **Where** (cost-shares-Q4): the cost receipt, the top of the Costs page, and the Home. **Not**
   the Batch page.
5. **No receipt computed yet** (cost-shares-Q6, B): a paused batch whose receipt is not computed
   yet (after a board restart) shows a dash with `not computed yet`, distinct from `not measured`.
6. Settled by the Chief of Staff, not asked:
   - colours: a rising share red (`--bad-ink`), a falling one green (`--ok-ink`), an unchanged one
     muted;
   - with no previous closed batch, or a share (this batch's or the previous one's) that is not
     measured, **no trend** is shown;
   - a share not measured says `not measured` (with its cause where there is room, else in the
     tooltip), never `0 %`;
   - the layout (below) is the Chief of Staff's.

## What changes

### 1. The orchestration roles, as data (`skills/chantier/roles.yaml`, `roles_data.py`)

- `roles.yaml` gains an optional boolean field, `orchestration` (default `false`), set `true` on
  `cr-driver`, `release-driver` and `stack-driver`; `qa-driver` and `study-driver` keep the default.
  The file's header comment lists it among the optional fields ("orchestration (true: a Driver
  whose own spend counts in the batch's orchestration share)").
- `roles_data.py`: `OPTIONAL` gains `orchestration`, `Role` gains `orchestration: bool = False`,
  checked like `study_pr` (a boolean; only on a role of `kind: driver`, else the load refuses with
  `_bad`). `scripts/roles_check.py` (`just roles`) accepts the field.
- The cost code reads it through `load_roles`, never a list of role names of its own.

### 2. Telling each Driver's role from the record (one shared function)

The mapping from an agent id to the Driver role of its unit exists today in
`commands/context_size.py:_unit` (a CR of `kind` `release` → `release-driver`, `study` →
`study-driver`, another CR → `cr-driver`; `stack_agent` → `stack-driver`; a QA order →
`qa-driver`). It moves to one shared function, read by both `context_size.py` and the cost code,
not a second copy of the rule. For the cost code it is applied to every agent the batch's `agent`
events ever recorded on a unit (as `_cr_agents` in `commands/cost/breakdown.py` already reads
them), so a replaced Driver keeps its unit's role. A row is a Driver's by its `agent` id matched to
the record, never by its host type string and never by "has no parent".

### 3. One computation of the shares, in the CLI (`commands/cost/`)

The shares are computed once, in Python, and every reader (the `cost` text, the receipt data, the
closed record, the board) reads the same figure. No share is computed in the web client.

**The orchestration share** = (the steering rows, `cost_kind(r) == "Foreman"`, which hold the
steering session's own subagents, S5, + the own rows of the agents whose Driver role has
`orchestration: true`, not their workers) over the batch's spend.

- In a direct batch (`steering == "direct"`) the steering rows are the Chief of Staff's steering
  inside the batch (`STEERING`); they count in orchestration (S4).
- **Untied agents (S3).** On T3 Code an untied task (`t3rows.UNTIED`, the line `agents not tied to
  a CR`) is **not** counted in the numerator. When untied tasks hold any spend, the share is a
  **floor**: `at least N %`, cause `agents not tied to a CR may hold a Driver's spend` (wording the
  Coder's, no path and no id). With none, a plain `N %`. A started CR with no row of its own (which
  `breakdown.py` marks `may hold all of it`) makes the share a floor the same way.
- **This lifts T3 Code's `not measured (no parent link on this host)`**: on T3 Code a Driver's row
  carries the task id `agents set` recorded (`commands/cost/t3rows.py`, `TaskWalk.read`), so the
  record tells it apart. The share stays `not measured` only where no figure can be given:
  - on Copilot, whose rows carry no agent id tied to the record (`costs/copilot.py`; its steering
    row is not split from the grill, `UNSPLIT`), cause `no parent link on this host`, as today;
  - when calls of the batch are not priced or a part could not be read (the receipt's `unpriced`
    / `unknown`), cause `calls not priced`: the total is then itself a floor, so the ratio is
    neither a floor nor a ceiling;
  - for a batch no session steered (`_unsteered`), or an unread receipt (`close --unpriced --yes`,
    `unread_receipt`), with their causes.
- `orchestration()` in `breakdown.py` stops summing the printed line shares and reads this one
  computation.

**The Chief of Staff's share** = (grill `usd` + steering `usd`, the parts `chief_outside` returns)
over the batch's spend.

- `outside.steering` being **`None`** (`steer_outside` found the steering all inside the batch's
  spend, as in a direct batch) **counts as zero**, not as unknown.
- **Not measured** when `outside` is `None` (cause: `outside_unknown`'s), or when the batch's spend
  is unknown, not all priced, or zero.
- **A floor** (`at least N %`, S7 and S3's "never `not measured` when a figure can be given"),
  with the batch's total fully priced, when:
  - the grill or the steering part has calls not priced (its `unpriced`), cause `calls not priced`;
  - the steering part is `unknown` (`calls without a time`): it counts as zero and the share is a
    floor, cause `calls without a time`;
  - on T3 Code, a part of the Chief of Staff's threads was not read: `_t3_chief` today adds those
    missed parts to `whole_un` only, which `chief_outside` does not carry. It keeps them apart as
    well, and `chief_outside` (or the shares computation, from the same `chief_read`) carries them,
    so the share is a floor, cause `a part of the Chief of Staff's thread was not read` (wording the
    Coder's, no path and no id).
- Percentages are whole numbers, rounded half up, from the dollars (not from the rounded line
  shares).

### 4. The receipt data (`commands/cost/receipt.py`)

`cost_receipt`, `unread_receipt` and `_unsteered` gain one key, `shares`:

```json
"shares": {
  "orchestration": {"pct": 31, "floor": true, "cause": "agents not tied to a CR may hold a Driver's spend"},
  "chief": {"pct": null, "floor": false, "cause": "calls not priced"}
}
```

`pct` is an `int` or `null`; `floor` is `true` only with a number that is a floor; `cause` is
`null` for a plain number, else one line with no path and no id. `close` keeps it in the closed
record (`commands/close_archive.py` already keeps the whole receipt), and the board's live figure
carries it (`board/costs.py:compute`). No other key of the receipt changes.

### 5. The `cost` text (`commands/cost/breakdown.py`, `command.py`, `chief.py`)

- The line becomes `Orchestration (Foreman + CR Drivers): N% of the batch's spend` in a Foreman
  batch, `Orchestration (steering + CR Drivers): N% of the batch's spend` in a direct batch (S4);
  `... at least N% of the batch's spend (<cause>)` for a floor; `... not measured (<cause>)`
  otherwise.
- A new line after the Chief of Staff's lines: `Chief of Staff (outside the budget): N% of the
  batch's spend`, with the same `at least` and `not measured (<cause>)` forms.
- Both read the receipt's `shares` (one function), not a second computation.

### 6. The trend (board, Python side)

Computed on the server side, beside the figures it compares, so the three places show the same
words. `board/dashboard_records.py` gains `shares_of(rec)` (a checked read of
`cost_receipt.shares`, `None` for a record without it or with a value of the wrong type, as the
file's other reads). The previous closed batch is the closed record with the highest `number` below
the shown batch's (`closed_records`, `number_of`).

- **Orchestration of an older record** (closed before `shares` existed): cannot be told (its
  split's `drivers` part holds the QA and study drivers too, and on T3 Code the untied agents): no
  trend.
- **The Chief of Staff's share of an older record**: told from its `cost_receipt.outside` and
  `cost_usd` by the same rules as section 3 (`_outside_of` already reads those parts; `None`
  steering counts as zero), when the record's total is fully priced; else `not measured`, no trend.
  batch-34's total is a floor, so batch-35 shows no trend (Q5).
- The trend is `delta` (an `int`, this share minus the previous one, both whole percentages), the
  previous batch's id, and `floor` (`true` when either side is a floor, S6); it is `null` when
  either share is not measured, or there is no previous closed batch.

Where the board's payload carries it is the Coder's choice (beside the live receipt and each closed
record the Costs page and the Home already receive), as long as the web client only reads it.

### 7. The web client (`clients/web/`; read `DESIGN.md` first and keep it true)

- **The receipt** (`js/views/costs-receipt.js`, `js/model/receipt.js`, `css/views/costs-receipt.css`):
  a block of its own near the top of the ticket, before the lines, with the two shares in large
  type (the receipt's biggest figures after the total): `Orchestration 31 %` and `Chief of Staff
  18 %`, each with its trend under it (`▲ +2 pts since batch-34` red, `▼ −3 pts since batch-34`
  green, `= since batch-34` muted), or `not measured` with no trend. A floor reads `at least 31 %`
  (`costs.receipt_atleast`, already `at least {x}` / `au moins {x}`), its cause in the tooltip
  (`title`); a trend with `floor: true` says it is a floor in its tooltip (S6), its words unchanged.
  The block is part of the copied image (`js/views/costs-image.js` copies the receipt node).
- **The top of the Costs page** (`js/views/costs.js`, `figures`): two KPI tiles in the first row,
  `Orchestration` and `Chief of Staff`, value the share (`at least N %` for a floor, or `not
  measured`), sub the trend (or the cause, or nothing), the cause also in the tile's tooltip, the
  tile's tone red for a rise and green for a fall (the `kpi` part's existing tones; a new tone only
  if none fits, recorded in `DESIGN.md`). They come before the amount tiles, so the shares lead.
  The orchestration tile's tooltip names `Foreman + CR Drivers` or `steering + CR Drivers` (S4).
- **The Home** (`js/views/home-batch.js`): the running or paused batch's block shows the two shares
  beside `Spent`, with the same value forms, trend words, colours and tooltips. With no running or
  paused batch, the Home shows nothing new.
- **Not computed yet (Q6)**: where the receipt is not computed yet (`js/model/receipt.js`'s
  `'pending'` state, a paused batch after a board restart), each share shows a dash with `not
  computed yet` (the existing `costs.receipt_pending`, `not computed yet` / `pas encore calculé`),
  never `not measured` and never `0 %`; same on the Costs page's tiles and the Home.
- **Words**: English and French, in `js/i18n/en-costs.js`, `fr-costs.js` and the Home's words
  files; `pts` / `pts`, `since {batch}` / `depuis {batch}`, `not measured` / `non mesuré`, the floor
  reusing `at least {x}` / `au moins {x}`.
- **Not the Batch page** (`js/views/batch*.js` unchanged).
- A screenshot before and after of the receipt, the Costs page's top and the Home goes in the PR
  (`.agents/guidelines/screenshots.guidelines.md`).

### 8. What quotes the old wording, updated with the change

- `skills/chantier/references/status-layout.md` (the first table's ratio line, line 78, and the
  Copilot paragraph that quotes `not measured (no parent link on this host)`): the new wording, the
  direct-mode variant, the floor and the Chief of Staff's line.
- `docs/costs.md` (the orchestration paragraphs): the same.
- `scenario/run_scenario.py` (the check at about line 5590 that reads `Orchestration (steering +
  Drivers): not measured (calls not priced)`): the new heading.
- Tests that quote it: `tests/test_cost_reading.py` (lines 105 and 287),
  `tests/test_cost_copilot.py` (line 121).

## Out of scope

- The Batch page; the Dashboard's charts and tiles (`board/dashboard_spend.py`,
  `js/views/dashboard-*.js`); `chantier live`.
- Any change to what is priced, to the split, to the budget or to the outside-the-budget lines'
  own figures.
- Recomputing or rewriting older closed records: an older record gains no `shares` key.
- A trend against anything but the previous closed batch (no series, no moving average).
- Copilot: its orchestration share stays `not measured`.
- A new named exception in `AGENTS.md` (S8: the roles are data).

## Evidence

All on the head under test, through the CLI in-process and the shipped files (`roles.yaml`, the
cards, the docs and the web client read at the head, never a copy):

1. `roles.yaml` read at the head: `orchestration: true` on `cr-driver`, `release-driver` and
   `stack-driver` only; `load_roles` refuses `orchestration` on a role whose `kind` is not `driver`
   and a non-boolean value; `just roles` passes.
2. `tests/test_cost_receipt.py`: on a prepared batch with a Foreman (with an `own` subagent), two
   CR Drivers with workers, a release driver, a stack driver, a QA driver and a study driver,
   `cost_receipt(...)["shares"]["orchestration"]["pct"]` equals (Foreman with its own subagent + the
   CR, release and stack Drivers' own rows) over the total, rounded half up; the QA and study
   drivers' rows and every worker's row are outside it. A replaced CR Driver counts for its CR.
   `context_size`'s existing tests still pass on the shared mapping.
3. Direct mode: on a direct batch the Chief of Staff's steering rows inside the batch count in the
   orchestration share, and the `cost` line reads `Orchestration (steering + CR Drivers)`; with
   `outside.steering` `None`, the Chief of Staff's share is the grill alone over the total (not
   `not measured`).
4. `tests/test_cost_t3code.py`: on a T3 Code batch, the share is a number (no longer `not measured
   (no parent link on this host)`); an untied task with spend is not counted and makes the share
   `floor: true` with its cause (`at least N%` in the `cost` text); with no untied spend, `floor:
   false` and a plain number; calls not priced give `pct: null` with a cause and no `0`; a Chief of
   Staff thread part not read makes the Chief of Staff's share `floor: true` with its cause.
5. The Chief of Staff's share: from grill + steering over the total; `null` with
   `outside_unknown`'s cause when `outside` is `None`; a floor when an outside part has calls not
   priced or is `unknown` (calls without a time) and the total is fully priced; `null` when the
   total is not fully priced; above 100 % shown as computed.
6. `chantier cost` prints the two lines with the new wording (one parametrized case per host:
   claude, t3code, copilot, plus a direct batch); the updated asserts in `test_cost_reading.py` and
   `test_cost_copilot.py`; `status-layout.md` and `docs/costs.md` read at the head hold the same
   wording and no longer the old `Orchestration (steering + Drivers)`.
7. `close` keeps `cost_receipt.shares` in `batch-NN.json`.
8. Trend: a record with `shares` against a previous one with `shares` gives the signed delta and the
   previous batch's id; a floor on either side gives the delta with `floor: true`; against a record
   without `shares`, the orchestration trend is `null` and the Chief of Staff's is computed from
   `outside` and `cost_usd` when that total is fully priced, `null` when it is a floor (batch-34's
   case); with no previous closed batch, both `null`.
9. Web client (the board's client tests, as `tests/test_board_dashboard_client.py` runs them): the
   receipt, the Costs page's top and the Home render the two shares, the `▲`/red and `▼`/green
   trend words, `at least N %` with its cause in the tooltip for a floor, a floor trend marked in
   its tooltip, `not measured` with no trend and never `0 %`, and a dash with `not computed yet`
   in the `'pending'` state; the Batch page's markup is unchanged.
10. The scenario's cost check passes with the new heading; `just check-changed <base>` green; the
    long gate `scenario` green (the change touches the CLI and the cards).

## Open questions for the Chief of Staff

None. Two points this specification settles by rules already given, for the Chief of Staff to
overrule if wrong: a Chief of Staff steering part `unknown` (calls without a time) counts as zero
and makes the share a floor (S3's "never `not measured` when a figure can be given", as S7 does
for calls not priced); and the older record's Chief of Staff share is told only when its total is
fully priced (the same rule as a live share).
