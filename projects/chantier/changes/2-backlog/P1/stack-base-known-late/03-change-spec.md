# A stacked CR is told its chain base before it pays checks on another

## Goal

In a stack batch, a Driver learns that its head is not on the CR below from a printed line, at its
own next command, and not only from `ship`'s refusal after the check, CI and long gate have run.
Before its first push it is told which base to rebase onto, and `gate` says when the head it runs
on is not on the chain.

These are printed lines. No new refusal: `ship`'s and `stack --out-of-draft`'s refusals stay as
they are, and they stay the only ones (`02-answers.md`: guide the agent, do not constrain it).

## What was seen (batch-33, CR-516, CR-561, CR-562)

The base is not only learned late at the start: it also changes while the CR is worked. CR-516
pushed and shipped on the default branch, which was then its recorded base. Twenty minutes later
the stack driver's `stack <crs>` placed it above CR-528, and about a minute after that its next
`ship` was refused. CR-561 and CR-562 were refused the same way. CR-561 had run its long gate three
times at the refused head (the last one passing), and the rebase voided that pass. So the line must
print whenever the record and the head disagree, not only before the first push.

## What changes

All paths are under `skills/chantier/scripts/cli/src/chantier/` unless said otherwise.

### 1. One read of "the head is not on the chain" (`commands/chain_check.py`)

A read-only function gives, for a CR and its worktree's `HEAD`, one line or nothing. It uses the
same rule as `ship`'s `refuse_off_chain` (`stack_chain.chain_below`, the recorded head of the CR
below, `landed_of`), never a copy of it, so the line and the refusal cannot disagree.
`refuse_off_chain` reads through it or shares its core; its refusal texts do not change.

It gives a line only in a stack batch, for a `working` CR whose worktree exists. The three cases,
the same three as `ship`:

- `off chain: head <sha7> lacks <below>'s head <rec7>: rebase onto <below's branch> before the
  long gate and the push (ship refuses it)`
- the head already holds the remote tip of the branch below and that tip is past the recorded head:
  `off chain: <below>'s branch moved since its last ship (<rec7> -> <tip7>): it ships first; ship
  refuses until then`
- git cannot read the recorded head: `off chain: git cannot read <below>'s head <rec7>: fetch`

The prefix is `off chain:`, not `base:`, which `handoff` already uses for another line.

The read fetches nothing, records nothing, renews no lease and calls no forge. A git or journal
read that fails gives no line and never fails the command that asked.

### 2. Where the line prints

- `gate <cr> <name>...` (`commands/gate.py`), run form only, not `--stop` or `--first`:
  - when its first command is about to start (after any wait for a slot, on the record read then),
    the line goes to the output at once and into the gate log;
  - at the end, read again on the current record, the line is among the printed lines, on a pass
    and on a failure. The stack may have moved during the run.
  - The gate runs as asked. Its exit code, its events and what counts as a pass do not change.
- `push <cr>` (`commands/push.py`), the CR's own push (not `--unit stack` or a QA order's): after
  the `pushed` line, before the Driver opens or ships the PR.
- `round`, `note` and `phase` (`commands/driver.py`, `commands/driver_notes.py`): one more line in
  their output. These are the commands a Driver runs between two checks, so a CR placed in the
  stack while it works hears of it there.

When the head is on the chain, none of these commands prints anything new.

### 3. The base told at the rebase (`commands/driver_notes.py`)

`phase <cr> rebase`, for a CR of a stack batch's chain, also prints `chain base: <ref>`: the same
ref the `worktree:` line of `take` and `handoff` ends with (`commands/facts.py`, the CR's place),
read now rather than at the take. It is the base to rebase onto before the first push. An unplaced
CR's base is whatever the record gives it today (the default branch, its start base or its open
dependency's branch).

### 4. `next` advises the rebase first (`core/driver_steps.py`, `status/advice.py`)

A step between `dirty` and `gate`, not done while the read of part 1 gives a line, in a stack batch:

- words: `rebase onto <below's branch> (the head lacks <below>'s head <rec7>)`, then the usual path;
- other words, when the CR below has not shipped its new head: `wait for <below>'s ship`.

So `next <cr> --lease <n>` and the `next:` lines of `round`, `gate`, `push`, `ship` and `verdict`
no longer send a Driver to a long gate or a push that `ship` would refuse. As every step, it only
advises.

### 5. Cards (`skills/chantier/references/topics/`)

- `cr-ship.md`: the rebase before the first push starts with `phase <cr> rebase --lease <n>`,
  which prints the base.
- `retake-stack.md`: one line: an `off chain:` line means what the matching `ship` refusal means;
  act on it at once, and stop a long gate that is running on that head (`gate <cr> --stop`) when it
  says to rebase.

No change to `cr-driver.md`, to the floor or to the agent files.

## Decisions of `02-answers.md`

- The scope is the filed request: tell the Driver the chain base before its first push (parts 3 and
  4), and `gate` says when the head is not on it (parts 1 and 2). Parts 2 and 4 also cover a base
  that changes after the first push, which is what the three cases show.
- Guide, do not constrain: printed lines and `next` advice, no new refusal, no new rail.

## Out of scope

- Any change to how a base is chosen (`stacks.py`: `stack_start`, `stack_base`, `start_on_for`) or
  to the order of a stack. A CR not yet placed by `stack`, with no start base, keeps the default
  branch as its recorded base; nothing predicts a later place.
- `ship`'s and `stack --out-of-draft`'s refusals and the carry rules.
- Series batches (question 2) and parallel batches.
- Messages sent by `stack` or by the steering session to a working Driver (question 3).
- A line cannot reach a Driver that runs no command between the stack's move and its `ship`; the
  refusal remains for that case.

## Evidence

Tests in `skills/chantier/scripts/cli/tests/`, few and parametrized, on a prepared stack
(`stack_world.py`), beside `test_stack_chain.py`, `test_next_advice.py` and the gate tests:

1. Head lacking the recorded head of the CR below: `gate`, `push`, `round`, `note` and `phase` each
   print the `off chain:` line naming that CR, head and branch; `gate` has it in its log and keeps
   its exit code and its `pass` event; `ship` at the same state still refuses with its text of today.
2. The moved-branch case and the unreadable-head case print their own words.
3. Head on the chain, a series batch, a parallel batch: no new line from any of these commands.
4. A CR placed by `stack` after its first `ship` (the CR-516 order of events): the next `note`
   prints the line.
5. The stack moving during a gate: the line is absent at the start and printed at the end.
6. `phase <cr> rebase` prints `chain base:` with the ref `handoff` prints.
7. `next <cr>`: the rebase step before the gate step, the wait words, and nothing once rebased.
8. A failing read gives no line and the command succeeds.

Card checks read the shipped `cr-ship.md` and `retake-stack.md` at the head under test where a
structure test covers them.

Gates (AGENTS.md): `just check`, `just eval-dry-run` (change under the CLI's `src/`), the CI job
`just scenario (ubuntu-latest)` green at the PR's head, and the local long gate `scenario` as the
batch's mode asks. No host or default matrix: the lines depend on neither. `hooks/`, `types/` and
the web client are not touched.

## Open questions for the Chief of Staff

1. When the head is off the chain, should `gate` still run (as written here: it says so and runs),
   or stop before running with a way through (for example a flag to run anyway)? Running anyway
   means a Driver that waits on the command in the foreground reads the line only when the gate
   ends; the saving then comes from `round`, `note`, `phase` and `next` before it.
2. Series batches have the same `ship` refusal. Should they get the same lines? (Written: stack
   only, as the request says.)
3. Should `stack <crs>`, when it places a working CR above a head that CR does not hold, also print
   the ready-made `[foreman→driver <cr>] note rebase: stacked on <below>` message, so that a Driver
   waiting on CI or a gate hears it without running a command? (Written: no.)
