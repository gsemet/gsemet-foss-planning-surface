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
   - cost-shares-S1: the **release driver** counts as orchestration (the Driver of a release CR,
     which drives its sub-agents).
   - cost-shares-S2: the **stack driver** counts as orchestration (it drives the Conflict
     resolvers and the restack of the CRs).
   - cost-shares-S3: agents **not tied to a CR** on T3 Code (their spend may hold a Driver's): when
     any of them spent money, the share reads `at least N %` (the project's floor wording, `au
     moins` in French), with the cause in its tooltip; with none, a plain `N %`. Never `not
     measured` when a figure can be given.
   - cost-shares-S4: in **direct mode** the Chief of Staff's steering inside the batch counts in
     orchestration, and the line then reads `steering + CR Drivers`; the Chief of Staff's own share
     is then only its lines outside the budget.
   - cost-shares-S5: the **Foreman's own sub-agents** (rows marked `own`) stay in orchestration, as
     in today's ratio; only workers are out.
2. **The Chief of Staff's share** (cost-shares-Q2, A) = the two outside-the-budget lines together,
   `Chief of Staff, steering the batch (outside the budget)` and `Chief of Staff, grill and
   specifications with the user (outside the budget)` (`commands/cost/chief.py`, `STEER_OUT` and
   `GRILL_OUT`), over the batch's spend (the receipt's total, `spent_usd` live, `cost_usd` closed).
   It is outside the budget, so it can pass 100 %; it is shown as computed.
3. **The trend** (cost-shares-Q3, A) = against the previous closed batch, in points: `+2 pts since
   batch-34`, `−3 pts since batch-34`, `= since batch-34`.
4. **Where** (cost-shares-Q4): the cost receipt, the top of the Costs page, and the Home. **Not**
   the Batch page.
5. Settled by the Chief of Staff, not asked:
   - colours: a rising share red (`--bad-ink`), a falling one green (`--ok-ink`), an unchanged one
     muted;
   - with no previous closed batch, or a share (this batch's or the previous one's) that cannot be
     told, **no trend** is shown;
   - a share not measured says `not measured` (with its cause where the receipt has room), never
     `0 %`;
   - the layout (below) is the Chief of Staff's.

## What changes

### 1. One computation, in the CLI (`commands/cost/`)

The shares are computed once, in Python, and every reader (the `cost` text, the receipt data, the
closed record, the board) reads the same figure. No share is computed in the web client.

- **Telling the Drivers apart from the record, on every host that has the record's agent ids.**
  A new function beside `_cr_agents` in `commands/cost/breakdown.py` maps each agent the batch's
  `agent` events ever recorded to its **Driver role**, from the record alone (`read_batch`):
  - an agent recorded on a CR entry whose `kind` is `study` → the study driver (**not**
    orchestration);
  - on a QA order (`orders`, `kind == "qa"`) → the QA driver (**not** orchestration);
  - on a CR entry of `kind` `release` → the release driver (orchestration, S1);
  - the stack's agent (`stack_agent`, events with `cr == "stack"`) → the stack driver
    (orchestration, S2);
  - on any other CR entry → a CR Driver (orchestration).
  A replaced Driver keeps its CR's role, as `_cr_agents` already keeps its CR. The mapping uses
  the same `kind` → role words as `commands/context_size.py:_unit` (`release-driver`,
  `study-driver`, `cr-driver`, `stack-driver`, `qa-driver`), read from one shared place, not a
  second copy of the rule.
- **The orchestration share** = (the steering rows, `cost_kind(r) == "Foreman"`, which hold the
  steering session's own subagents (`own`, S5), + the own rows of the agents mapped to a CR,
  release or stack Driver, not their workers) over the batch's spend.
  - A row is a Driver's by its `agent` id matched to the record, never by its host type string and
    never by "has no parent".
  - In a direct batch (`steering == "direct"`) the steering rows are the Chief of Staff's steering
    inside the batch (`STEERING`); they count in orchestration (S4). On a host whose steering row
    is not split from the grill (`UNSPLIT`, Copilot), the share is `not measured` there anyway (no
    parent link).
- **Untied agents (S3).** On T3 Code an untied task (`untied`, the line `agents not tied to a CR`,
  `t3rows.UNTIED`) also has no parent; it is **not** counted in the numerator. When untied tasks
  hold any spend, the share is a **floor**: `at least N %`, with the cause `agents not tied to a CR
  may hold a Driver's spend` (wording the Coder's, no path and no id). With none, a plain `N %`.
  The same holds for a started CR with no row of its own, which `breakdown.py` already marks as
  `may hold all of it`: its Driver's spend is among the untied, so the share is a floor.
- **This lifts T3 Code's `not measured (no parent link on this host)`**: on T3 Code a Driver's row
  carries the task id `agents set` recorded (`commands/cost/t3rows.py`, `TaskWalk.read`), so the
  record tells it apart. The orchestration share stays `not measured` only where no figure can be
  given:
  - on Copilot, whose rows carry no recorded agent id tied to the record (`costs/copilot.py`), with
    the cause `no parent link on this host`, as today;
  - when calls of the batch are not priced or a part could not be read (the receipt's `unpriced` /
    `unknown`), with the cause `calls not priced`: the total is then itself a floor, so the ratio is
    neither a floor nor a ceiling, and no figure can be given;
  - for a batch no session steered (`never_steered`), or an unread receipt (`close --unpriced
    --yes`, `unread_receipt`).
- **The Chief of Staff's share** = (`outside.grill.usd` + `outside.steering.usd`, the parts
  `chief_outside` returns) over the batch's spend. It is `not measured` when `outside` is `None`
  (`outside_unknown` gives the cause), when a part has no `usd`, or when the batch's spend is
  unknown, not all priced, or zero. When the batch's spend is fully priced and an outside part is
  a floor (its calls not all priced), the share is `at least N %` with that part's cause (S3's
  rule: never `not measured` when a figure can be given).
- Percentages are whole numbers, rounded half up, from the dollars (not from the rounded shares of
  the lines, so the CoS share, outside the split, rounds the same way as the orchestration share).

### 2. The receipt data (`commands/cost/receipt.py`)

`cost_receipt`, `unread_receipt` and `_unsteered` gain one key, `shares`:

```json
"shares": {
  "orchestration": {"pct": 31, "floor": true, "cause": "agents not tied to a CR may hold a Driver's spend"},
  "chief": {"pct": null, "floor": false, "cause": "calls not priced"}
}
```

`pct` is an `int` or `null`; `floor` is `true` only with a number that is a floor; `cause` is
`null` for a plain number, else one line with no path and no id (the floor's cause, or why it is
not measured). `close` keeps it in the closed record (`cost_receipt.shares`,
`commands/close_archive.py` already keeps the whole receipt), and the board's live figure carries
it (`board/costs.py:compute`). No other key of the receipt changes.

### 3. The `cost` text (`commands/cost/breakdown.py`, `command.py`, `chief.py`)

- The line becomes `Orchestration (Foreman + CR Drivers): N% of the batch's spend` in a Foreman
  batch, `Orchestration (steering + CR Drivers): N% of the batch's spend` in a direct batch (S4);
  `at least N% of the batch's spend (<cause>)` for a floor; `not measured (<cause>)` otherwise.
- A new line after the Chief of Staff's lines: `Chief of Staff (outside the budget): N% of the
  batch's spend`, with the same `at least` and `not measured (<cause>)` forms.
- Both read the `shares` the receipt computes (one function), not a second computation;
  `orchestration()` stops summing the printed line shares.
- `skills/chantier/references/status-layout.md` (the first table's ratio line) and `docs/costs.md`
  (the orchestration paragraph) are updated to the new wording, the direct-mode variant, the floor
  and the second line.

### 4. The trend (board, Python side)

The trend is computed on the server side, beside the figures it compares, so the three places show
the same words: `board/dashboard_records.py` gains `shares_of(rec)` (a checked read of
`cost_receipt.shares`, `None` for a record without it or with a value of the wrong type, as the
file's other reads), and the previous closed batch is the closed record with the highest `number`
below the shown batch's (`closed_records`, `number_of`).

- **Orchestration of an older record** (closed before `shares` existed): cannot be told (its
  split's `drivers` part holds the QA and study drivers too, and on T3 Code the untied agents): no
  trend.
- **The Chief of Staff's share of an older record**: told from its `cost_receipt.outside` and
  `cost_usd` by the same formula (`_outside_of` already reads those parts), so the first batch
  after this change already has a Chief of Staff trend against batch-34 when batch-34's record
  holds both; else no trend.
- The trend is `delta` (an `int`, this share minus the previous one, both whole percentages) and
  the previous batch's id; it is `null` when either share is `null`, or there is no previous
  closed batch. A floor (either side) still gives a delta; the delta then carries the floor's mark
  (shown as `≥` in the tooltip, the words of the trend unchanged), since its sign may not hold.

Where the board's payload carries it is the Coder's choice (beside the live receipt and each
closed record the Costs page and the Home already receive), as long as the web client only reads
it.

### 5. The web client (`clients/web/`; read `DESIGN.md` first and keep it true)

- **The receipt** (`js/views/costs-receipt.js`, `js/model/receipt.js`, `css/views/costs-receipt.css`):
  a block of its own near the top of the ticket, before the lines, with the two shares in large
  type (the receipt's biggest figures after the total): `Orchestration 31 %` and `Chief of Staff
  18 %`, each with its trend under it (`▲ +2 pts since batch-34` red, `▼ −3 pts since batch-34`
  green, `= since batch-34` muted), or `not measured` with no trend. A floor reads `at least 31 %`
  (`costs.receipt_atleast`, already `at least {x}` / `au moins {x}`), its cause in the tooltip
  (`title`). The block is part of the copied image (`js/views/costs-image.js` copies the receipt
  node).
- **The top of the Costs page** (`js/views/costs.js`, `figures`): two KPI tiles in the first row,
  `Orchestration` and `Chief of Staff`, value the share (`at least N %` for a floor, or `not
  measured`), sub the trend (or the cause, or nothing), the cause also in the tile's tooltip, the
  tile's tone red for a rise and green for a fall (the `kpi` part's existing tones; a new tone only
  if none fits, recorded in `DESIGN.md`). They come before the amount tiles, so the shares lead.
  The orchestration tile's label follows the batch's mode: `Orchestration` alone, with `Foreman +
  CR Drivers` or `steering + CR Drivers` (S4) in its tooltip.
- **The Home** (`js/views/home-batch.js`): the running or paused batch's block shows the two
  shares beside `Spent`, with the same value forms, trend words, colours and tooltips. With no
  running or paused batch, the Home shows nothing new (the Home's history block is not changed).
- **Words**: English and French, in `js/i18n/en-costs.js`, `fr-costs.js` and the Home's words
  files; `pts` / `pts`, `since {batch}` / `depuis {batch}`, `not measured` / `non mesuré`, the
  floor reusing `at least {x}` / `au moins {x}`.
- **Not the Batch page** (`js/views/batch*.js` unchanged).
- A screenshot before and after of the receipt, the Costs page's top and the Home goes in the PR
  (the code repository's `.agents/guidelines/screenshots.guidelines.md`).

## Out of scope

- The Batch page; the Dashboard's charts and tiles (`board/dashboard_spend.py`,
  `js/views/dashboard-*.js`); `chantier live`.
- Any change to what is priced, to the split, to the budget or to the outside-the-budget lines'
  own figures.
- Recomputing or rewriting older closed records: an older record gains no `shares` key.
- A trend against anything but the previous closed batch (no series, no moving average).
- Copilot: its orchestration share stays `not measured`.

## Evidence

All on the head under test, through the CLI in-process and the shipped web client files:

1. `tests/test_cost_receipt.py`: on a prepared batch with a Foreman (with an `own` subagent), two
   CR Drivers with workers, a release driver, a stack driver, a QA driver and a study driver,
   `cost_receipt(...)["shares"]["orchestration"]["pct"]` equals (Foreman with its own subagent +
   the CR, release and stack Drivers' own rows) over the total, rounded half up; the QA and study
   drivers' rows and every worker's row are outside it. A replaced CR Driver counts for its CR.
2. Direct mode: on a direct batch the Chief of Staff's steering rows inside the batch count in the
   orchestration share, and the `cost` line reads `Orchestration (steering + CR Drivers)`; the
   Chief of Staff's share holds only the outside-the-budget lines.
3. `tests/test_cost_t3code.py`: on a T3 Code batch, the share is a number (no longer `not measured
   (no parent link on this host)`); an untied task with spend is not counted and makes the share
   `floor: true` with its cause (`at least N%` in the `cost` text); with no untied spend, `floor:
   false` and a plain number; calls not priced give `pct: null` with a cause and no `0`.
4. The Chief of Staff's share: from `outside` grill + steering over the total; `null` with
   `outside_unknown`'s cause when `outside` is `None`; a floor when an outside part is not all
   priced and the total is; above 100 % shown as computed.
5. `chantier cost` prints the two lines with the new wording (one parametrized case per host:
   claude, t3code, copilot, plus a direct batch), and `status-layout.md` and `docs/costs.md` read
   at the head hold the same wording.
6. `close` keeps `cost_receipt.shares` in `batch-NN.json`.
7. Trend: a record with `shares` against a previous one with `shares` gives the signed delta and
   the previous batch's id; against a record without `shares`, the orchestration trend is `null`
   and the Chief of Staff's is computed from `outside` and `cost_usd`; with no previous closed
   batch, both `null`.
8. Web client (the board's client tests, as `tests/test_board_dashboard_client.py` runs them):
   the receipt, the Costs page's top and the Home render the two shares, the `▲`/red and `▼`/green
   trend words, `at least N %` with its cause in the tooltip for a floor, `not measured` with no
   trend and never `0 %`; the Batch page's markup is unchanged.
9. `just check-changed <base>` green; the long gate `scenario` green (the change touches the CLI).

## Open questions for the Chief of Staff

1. **A floor in the trend** (section 4): the spec keeps a delta when a share is a floor and marks it
   `≥` in the tooltip, the trend's words unchanged. The answers do not say; the alternative is no
   trend when either side is a floor (the rule "a share that cannot be told: no trend"). Which?
2. **The Chief of Staff's share as a floor** (section 1): S3 is worded for the untied agents; this
   spec applies its "never `not measured` when a figure can be given" to an outside-the-budget part
   whose calls are not all priced (the total being priced). Confirm, or keep `not measured` there.
