# Cost scorecard targets: calls per Driver and text read per agent

Short name: `targets`

## Goal

The cost scorecard that closes each batch must aim at what costs money. Today its target
`driver-commands` (fewer than 25 chantier commands per CR Driver) pushes toward fewer commands, but
commands share their model calls, so meeting it would not lower the cost. And no target limits the
text an agent reads: the byte tests cap a brief alone, so text moved from a brief to a help topic
escapes them.

After this change:

- the target on Driver commands is gone, and model calls per CR Driver is the target in its place;
- the scorecard shows the text each agent read, with a target for the CR Driver, the stack driver
  and the Foreman: no higher than in cost eval run 13;
- the scorecard says that the eval's cost per CR is not a real CR's cost.

It lands before the closing eval of batch-37, so that this eval's report uses it.

## What changes

### `evals/kit/cost-targets.json`

1. Remove the entry `driver-commands`.
2. Keep the entry `driver-calls` as it is (`roles.cr-driver.calls_highest`, `<=` 45). It already
   measures model calls per CR Driver, on the highest Driver, so it is the replacement; no second
   target on calls is added.
3. Add three entries, `"cr": "targets"`, `"op": "<="`, each with a fixed `value`:

   | id | figure | value |
   | --- | --- | --- |
   | `driver-text-read` | `roles.cr-driver.text_read_highest` | 52321 |
   | `stack-driver-text-read` | `roles.stack-driver.text_read_highest` | 40943 |
   | `foreman-text-read` | `roles.foreman.text_read_highest` | 46183 |

   Each `text` names the role, the limit, "the highest agent" and "run 13's measure".

The values are fixed numbers, not a `baseline` entry: run 13's saved file holds sums per role, not
the figure per agent, and the closing eval is not always run `--against` run 13. They were measured
on 2026-12-24 by `cost_scorecard.read_agent` on run 13's transcripts (characters):

| agent of run 13 | briefs | help | text read |
| --- | --- | --- | --- |
| Foreman | 19,309 | 26,874 | **46,183** |
| CR Driver, CR-101 | 15,701 | 25,753 | 41,454 |
| CR Driver, CR-102 | 13,250 | 23,027 | 36,277 |
| CR Driver, CR-103 | 16,633 | 27,892 | 44,525 |
| CR Driver, CR-104 | 27,114 | 25,207 | **52,321** |
| CR Driver, CR-105 | 15,117 | 34,963 | 50,080 |
| stack driver | 11,406 | 29,537 | **40,943** |

### `evals/kit/cost_scorecard.py`

1. **The figure.** An agent's text read is its brief characters plus its help characters, as
   `read_agent` already counts them (`chars["brief"] + chars["help"]`). The counting itself does not
   change, since the limits were measured with it: characters, not bytes; a brief the agent prints
   for a worker it starts counts as brief text it read.
2. **Per role and for the run.** `scope` gains `text_read_highest`, the largest text read of one
   agent of the scope, and `FIGURES` prints it after `instruction_chars` as
   `characters read, briefs and help, highest agent`.
3. **Per agent.** Each line of `drivers` (CR Drivers and stack drivers) gains `text_read`, and the
   `### Drivers` table a column `text read`. The Foreman has no line there; its figure is the
   `foreman` scope of the figures table.
4. **The note on the eval's cost.** `block` always prints one fixed line, just before
   `### Figures`, saying: this eval does not show what a real CR costs; run 13 cost $2.19 per CR,
   batch-37 $8.82 as measured on 2026-12-24 while it was running; the eval has no long wait, a small
   `AGENTS.md` and no spec-writer. The report pastes the block, so it carries the line.
5. The module's docstring says what `text read` is.

`chantier commands` and `chantier commands, highest agent` stay in the figures, with no target.
The JSON's `schema` stays 1: keys are only added. A saved file from before this change, used with
`--against`, shows the new figure as `unknown`, as `look` already does for a missing key. Saved
results and past reports in `evals/results/` are not rewritten.

As for every target, a missed one fails nothing: the exit code does not change.

### `evals/README.md`

- The report's `## Cost scorecard` section: keep the block's line on the eval's cost, and do not
  give the eval's dollars per CR as what a real CR costs.
- The table row of `kit/cost_scorecard.py`: name the text read per agent among the figures.

### `evals/SCORECARD.md`: no change

The request names this file, but it is the list of rails (`C` and `J` rows) and holds no cost figure
or target. The cost scorecard is described in `evals/README.md`, which changes instead.

## Decisions

- **eleven-answer**: kept by the owner for batch-37, on the advisors' recommendations; the scope is
  `intake/request.md`.
- **targets-open**: a target only, no failing test. The roles are the CR Driver, the stack driver and
  the Foreman. The limit is run 13's measure, as "no higher than". `driver-commands < 25` is replaced
  by calls per Driver. It lands before the closing eval.
- **handover**: the Chief of Staff specifies this CR. The owner accepted no restatement of it; the
  details are the advisors' and the studies' recommendations.

## Out of scope

- Any new test, in `tests/` or as a dry-run case; the byte tests (`BRIEF_BYTES`, `PATH_CEILING`,
  `TOPICS_TOTAL`).
- The CLI, the cards, the help topics and the agents: nothing is made shorter here.
- The count of back-to-back chantier-only calls, the request's alternative to calls per Driver.
- The other targets and their limits.
- The cognitive budget of `2-backlog/P2/cognitive-load-budget`, which stays there, ungrilled.
- A new eval run: the batch's closing eval is the first to use the targets.

This CR touches the eval kit alone, so it owes no long gate.

## Evidence

Run 13's and run 12's workspaces and transcripts are on the owner's machine (`real-foreman-2026-12-17`
and `real-foreman-2026-12-12` in the `chantier-eval` folder beside the checkout). Read them at the
CR's head with `cost_scorecard.py <workspace>`, without `--save`.

- **C1**: On run 13, the figures table gives `characters read, briefs and help, highest agent` as
  52321 for `cr-driver`, 40943 for `stack-driver` and 46183 for `foreman`, and the `### Drivers`
  table gives the text read of each of the six Drivers as in the table above.
- **C2**: On run 13, the three text-read targets read `met`, the limit included.
- **C3**: On run 12, `stack-driver-text-read` reads `missed` (42897), `driver-text-read` (49575) and
  `foreman-text-read` (45078) read `met`, and the exit code is 0.
- **C4**: No `driver-commands` line is printed under `### Targets`; `driver-calls` is, with its limit
  of 45, and reads `missed` on run 13 (51).
- **C5**: On run 13 with `--against evals/results/cost-real-foreman-2026-12-03-run8.json`, the
  command exits 0, the new figure reads `unknown` in run 8's column, and the figures that existed
  before equal those in `evals/results/cost-real-foreman-2026-12-17-run13.json`.
- **C6**: The printed block holds the line on the eval's cost, with $2.19, $8.82 and the three
  reasons, before `### Figures`.
- **C7**: `evals/README.md` says what the section above asks, read at the head.
- **C8**: `just eval-dry-run` is green at the head, its `cost-scorecard` case included, on Claude and
  on T3 Code; the diff adds no test and no dry-run case.

## Questions for the Chief of Staff

Neither blocks the work; the specification holds the first choice of each.

1. Does `driver-calls` keep its limit of 45? The answers replace the target on commands by calls per
   Driver but give no number for calls. Recommended: keep 45, which run 13 missed with 51; taking
   run 13's measure here too would loosen an existing target.
2. Should text read also count cards read directly? The request defines it as brief plus help, and
   this specification follows it. In runs 12 and 13 these agents read no card directly, so adding
   cards would leave the limits unchanged and would catch text moved back to the cards. Recommended:
   add them, if the Chief of Staff agrees to widen the definition.
