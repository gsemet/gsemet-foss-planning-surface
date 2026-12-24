# Lighter cards: the CLI prints the step, and command shapes stay fixed

## Goal

An agent finds its next step on its screen when it needs it, so its card no longer spells it out. The card still says which chantier command to use and which raw command not to use. The commands keep the shapes agents know today.

This is the reduced scope for batch-37 (`02-answers.md`, `lighter-cards-open`), not the three-part plan of `intake/cards-plan.md`. The owner accepted no restatement of it: the details are the advisors' recommendations, taken on the owner's word.

## Today, at `98be76df`

- The `context:` line only ends `; maximum reached`. What to do then is spelled out in the CR, release, stack, QA and study Drivers' cards. The pruning Driver's card does not say it at all.
- The `handback` step of `next` does not say to stop background tasks. Only the cards do, with the command to look up.
- `stack` and `release start|go|published` print no `next:` line.
- No test holds the commands' shapes as a whole.

Code paths below are under `skills/chantier/scripts/cli/src/chantier/`, cards under `skills/chantier/references/`.

## What changes

### 1. The `context:` line says what to do at the maximum

File: `commands/context_size.py`, with the words beside the other steps in `core/driver_steps.py`.

When the measured tokens pass the maximum, and only then, `; maximum reached` is followed by the step of the unit the agent runs, with the unit and its lease number filled in:

```text
a CR, of any kind:
; maximum reached: hand back now: `note CR-7 "<state>" --lease 2` if your state is not noted yet, then `handback CR-7 blocked "context: <where you stopped, what is next>" --lease 2`

the stack:
; maximum reached: the stack driver sends `[stack→foreman] hand-back blocked context: <where it stopped, what is next>` (`host driver-messages-steering-direct`) and ends

a QA order:
; maximum reached: remove your worktree, stop your background tasks, then reply `[qa→foreman] qa blocked context <folder>: <where you stopped, what is next>`
```

- The stack's text names the stack driver because the steering session also reads `stack`.
- Every command that prints the line today gets the step, with no change to which commands print it.
- Below the maximum, and when nothing is measured (T3 Code, Copilot, no transcript), the line is unchanged. On those two hosts the step never appears.
- The unused "host that cannot compact" case goes: `NO_COMPACT` and the words `does not compact`, their test, and their row in `docs/agents-and-models.md`. The set is empty today, and the cards were the only place that acted on it.

### 2. The `handback` step says to stop background tasks

File: `core/driver_steps.py`, the last step of `DRIVER_STEPS`:

```text
stop your background tasks (`host stop-own-background-task`), then `handback CR-7 ready <pr> --lease 2`, then send its line to the Foreman
```

The `--no-gate` form, when no long gate is named, keeps its place in it. A blocked hand-back does not go through this step, so the cards keep the rule for it in a few words (section 4).

### 3. A `next:` line after `stack` and `release`

Files: `commands/next_lines.py` (one handler each, as for the eight commands there), `declare/delivery.py`, `declare/release.py`, words in `core/driver_steps.py`.

| Command, when it succeeds | `next:` says |
| --- | --- |
| `stack <cr>…` | bring each moved CR onto the one below it (rebase, `push … --unit stack`, `ship`, bottom up), then make or rebuild the forge's stack; `help stack-restack`. A `send to the steering session:` line above it comes first |
| `stack --out-of-draft <cr>…` | `forge-stack show`, then the hand-back; `help stack-gate` |
| `stack --draft <cr>…` | restack, push and `ship`, then `stack --out-of-draft` again |
| `release start` | the procedure's first step; `phase <cr> release "<step>"` before a step no command records, `release go` before each irreversible one |
| `release go`, answer `go`, release CR `working` | do that action and only it; then the next step, with its own `release go` if irreversible; once published, `release published` |
| `release go`, answer `go`, otherwise (a ready release PR or a fix, under the grant) | merge that PR at its judged head; `help merge-under-grant` |
| `release published` | the rest of `help release-end` |

- Chantier commands in these lines carry the CR and the lease number, as the other `next:` lines do.
- The line is the last one, after any spend line. There is only ever one.
- A `release go` that answers `no` (exit 2 or 5) prints none, and its exit code is unchanged: the Driver hands back as printed.
- `stack` with no CR and `next stack` only read the state. They print none and keep the same output as each other.

### 4. The cards

| Card | Change |
| --- | --- |
| `cr-driver.md` | The context bullet becomes: reread the brief after a compaction; when a `context:` line says `maximum reached`, do what it says. "Never say `context:` otherwise…" and "`context: not measured`: go on" stay. The `does not compact` clause goes |
| `cr-driver.md`, `pruning-driver.md`, "Your end" | The lookup of `host stop-own-background-task` goes; "your background tasks stopped first, blocked too" stays |
| `pruning-driver.md` | One short line sends to what `maximum reached` says: its card has no such rule today |
| `release-driver.md`, `stack-driver.md`, `qa-driver.md` | The same short context rule replaces the spelled-out step |
| `study-driver.md` | The same, only if CR-676 has not removed the file |
| `topics/cr-path.md` | The "Past the maximum" bullet keeps the closing form (`context: closing: …`), said to replace the line's reason during the closing. The page stays one page, read up front |

Every card keeps each command's name, when to use it, and the raw command it replaces (`chantier push`, never `git push`).

`CONSTITUTION.md`, "`next`": the commands that print a `next:` line now include `stack` (its writing forms) and `release`. The docstring of `next_lines.py` no longer says eight. `docs/agents-and-models.md`: the sentence on `; maximum reached` says the line gives the step.

### 5. A test freezes the command shapes

One new test in `skills/chantier/scripts/cli/tests/` compares the parser with a table of today's 59 top-level commands and their subcommands, one line each: the arguments in order with their counts, the choices, and the options with whether they take a value.

- It fails when a command, argument, choice or option of the table is gone, renamed, reordered or newly required. The message names the difference.
- A new option or choice passes. A new command with no line in the table fails and prints the line to add.
- The table is taken from the head this CR is based on, so it includes what CRs below it added.
- `--epoch` and the old names keep their existing tests (`test_near_misses.py`), not repeated here.

No command, argument or option is renamed, and no old form is removed.

## Overlap with other CRs of the batch

- `worker-start-in-one-command` edits the same "Your end" and context lines of `cr-driver.md`, and prints the host's hand-back rows after `handback`'s `next:` line. Both intents are kept; the second to land adapts. The `brief --offered` error is its work, not this CR's.
- `shorter-ci-page-and-pr-template` shortens the last line of `cr-driver.md`. No conflict of intent.

## Out of scope

- The full plan of `intake/cards-plan.md`: the guideline file, other cards, one spelling for all commands, one exit code for usage errors. It stays open for later.
- Renaming anything, such as `msg --cr`.
- Splitting `cr-path`.
- A `next:` line on other commands, or fewer `note` and `phase` commands.
- What `next <cr>` prints for a release.

## Evidence

Tests extend `test_context_line.py`, `test_next_advice.py` and the release and stack tests, few and parametrized. Card checks read the shipped files at the head under test.

- **C1**: past the maximum on Claude Code, the `context:` line gives the right step for a CR, a release, a pruning CR, the stack and a QA order, with the real CR and lease number. At or below the maximum it is the same as before.
- **C2**: on T3 Code and Copilot, `round`, `note` and `phase --note` still print `context: not measured` alone.
- **C3**: the `note` and `handback … blocked` commands taken from the printed line, with only the `<…>` texts filled in, run with exit 0 and leave the CR blocked with a `context:` reason.
- **C4**: the `handback` step names the background tasks before the hand-back, with and without a named long gate.
- **C5**: each row of the table in section 3 ends with its one `next:` line, last even with a spend line. `release go` answering `no` prints none, with the same exit code as before.
- **C6**: `stack` with no CR and `next stack --lease <n>` print the same lines as each other and no `next:` line.
- **C7**: no shipped card spells out the note-then-hand-back step at the maximum, or says `does not compact`. Each Driver card that changed still names `chantier push` where it did, and says to stop background tasks at its end.
- **C8**: the shape test passes on the parser. It is shown to fail for a removed option, a renamed argument and a newly required one, on altered copies of the table (cases the shipped parser cannot hold).
- **C9**: the CR Driver's brief is smaller than on the base. The PR gives both sizes for each Driver brief, and `BRIEF_BYTES`, `TOPICS_TOTAL` and `REFERENCES_TOTAL` are not raised. The advisor's estimate for the CR Driver is 0.7 KB; the measure decides, and is not a target to reach by cutting other rules.
- **C10**: `test_cr_path.py` passes with its ceiling and its rules kept.
- **C11**: the scenario's checks that quote `; maximum reached` (sections on the Driver's card and on the context limits) are updated and pass. The change touches the CLI and the cards, so it owes the long gate: the pipeline's `just scenario (ubuntu-latest)` job at the PR's head, and the local Windows `scenario` run when `AGENTS.md` asks it of this CR.

The effect on Drivers is not proved by the PR. It is judged at the batch's closing eval by model calls per Driver and audit failures, not by dollars: CR-660 changed the models, so dollars do not compare with run 13.

## Questions for the Chief of Staff

None blocks the start. One reading to confirm: `stack` with no CR prints no `next:` line, because it only reads the state and other sessions run it too. The answers say only "after `stack`".
