# Count the cost of a Driver that runs on another machine

## Goal

A batch's cost stays complete when a CR's Driver runs on another machine. That machine reads the
Driver's spend from its own files and sends figures to the Chantier Board, which prices them on the
CR's line. No text of a session leaves the machine. The Driver also sees its own context size, as a
Driver on the main machine does.

## Words, and what is there already

- **Main machine**: the one that runs the Board. **Elsewhere**: on another machine that logged in to
  the Board under a name.
- Code paths are under `skills/chantier/scripts/cli/src/chantier/`, cards under
  `skills/chantier/references/`.

`run-drivers-on-other-t3-code-environment` (`depends.json`) lets a CR's Driver work elsewhere. Each
of its commands goes to the Board through `cli.run`, with an observation of the worktree. `gate` runs
there and sends its result. After that CR, the spend of such a Driver is an `unknown:` part, so the
batch's total reads `at least`, and its `context:` line reads `context: not measured`.

Today `cost`, `close`, `status --refresh`, `pause` and the board's live figure read T3 Code's store
and the Claude transcripts of the machine they run on (`costs/t3code.py`, `commands/cost/t3rows.py`).
The Board cannot read another machine's.

## Decisions of the user

The answers are in the `02-answers.md` of `run-drivers-on-other-t3-code-environment`.

| Decision | Answers |
|---|---|
| The environments count too: the T3 Code store of each is read, read-only, so the batch's cost stays complete | Q6 |
| The last figures sent are enough. The CR's line says "at least" and the time of the last figures. Nothing blocks | Q52.3 |
| The Driver's machine observes and the Board records | Q37 |

**The rest is a choice of means**, to review at the PR.

## What changes

### 1. Reading and sending, on the Driver's machine

- The client reads the thread it runs in (`$T3CODE_THREAD_ID`) and the agents that thread started,
  with the code the main machine uses today. It opens T3 Code's store read-only and writes nothing
  there.
- It sends figures only: for each agent, its id, its role or type, its model, the tokens by kind
  (input, cache writes, cache reads, output), the first and last time, and the parts it could not
  read with their cause. No message, no path, no title, no prompt.
- It sends them with `round`, `gate` (at its end), `ship` and `handback`, commands that already go to
  the Board: no command is added. A read that fails never fails the command; the cause is sent
  instead.
- It also sends the size of the Driver's context, read as `commands/context_size.py` does, with every
  command that prints a `context:` line.

### 2. Recording and pricing, on the Board

- The Board keeps the last figures of each thread, with the machine's name and the time received by
  its own clock, in the batch's local record (`batch.json`, never published). New figures replace
  the thread's older ones, so a thread counts once.
- `commands/cost/` prices them with the batch's own prices, on the CR's line, workers included. The
  CR's rounds, its shares and the receipt read them as they read local rows.
- The CR's line in `cost` and `status` reads `at least $4.10 (Mac, figures of 14:32)`. It stays "at
  least" after the hand-back, since what the Driver spends to end its turn is not seen.
- With no figures at all the part is `unknown: a Driver's thread: no figures from Mac`, as for any
  thread that cannot be read: never $0.00, never a guess.
- `close` needs no `--unpriced` because of it and is not refused. The closed record keeps the priced
  amount and the cause, with no machine's path.
- The budget rail and its warnings count these figures as they count local ones.

### 3. The context size

`round`, `note` and `phase --note` print the `context:` line from the size received, with the limits
recorded at the Driver's `take`. A Driver elsewhere past `context.maximum` then hands back as the card
says. With no size received: `context: not measured`, as today.

### 4. Hosts

| The Driver's session elsewhere | Result |
|---|---|
| T3 Code, on the Claude provider | priced |
| T3 Code, on another provider | `unknown: … no transcript chantier reads`, as on the main machine |
| Not on T3 Code | no Driver is started there; nothing is sent |

### 5. Rules and documents

- `AGENTS.md`, "no setup" bullet: the commands that read T3 Code's store and transcripts gain
  `round`, `gate`, `ship` and `handback` of a Driver elsewhere, on its own machine, read-only, and the
  sending of figures to the Board, with what they hold and do not hold.
- `CONSTITUTION.md`: "Fifth exception" (the figures as an argument of `cli.run`), and a new section
  "The cost of a Driver on another machine": what is read there, what is sent, what the Board keeps.
  Reason to cite: the user's answers Q6 and Q52, with no measured cost.
- `docs/costs.md` (what counts, "at least", the time of the figures), `docs/server-api.md` (the
  argument), `docs/proofs/t3code.md` (C8).
- Topic `remote-driver`: one line on what the cost line means.

## Out of scope

- Reading a machine's store from the Board, or keeping a copy of a transcript.
- A last read after the Driver's end, and any wait or refusal for missing figures.
- The spend of a provider whose transcripts chantier does not read today.
- The Chief of Staff's or the Foreman's session elsewhere.
- Any change of the prices, or of how the main machine's own threads are read.

## Evidence

`tests/` in-process, with made-up stores (`t3_world.py`) and transcripts on two configuration folders.

- **C1**: a Driver elsewhere with two workers is priced on its CR's line at the same amount as the same
  store read on the main machine.
- **C2**: what is sent holds only the listed fields. A transcript with a marked sentence, a path and a
  title in it sends none of the three.
- **C3**: a thread sent twice counts once, with the later figures. Two machines on one CR, after a move,
  both count.
- **C4**: `at least` and the time of the last figures are on the line, during the CR and after its
  hand-back. With no figures the part is unknown and nothing reads $0.00.
- **C5**: a store that is missing, locked or not as expected: the `round` is recorded, and the cause
  shows in `cost`.
- **C6**: `close` and `pause` pass with last figures older than the hand-back, and with none; no machine
  path is in the closed record.
- **C7**: the `context:` line shows the size sent, and its ending past the maximum. Without a size it is
  `not measured`. The budget rail stops a round when these figures pass the budget.
- **C8**: a real read on another machine: on mediacenter, once prepared for
  `run-drivers-on-other-t3-code-environment`, a real Driver's or a small `delegate_task` thread's
  figures reach a throwaway Board and match `cost` run there locally on the same thread. If it cannot
  be done, the PR says `UNVERIFIED`. It needs the user's yes at that time.
- **C9** (scenario, the second machine's unit): the CR's line carries the figures sent, with a made-up
  store.
- **C10**: the PR's `check` and `eval-dry-run` jobs, `just scenario (ubuntu-latest)`, and the Windows
  run of `scenario` by the batch's shape. `just mod` is not owed.

## Questions for the Chief of Staff

None.
