# A worker's start in one command, with no guess

## Goal

A Driver starts a worker with one chantier command, copied from its own brief: it guesses no provider or model name, types no separate `phase` for that worker, and looks nothing up to end its turn.

Source: proposal 6 of the study of calls (2026-12-24). It counted 14 `brief: argument --offered: expected one argument` errors (4 of run 13's 7 usage errors), 8 more on a wrong or unavailable value, and 7 lookups of the host's hand-back right after `handback`. Expected saving per CR: 1 to 1.4 retry calls, up to 1.7 lookup calls and 4 to 5 `phase` commands, $0.05 to $0.07.

No restatement was accepted by the owner: the details are the study's and the advisors' recommendations, on the owner's word (`02-answers.md`).

## Today, at `98be76df`

- `commands/facts.py`, `_workers_line`, prints `workers: $CHANTIER brief <role> CR-n --batch <batch> (roles: …)`, with no T3 Code option. `take`, `round`, `handoff` and the Driver's brief all show it. `topics/cr-path.md` names `--offered` and `--provider` without values.
- The CLI queries no host. It learns what T3 Code offers only from the `--offered` and `--provider` its caller passes. The parent already passes both to `brief cr-driver`, but they are used only for the `=== start` block.
- `brief` records nothing and refuses `--lease` for a worker. `round` already records the step `coder` (`study` for a study with a PR).
- `cr-path.md` asks for `phase <cr> <step> --hold --note … --lease <n>` before each worker. So that command also holds the lease while the worker runs, and records the last finding.
- `handback` ends with `next: send the hand-back line above to …`. How to send it is in the host rows `driver-hand-back` and, in direct mode, `driver-messages-steering-direct`.

Paths below are under `skills/chantier/scripts/cli/src/chantier/` for code and `skills/chantier/references/` for cards.

## What changes

### 1. The `workers:` line holds the exact options

Files: `commands/facts.py`, `commands/brief.py`, with the choice code of `playbook/choice.py` reused.

- When the CR has a live lease, the line carries `--lease <n> --hold`, on every host.
- On T3 Code, in a Driver's brief written with `--offered`, it also carries the values:

  ```text
  workers: $CHANTIER brief <role> CR-677 --batch batch-37 --lease 1 --hold --provider claudeAgent --offered claudeAgent/claude-sonnet-5-6 --offered claudeAgent/claude-opus-5-6 (roles: coder, …)
  ```

  - `--provider` is the Driver's own provider: the provider half of the model its start block chose; when that is `inherit`, the `--provider` the parent passed (none passed: the option is left out).
  - `--offered` is repeated, once per pair the parent passed that matches a `model` or `escalation` entry of a role the line lists, in the provider's own spelling. Pairs that match no entry are left out: they change no choice.
- On T3 Code, where the values are not known (`take`, `round`, `handoff`, or a Driver's brief written without `--offered`), the line shows `--provider <provider> --offered <provider>/<model>` and says where the values are: the `workers:` line of the Driver's brief, else `$CHANTIER host models`. It never prints a guessed value.
- On Claude Code and Copilot the line has neither option, since `brief` refuses them there.

### 2. `brief <role>` records the step

Files: `commands/brief.py`, `declare/brief.py`, `commands/driver_notes.py` (its recording functions reused).

- `brief` accepts `--lease <n>` for a role a Driver starts and whose name is a step of `core/phases.py`: `investigator`, `coder`, `inspector`, `debugger`, `conflict-resolver`, `verifier`. This is read from `roles.yaml` and `PHASES`, with no list of roles in the code. Other non-Driver roles still refuse it.
- **With `--lease`**, the lease is claimed and renewed as `phase` does, and the step is recorded with the same event. **Without `--lease`**, `brief` records nothing and renews nothing, as today. This is how a brief printed only to be read leaves the Step column alone; `gate`, `push` and `ship` follow the same rule.
- When the CR's current step is already that role's, no second step is recorded and its start time does not move. So `round` then `brief coder` gives one step, as does a retry or a restart of the same worker. After any other step, the role's step is recorded again.
- `--hold [N]` and `--note "<text>"` do on a worker's `brief` what they do on `phase`, and need `--lease`. They apply even when the step was already recorded. Other roles refuse them.
- `--pass matrix` puts `matrix probe` in the event's note, as the card's `phase` command does today.
- A bad lease, a CR with no live Driver or a hold out of range is refused before anything is written. The step, note and hold are recorded last, once the brief is written: a `brief` refused for its models or options records nothing.
- What was recorded is printed below the `=== start` block, never in the prompt: `step: <role> recorded` or `step: <role>, already recorded`, then the `off chain:` line when there is one and, with `--note`, the `context:` line.

`round` keeps recording its step; nothing changes there.

### 3. `handback` prints how to end the turn

Files: `commands/next_lines.py`, `status/advice.py`, with `host_rows.py` reused.

- After an accepted `handback` (`ready`, `blocked`, `--no-pr`, or a release), the `next:` line is followed by the batch host's `driver-hand-back` row, printed as `$CHANTIER host driver-hand-back` prints it. In direct mode the `driver-messages-steering-direct` row follows it.
- The `[driver <cr>→foreman] hand-back …` line keeps its text and its place, and stays the Driver's whole reply where the card says so.
- A refused `handback` prints none of this.

### 4. Cards and documents

- `topics/cr-path.md`:
  - "Each start" gives the one command, says to copy it from the brief's `workers:` line, and shows the T3 Code options with example values.
  - The `phase` rule is kept only for steps no command records: a review step, `rebase`, `pr`, `ci`, and a restart when the Driver wants it.
  - The matrix probe uses `brief verifier <cr> --pass matrix --lease <n> --hold`, with no `phase` before it.
  - `phase <cr> review <review step>` and `phase <cr> rebase` stay.
- `cr-driver.md` and `pruning-driver.md`: `--hold` also on `brief`; `brief --note` among the commands that print `context:`; the end says to follow what `handback` prints, with no lookup of `host driver-hand-back`. The rule against ending before `handback` is accepted stays. `study-driver.md`, `release-driver.md` and `topics/release-end.md` drop the same lookup.
- `concepts.md`: `brief` joins the commands that record a step, renew a lease and take `--hold`. `topics/lease.md`: the same for `--hold`.
- `CONSTITUTION.md`, "`brief`": it records nothing, except a worker's step, note and lease when the Driver passes `--lease`. The docstring of `commands/brief.py` and the help text of `declare/brief.py` say the same.
- `docs/agents-and-models.md`, the paragraph on the `=== start` block: the Driver's brief carries the values for its workers.

## Decisions kept from the answers

- A Driver may still run `phase` by hand (a restart, a rebase): the command and its options do not change.
- A second `brief` for the same role records no second step.
- `carry` keeps the SHAs of `phase rebase`. `brief conflict-resolver` records its own step, with no head or base SHA, and never replaces a `rebase` record.
- No command fuses `note` and `phase`: the study found it saves no call.

## Out of scope

- The CLI asking T3 Code what it offers, or choosing a model outside a role's list.
- The `brief:` line `take` prints for the Foreman, and the starts of the spec-writer, the critics and the stack driver's workers.
- Recording `note` lines ("approved at", "committed as", "closing: …") from other commands.
- The other usage errors of the study (`inbox --epoch`, `phase` invalid choice, `help host`).
- The scorecard's targets (`scorecard-targets-calls-and-text-read`).

## Evidence

Tests go in `skills/chantier/scripts/cli/tests/`, few and parametrized, and read the shipped cards, roles and host rows at the head under test.

- **C1**: the `workers:` line, one check per cell.

  | Host | Where | `--provider`, `--offered` |
  |---|---|---|
  | T3 Code | Driver's brief, options passed by the parent | exact values |
  | T3 Code | Driver's brief, no option passed | placeholders and where to find the values |
  | T3 Code | `take`, `round`, `handoff` | placeholders and where to find the values |
  | Claude Code, Copilot | all of them | neither option |

- **C2**: on T3 Code, the line of the Driver's brief, copied with only `<role>` filled in, runs with exit 0 for each role it lists. It gives the same start block as the parent's full `--offered` list, with the shipped defaults and with a configured list that names a provider.
- **C3**: the Driver's provider is right when its model is on another provider than its parent's, and when its model is `inherit`.
- **C4**: for each of the six worker roles, `brief … --lease <n>` records that role's step, and `status` and the CR's `STATUS.json` show it.
- **C5**: `brief` without `--lease` leaves the planning folder byte for byte the same (the existing check in `test_brief.py`, kept).
- **C6**: `round` then `brief coder`, and `brief inspector` twice, each leave one step with its first start time. `brief inspector`, `round`, `brief inspector` records the inspector's step twice.
- **C7**: `--hold` and `--note` on `brief` leave the same lease and note as on `phase`, also when the step was already recorded.
- **C8**: a lost lease, a CR with no live Driver, a hold out of range and a list with no offered model are each refused with nothing recorded; the first three also write no brief file. `--lease`, `--hold` and `--note` are refused for a role that does not take them.
- **C9**: the lines about the recorded step are below `=== start`; the prompt above it is the same with and without `--lease`.
- **C10**: `phase` by hand works as before. After `phase rebase`, `brief conflict-resolver --lease <n>` and a clean move, `ship` still says no new inspector is owed.
- **C11**: an accepted `handback` prints the shipped host row or rows, for each host, in Foreman and direct mode, and for `ready`, `blocked` and `--no-pr`. The hand-back line is unchanged, and a refused `handback` prints no row.
- **C12**: no shipped card still asks for `phase` before a worker that `brief` starts, or for a lookup of `driver-hand-back` at a Driver's end.
- **C13**: a real run in a throwaway project, output kept: `take`, `brief cr-driver` with T3 Code options, `round`, `brief coder`, `brief inspector`, then `handback blocked`. `log <cr>` shows one step per worker with no `phase` typed.

The change touches the CLI and the cards: it owes the long gate, and the local Windows `scenario` run where `AGENTS.md` asks for it. The scenario's own checks on `phase` stay green. A size figure passed by the new text (`BRIEF_BYTES`, `REFERENCES_TOTAL`) is raised in this PR, or as much text is removed.

The gain is not proved by the PR. The batch's closing eval shows it: `usage-errors` (no `--offered: expected one argument`), `driver-calls`, and `driver-commands` (41 to about 35 per Driver, still above its target of 25).

## Questions for the Chief of Staff

The answers do not settle these; the specification is written with the recommended choice.

1. **Does `brief` record only when given `--lease`?** Recommended: yes. It answers the study's risk that a brief printed only to be read moves the Step column. The cost: a Driver that drops `--lease` from the printed line records no step.
2. **Do `--hold` and `--note` move to `brief`?** Recommended: yes. Without them the Driver still needs a `phase` or `lease hold` before each worker, or its 10-minute lease can lapse while the worker runs.
3. **Should `take`, `round` and `handoff` also print the exact T3 Code values?** Recommended: no, they point to the Driver's brief. Printing them there means saving in the batch record what the parent said was offered.
