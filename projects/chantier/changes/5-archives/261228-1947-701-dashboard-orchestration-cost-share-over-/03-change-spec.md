# Change Specification: Dashboard chart of the orchestration share per batch

## Goal

The owner wants to see on Chantier Web's Dashboard how the share of the spend that goes to
orchestration changes over time ("un graph sur l'évolution du % de cout d'orchestration"). Today the
Costs page, the receipt and Home give the share of one batch and its change since the previous one;
nothing shows the series.

After this change the Dashboard's Spending tab has one more tile, "Orchestration share of the
spend": a line with one point per closed batch.

## Decisions

From `02-answers.md`, `share-restatement`, accepted by the owner:

- The chart is on the dashboard, with one point per batch.
- The share is the Foreman plus the CR Drivers.
- The CLI computes it. The web client ties nothing to role names.
- The Chief of Staff is not counted.

From `02-answers.md`, `share-choices`, accepted by the owner:

- The headline is the share over the whole chosen range, weighted by cost.
- The short start is accepted: the chart starts at batch-35, the first batch closed with a recorded
  share. Older records do not hold what tells the CR Drivers from the other agents, so they have no
  point.

## What the code gives today

Paths are relative to `skills/chantier/scripts/cli/`, unless they start at the repository's root.

- `src/chantier/commands/cost/shares.py`, `orchestration_share`, computes the share that `cost`
  prints. The Drivers it counts are those of the roles marked `orchestration` in
  `skills/chantier/roles.yaml`.
- `close` records it in the batch record, `cost_receipt.shares.orchestration`, as
  `{pct, floor, cause}`: `pct` is a whole percentage, or `null` when not measured; `floor` is true
  when the real share may be higher.
- `src/chantier/board/dashboard_records.py`, `shares_of`, reads it with its types checked.
- The Dashboard draws what the `dashboard.get` op answers (`src/chantier/board/dashboard_page.py`,
  `dashboard_spend.py`). It has a tile (`tile`) and a line chart (`lineChart`).

The chart therefore reads the recorded share. It is not computed again from the receipt's `split`,
which gives another number: 32 % against 30 % recorded for batch-35.

## What changes

### The server's answer: `src/chantier/board/dashboard_spend.py`

`spending` gets a key `orchestration`, computed over the range's points:

| Field     | Content                                                                         |
| --------- | ------------------------------------------------------------------------------- |
| `values`  | per point, the share as a whole percentage, or `null`                           |
| `floors`  | per point, true when a share it rests on is a floor                             |
| `covered` | the number of points that have a value                                          |
| `pct`     | the headline: the share over the whole range, or `null` when no point has one   |
| `floor`   | true when a share the headline rests on is a floor                              |

Rules:

- A record counts when `shares_of` gives an orchestration `pct` and its `cost_usd` is a number above
  zero. Any other record gives no value: never a zero, never an error.
- A project's point is the record's own `pct`, unchanged.
- A figure over several records (a point of "All projects", the headline) is the mean of their
  `pct` weighted by their `cost_usd`, to the whole percent, half up. This follows the Dashboard's
  rule that ratios are pooled (`DESIGN.md`, "Dashboard"). The records hold no orchestration dollars,
  so it rests on whole percentages.
- The `chief` share is not read into this answer. `shares_of` stays as it is: it gives nothing for a
  record whose `chief` share is missing or malformed, so such a record has no value here either.

The op's name, arguments and other keys do not change. Nothing new is written in a batch record.

### The tile: `src/chantier/clients/web/js/`

Read `src/chantier/clients/web/DESIGN.md` first.

- `views/dashboard-spend.js`: a new tile, between "Spend per batch" and the ranking, built with
  `tile` and `lineChart`: one series in `var(--accent)`, as "Cost per merged CR".
  - Its headline is `pct`; its sub-line reads "Foreman + CR Drivers" (the existing word
    `costs.share_tip_foreman`), then the coverage ("3 of 10 batches").
  - A percentage is written with the existing words `costs.share_value` ("30 %") and, for a floor,
    `costs.share_atleast` ("at least 30 %"), in the headline and in a point's reading.
- `ui/chart.js`: a point's reading can say that its value is a floor, by an optional part of the
  chart's spec (for instance `floors`, aligned with `points`). A chart that does not give it reads as
  today, and the axis keeps plain percentages.
- `i18n/en-dashboard.js` and `i18n/fr-dashboard.js`: the tile's title and its series' word.

| Use    | English                          | French                                    |
| ------ | -------------------------------- | ----------------------------------------- |
| title  | Orchestration share of the spend | Part de l'orchestration dans la dépense   |
| series | orchestration                    | orchestration                             |

The rest is the Dashboard's present behaviour: the range selector applies, a batch with no value is
a cut in the line and reads "no figure", fewer than two batches with a value show the "The chart
starts with two batches" line, and the batch not yet closed has no point.

The tile's place, its words and its colour are this specification's proposal, not an answer of the
owner. No new token, component or style sheet rule.

### Documents

- `src/chantier/clients/web/DESIGN.md`: "Dashboard" (the tile, the weighted mean, the floor in a
  reading) and "The cost shares and their trend" (the orchestration share also shows on the
  Dashboard).
- `docs/chantier-web.md` (repository root), "Dashboard": the tile in the list of the Spending tab,
  and how "All projects" pools the share.

## Out of scope

- The Chief of Staff's share as a second line.
- A point per CR or per day, and a point for the running batch.
- How the share is computed, `cost`, the receipt, the Costs page, Home and the trend lines.
- Filling in the batches closed before the share was recorded (`share-choices`).
- The demo's records (`docs/demo/`). They hold no share and do not change.

In a batch steered directly there is no Foreman: the recorded share counts the steering done inside
the batch, as `cost` does. The chart shows that figure as recorded.

## Evidence

- **C1**: On prepared records (`tests/dashboard_world.py`, `tests/test_board_dashboard.py`), a
  project's `spending.orchestration` gives each record's own `pct` in batch order, with its floor
  flags, `covered`, and the headline weighted by cost. The records' costs differ enough that a plain
  mean gives another headline.
- **C2**: A record with no `shares`, with `pct` null, with a wrong-typed share or with no `cost_usd`
  gives `null` at its place and is not in `covered`; a recorded 0 % stays 0. With no usable record
  the headline is `null`.
- **C3**: On "All projects" (`tests/test_board_dashboard_all.py`), a batch number shared by two
  projects gives the mean weighted by cost, and is a floor when one of the two is. A number held by
  one project gives that project's value.
- **C4**: Changing only the `chief` share of a record, to another well-formed value, changes nothing
  in `spending.orchestration`.
- **C5**: The shipped `dashboard-spend.js`, run under Node on the pattern of
  `tests/test_cost_shares_web.py` and its `web_cost_shares_render.mjs`, reading the files at the head
  under test, draws in both languages: the title, the headline, "at least" on a floor only, a cut
  line and "no figure" for a batch with no value, and the few-batches line when one batch has a
  value.
- **C6**: The other charts' readings are unchanged: the same render of "Cost per merged CR" and
  "Spend per batch" gives the same text at the base and at the head.
- **C7**: On the owner's real records, read only, the tile's points equal the recorded shares:
  batch-35 "at least 30 %", batch-36 "at least 33 %", batch-37 "28 %" (not a floor). The batches
  before them have no point. Over these three the headline is "at least 30 %"; a batch closed later
  adds its own point and may change the headline.
- **C8**: Screenshots by `.agents/guidelines/screenshots.guidelines.md`, before and after, of the
  views `dashboard-spending` and `dashboard-all-spending`, laptop and phone. The demo holds no share,
  so closed records with shares go in a temporary copy of the demo, never in `docs/demo/`. The tile
  fits the phone width.
- **C9**: The project's gates of `AGENTS.md` pass. The change is to the CLI package, so the long gate
  applies.

## Questions for the Chief of Staff

None open: the owner answered both (`share-choices`, in "Decisions").
