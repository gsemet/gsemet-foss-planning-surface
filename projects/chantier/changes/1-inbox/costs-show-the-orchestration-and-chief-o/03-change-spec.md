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

1. **Orchestration** (cost-shares-Q1) = the Foreman's spend and the **CR Drivers'** own spend.
   The QA driver and the study ("experiment") driver are **not** orchestration, even though they
   may start exploration sub-agents. Workers (Investigator, Coder, Inspector, Verifier, Debugger,
   Conflict resolver) are the work, not orchestration, as today.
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
  - an agent recorded on a CR entry whose `kind` is `study` → the study driver (not
    orchestration);
  - on a QA order (`orders`, `kind == "qa"`) → the QA driver (not orchestration);
  - on a CR entry of `kind` `release` → the release driver (see open question 1);
  - the stack's agent (`stack_agent`, events with `cr == "stack"`) → the stack driver (see open
    question 2);
  - on any other CR entry → a **CR Driver** (orchestration).
  A replaced Driver keeps its CR's role, as `_cr_agents` already keeps its CR. The mapping uses
  the same `kind` → role words as `commands/context_size.py:_unit` (`release-driver`,
  `study-driver`, `cr-driver`, `stack-driver`, `qa-driver`), read from one shared place, not a
  second copy of the rule.
- **The orchestration share** = (the steering rows, `cost_kind(r) == "Foreman"`, + the rows of the
  agents mapped to a CR Driver, their own rows only, not their workers) over the batch's spend.
  A row is a CR Driver's by its `agent` id matched to the record, never by its host type string
  and never by "has no parent": on T3 Code an untied task (`untied`, the line `agents not tied to
  a CR`) also has no parent and is **not** counted as a Driver (see open question 3).
- **This lifts T3 Code's `not measured (no parent link on this host)`**: on T3 Code a Driver's row
  carries the task id `agents set` recorded (`commands/cost/t3rows.py`, `TaskWalk.read`), so the
  record tells it apart. The share stays `not measured` only:
  - on Copilot, whose rows carry no recorded agent id tied to the record (`costs/copilot.py`), with
    the cause `no parent link on this host`, as today;
  - when calls are not priced or a part could not be read (the receipt's `unpriced` / `unknown`),
    with the cause `calls not priced`, as today;
  - for a batch no session steered (`never_steered`), or an unread receipt (`close --unpriced
    --yes`, `unread_receipt`).
- **The Chief of Staff's share** = (`outside.grill.usd` + `outside.steering.usd`, the parts
  `chief_outside` returns) over the batch's spend. `not measured` when `outside` is `None`
  (`outside_unknown` gives the cause), when a part has no `usd`, or when the batch's spend is
  unknown or zero. A part whose calls are not all priced makes the share `not measured` too (the
  same rule as the orchestration share: no floor over a floor).
- Percentages are whole numbers, rounded half up, from the dollars (not from the rounded shares of
  the lines, so the CoS share, outside the split, rounds the same way as the orchestration share).
  The orchestration share keeps today's property that it equals the sum of the printed line
  shares where the lines are printed (`orchestration()` sums `apportion` shares); where the CR
  Driver rows are a subset of a printed line, it is computed from the dollars.

### 2. The receipt data (`commands/cost/receipt.py`)

`cost_receipt`, `unread_receipt` and `_unsteered` gain one key, `shares`:

```json
"shares": {
  "orchestration": {"pct": 31, "cause": null},
  "chief": {"pct": null, "cause": "calls not priced"}
}
```

`pct` is an `int` or `null`; `cause` is `null` when `pct` is a number, else one line with no path
and no id. `close` keeps it in the closed record (`cost_receipt.shares`, `commands/close_archive.py`
already keeps the whole receipt), and the board's live figure carries it (`board/costs.py:compute`).
No other key of the receipt changes.

### 3. The `cost` text (`commands/cost/breakdown.py`, `command.py`, `chief.py`)

- The line becomes `Orchestration (Foreman + CR Drivers): N% of the batch's spend` (the word
  `steering` is replaced by what Q1 names; in a direct batch, see open question 4), or
  `Orchestration (Foreman + CR Drivers): not measured (<cause>)`.
- A new line after the Chief of Staff's lines: `Chief of Staff (outside the budget): N% of the
  batch's spend`, or `… not measured (<cause>)`.
- Both read the `shares` the receipt computes (one function), not a second computation.
- `skills/chantier/references/status-layout.md` (the first table's ratio line) and `docs/costs.md`
  (the orchestration paragraph) are updated to the new wording and the second line.

### 4. The trend (board, Python side)

The trend is computed on the server side, beside the figures it compares, so the three places show
the same words: `board/dashboard_records.py` gains `shares_of(rec)` (a checked read of
`cost_receipt.shares`, `None` for a record without it or with a value of the wrong type, as the
file's other reads), and the previous closed batch is the closed record with the highest `number`
below the shown batch's (`closed_records`, `number_of`).

- **Orchestration of an older record** (closed before `shares` existed): cannot be told (its
  split's `drivers` part holds the QA and study drivers too, and on T3 Code the untied agents):
  no trend.
- **The Chief of Staff's share of an older record**: told from its `cost_receipt.outside` and
  `cost_usd` by the same formula (`_outside_of` already reads those parts), so the first batch
  after this change already has a Chief of Staff trend against batch-34 when batch-34's record
  holds both; else no trend.
- The trend is `delta` (an `int`, this share minus the previous one, both whole percentages) and
  the previous batch's id; it is `null` when either share is `null`, or there is no previous
  closed batch.

Where the board's payload carries it is the Coder's choice (beside the live receipt and each
closed record the Costs page and the Home already receive), as long as the web client only reads
it.

### 5. The web client (`clients/web/`; read `DESIGN.md` first and keep it true)

- **The receipt** (`js/views/costs-receipt.js`, `js/model/receipt.js`, `css/views/costs-receipt.css`):
  a block of its own near the top of the ticket, before the lines, with the two shares in large
  type (the receipt's biggest figures after the total): `Orchestration 31 %` and `Chief of Staff
  18 %`, each with its trend under it (`▲ +2 pts since batch-34` red, `▼ −3 pts since batch-34`
  green, `= since batch-34` muted), or `not measured` with no trend. The block is part of the
  copied image (`js/views/costs-image.js` copies the receipt node).
- **The top of the Costs page** (`js/views/costs.js`, `figures`): two KPI tiles in the first row,
  `Orchestration` and `Chief of Staff`, value the share (or `not measured`), sub the trend (or
  the cause, or nothing), the tile's tone red for a rise and green for a fall (the `kpi` part's
  existing tones; a new tone only if none fits, recorded in `DESIGN.md`). They come before the
  amount tiles, so the shares lead.
- **The Home** (`js/views/home-batch.js`): the running or paused batch's block shows the two
  shares beside `Spent`, with the same trend words and colours. With no running or paused batch,
  the Home shows nothing new (the Home's history block is not changed).
- **Words**: English and French, in `js/i18n/en-costs.js`, `fr-costs.js` and the Home's words
  files; `pts` / `pts` and `since {batch}` / `depuis {batch}`, `not measured` / `non mesuré`.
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

1. `tests/test_cost_receipt.py`: on a prepared batch with a Foreman, two CR Drivers with workers,
   a QA driver and a study driver, `cost_receipt(...)["shares"]["orchestration"]["pct"]` equals
   (Foreman + the two CR Drivers' own rows) over the total, rounded half up; the QA and study
   drivers' rows and every worker's row are outside it. A replaced CR Driver counts for its CR.
2. `tests/test_cost_t3code.py`: on a T3 Code batch, the share is a number (no longer `not measured
   (no parent link on this host)`); an untied task with spend is not counted; a part not read
   gives `pct: null` with a cause and no `0`.
3. The Chief of Staff's share: from `outside` grill + steering over the total; `null` with
   `outside_unknown`'s cause when `outside` is `None`; above 100 % shown as computed.
4. `chantier cost` prints the two lines with the new wording (one parametrized case per host:
   claude, t3code, copilot), and `status-layout.md` and `docs/costs.md` read at the head hold the
   same wording.
5. `close` keeps `cost_receipt.shares` in `batch-NN.json`.
6. Trend: a record with `shares` against a previous one with `shares` gives the signed delta and
   the previous batch's id; against a record without `shares`, the orchestration trend is `null`
   and the Chief of Staff's is computed from `outside` and `cost_usd`; with no previous closed
   batch, both `null`.
7. Web client (the board's client tests, as `tests/test_board_dashboard_client.py` runs them):
   the receipt, the Costs page's top and the Home render the two shares, the `▲`/red and `▼`/green
   trend words, `not measured` with no trend and never `0 %`; the Batch page's markup is
   unchanged.
8. `just check-changed <base>` green; the long gate `scenario` green (the change touches the CLI).

## Open questions for the Chief of Staff

1. **The release driver**: is it orchestration (it is a Driver of a CR and drives the release by
   the project's procedure) or not (like the QA and study drivers, it does not drive the CR
   workers)? Q1 names "the CR Drivers" only.
2. **The stack driver**: it drives Conflict resolvers and the stack's PRs. Orchestration or not?
3. **Untied agents on T3 Code** (`agents not tied to a CR`): a Driver may hide among them. Count
   them out and show the orchestration share as `at least N %` (a floor) when they hold spend, or
   show it as a plain `N %`, or `not measured`?
4. **Direct mode**: the steering inside the batch is the Chief of Staff's (`Chief of Staff,
   steering the batch`), not a Foreman's. Does it count in the orchestration share (it steers as a
   Foreman would), and does the line then read `Orchestration (steering + CR Drivers)`? The
   Chief of Staff's share (Q2) takes only the outside-the-budget lines either way.
5. **The Foreman's own subagents** (rows marked `own`, today inside the `Foreman` kind and so
   inside today's ratio): kept in orchestration, or out like the workers?
