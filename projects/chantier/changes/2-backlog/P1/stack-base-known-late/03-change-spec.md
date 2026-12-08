# A stacked CR is told its chain base before it pays checks on another

## Goal

In a stack batch, a Driver learns from a printed line, at its own next command, that its head is not
on the CR below, and not only from `ship`'s refusal after the check, CI and long gate have run.
Before its first push it is told which base to rebase onto, and `gate` says when the head it runs on
is not on the chain.

The first half of the request ("told the chain base before its first push") holds only for a CR that
`stack` has placed, or that has a live start branch. For any other CR the record cannot name the
base yet, and chantier says so.

These are printed lines. No new refusal: `ship`'s and `stack --out-of-draft`'s refusals stay as
they are, and they stay the only ones.

## What was seen (batch-33, CR-516, CR-561, CR-562)

The base also changes while the CR is worked. CR-516 pushed and shipped on the default branch, which
was then its recorded base. Twenty minutes later the stack driver's `stack <crs>` placed it above
CR-528, and about a minute after that its next `ship` was refused. CR-561 and CR-562 were refused
the same way. CR-561 had run its long gate three times at the refused head (the last one passing),
and the rebase voided that pass. So the line prints whenever the record and the head disagree, not
only before the first push.

## What changes

Paths are under `skills/chantier/scripts/cli/src/chantier/` unless said otherwise.

### 1. One read of "the head is not on the chain" (`commands/chain_check.py`)

A read-only function gives, for a CR and its worktree's `HEAD`, one line or nothing. It uses the
same rule as `ship`'s `refuse_off_chain` (`stack_chain.chain_below`, the recorded head of the CR
below, `landed_of`), never a copy of it, so the line and the refusal cannot disagree.
`refuse_off_chain` reads through it or shares its core; its refusal texts do not change.

It gives a line only in a stack batch, for a `working` CR whose worktree exists, and nothing when
the head holds the recorded head of the CR below. The three cases are `ship`'s:

- the head lacks it:
  `off chain: head <sha7> lacks <below>'s head <rec7>: rebase onto <below's branch> at your rebase
  step, before the long gate and the push (ship refuses it) (help retake-stack)`
- the head already holds the remote tip of the branch below, and that tip is past the recorded head:
  `off chain: <below>'s branch moved since its last ship (<rec7> -> <tip7>): it ships first; ship
  refuses until then (help retake-stack)`
- the recorded head of the CR below is absent from the clone (`HEAD` was read, git does not have
  that commit):
  `off chain: git cannot read <below>'s head <rec7>: fetch (help retake-stack)`

Only that absence prints the third line. Any other git or journal read that fails (no worktree,
`HEAD` unreadable, git failing for another reason, the journal unreadable) gives no line and never
fails the command that asked.

The prefix is `off chain:`, not `base:`, which `take` and `handoff` already use for another line.

The read fetches nothing, records nothing, renews no lease and calls no forge.

### 2. Where the `off chain:` line prints

- `gate <cr> <name>...` (`commands/gate.py`), run form only, not `--stop` or `--first`:
  - when its first command is about to start (after any wait for a slot, on the record read then),
    the line goes to the output at once and into the gate log;
  - at the end, read again on the current record, the line is among the printed lines, on a pass
    and on a failure. The stack may have moved during the run.
  - The gate runs as asked. Its exit code, its events and what counts as a pass do not change.
- `push <cr>` (`commands/push.py`), the CR's own push (not `--unit stack` or a QA order's): after
  the `pushed` line, before the Driver opens or ships the PR.
- `round`, `note` and `phase` (`commands/driver.py`, `commands/driver_notes.py`): one more line in
  their output. A CR placed in the stack while it works hears of it there.

When the head is on the chain, none of these commands prints an `off chain:` line.

### 3. The base told at the rebase (`commands/driver_notes.py`)

`phase <cr> rebase`, for a CR of a stack batch's chain (`commands/forge_base.py`, `is_stacked`),
prints one of:

- for a CR that `stack` has placed, or whose start branch is live (`stacks.py`, `_live_start`, with
  the merges `landed_of` reads): `chain base: <ref>`;
- for any other CR of the chain: `not placed yet: the base may change`, and no ref.

`<ref>` is the ref of the CR's place alone, read from the record now (`commands/facts.py`,
`_place_base`, written as `commands/stack_rows.py` `branch_ref` writes it). It does not go through
`_base_of`: no forge read and no `; PR on ...` tail. A read that fails prints no line and `phase`
succeeds.

### 4. `next` advises the rebase first (`core/driver_steps.py`, `status/advice.py`)

A step between `dirty` and `gate`, not done while the read of part 1 gives a line. It has one
wording per case, each followed by what the step needs to be understood:

- head lacking the recorded head:
  `rebase onto <below's branch> (the head lacks <below>'s head <rec7>)`;
- the CR below has not shipped its new head: `wait for <below>'s ship`;
- recorded head unreadable: `fetch (git cannot read <below>'s head <rec7>)`, never a rebase.

`Step` holds two wordings today; it takes the third in whatever form keeps the steps data only.

So `next <cr> --lease <n>` and the `next:` lines of `round`, `gate`, `push`, `ship` and `verdict`
no longer send a Driver to a long gate or a push that `ship` would refuse. A Driver in the middle of
a round is still told to finish and commit it: the step comes after `in-round` and `dirty`. As every
step, it only advises.

### 5. `stack <crs>` prints the ready-made rebase message (`commands/delivery.py`)

After `stack <crs>` has recorded the order, for each CR it named that is `working` and whose
worktree head lacks the recorded head of the CR now below it (the first case of part 1, read on the
record just written), one more line after `stack order: ...`:

`send to the steering session: [foreman→driver <cr>] note rebase: stacked on <below>`

`<below>` is the CR's id, as in the same note elsewhere (`commands/carries.py`). Nothing is printed
for the other two cases (a rebase is not what is due), for a CR that holds the head, for a CR that
is not `working`, or when the read fails. `stack` refuses nothing new, sends nothing and records
nothing more; `stack` with no CR, `--draft` and `--out-of-draft` are unchanged.

### 6. Cards (`skills/chantier/references/`)

- `topics/cr-ship.md`, the bullet that begins "Then `rebase`": one added clause, and no other
  rewording, so that it holds with or without the edit of that bullet by CR-588 `ci-is-the-gate`:
  `phase <cr> rebase --lease <n>` comes first, and a `chain base:` it prints replaces the base
  `take` printed, for the rebase and for the PR.
- `topics/retake-stack.md`:
  - an `off chain:` line means what the matching `ship` refusal means; when it says to rebase, the
    rebase is at the Driver's rebase step, once the round is committed, as `next` advises;
  - in the first bullet, the cases that allow rebasing onto the branch below ("a note or a `ship`
    refused `branch not based on`") gain "an `off chain:` line".
- `topics/stack-restack.md`, the bullet "Who moves a branch": a `[foreman→driver <cr>]` line that
  `stack` prints is passed on to the steering session
  (`$CHANTIER host driver-messages-steering-direct`), which sends it to the CR's Driver.
- `topics.json`: the `retake-stack` trigger gains an `off chain:` line.
- `scripts/cli/tests/test_help_topics.py`: the size figures of the topics that grow (`cr-ship`,
  `retake-stack`, `retake`, `stack-restack`, and any other that includes them) change in this PR.

No change to `cr-driver.md`, to the floor or to the agent files.

## Decisions of `02-answers.md`

- Scope: the filed request. The Driver is told the chain base before its first push (parts 3 and 4)
  and `gate` says when the head is not on it (parts 1 and 2).
- Guide, do not constrain: printed lines and `next` advice, no new refusal.
- `gate` off the chain ("Tourner et le dire"): it says so and runs (part 2).
- Series batches ("Stack seulement"): stack batches only.
- Ready-made message at `stack <crs>` ("Oui, afficher"): part 5.
- A CR `stack` has not placed ("Le dire"): `chain base:` only for a placed CR or a live start
  branch, else `not placed yet: the base may change`; the Goal says the limit (part 3).
- `off chain:` read mid-round ("À son étape rebase"): the Driver rebases once the round is
  committed; the card says what the line means and adds it to the cases that allow a rebase
  (parts 1, 4 and 6).

## Out of scope

- Any change to how a base is chosen (`stacks.py`: `stack_start`, `stack_base`, `start_on_for`) or
  to the order of a stack. Nothing predicts a later place.
- The base `take` prints on its `worktree:` line, and the inbox item
  `take-prints-the-old-worktree-base-after-` (the old base printed after a reorder).
- `ship`'s and `stack --out-of-draft`'s refusals and the carry rules.
- Series and parallel batches.
- Any message sent by chantier itself.
- A Driver that runs no command, in a stack where `stack <crs>` is not run again after the CR below
  moved, learns it only from the refusal at `ship`.

## Evidence

Tests in `skills/chantier/scripts/cli/tests/`, few and parametrized, on a prepared stack
(`stack_world.py`), beside `test_stack_chain.py`, `test_next_advice.py` and the gate tests:

1. Head lacking the recorded head of the CR below: `gate`, `push`, `round`, `note` and `phase` each
   print the `off chain:` line naming that CR, head and branch; `gate` has it in its log and keeps
   its exit code and its `pass` event; `ship` at the same state still refuses with its text of today.
2. The moved-branch case prints its own words. A recorded head absent from the clone prints the
   third line.
3. Head on the chain, a series batch, a parallel batch: no `off chain:` line from any of these
   commands.
4. A CR placed by `stack` after its first `ship` (the CR-516 order of events): the next `note`
   prints the line.
5. The stack moving during a gate: the line is absent at the start and printed at the end.
6. `phase <cr> rebase`: a placed CR and a CR with a live start branch print `chain base:` with the
   branch of the CR below; after `stack` reorders, the ref is the branch of the CR now below in the
   recorded order; the output holds no `; PR` tail and no forge is called; any other CR of the chain
   prints `not placed yet: the base may change`.
7. `next <cr>`: the rebase step before the gate step; the wait words; the fetch words for an
   unreadable head; nothing once rebased; the in-round and dirty words unchanged before them.
8. Any other failing git or journal read gives no line and the command succeeds.
9. `stack <crs>` placing a `working` CR above a head it does not hold prints the message line naming
   both CRs and records the order as today; no such line for a CR that holds the head, a `ready` CR,
   or the moved-branch case.

Cards: the shipped `cr-ship.md`, `retake-stack.md`, `stack-restack.md` and `topics.json` read as in
part 6 at the head under test; `test_help_topics.py` passes with the new figures.

Gates (AGENTS.md): `just check`, `just eval-dry-run` (change under the CLI's `src/`), the CI job
`just scenario (ubuntu-latest)` green at the PR's head, and the local long gate `scenario` as the
batch's mode asks. No host or default matrix: the lines depend on neither. `hooks/`, `types/` and
the web client are not touched.

## Open questions for the Chief of Staff

1. Part 5: `stack <crs>` is run by the stack driver, and the ready-made message is the steering
   session's to send. Written: the line says `send to the steering session: ...` and the
   `stack-restack` card has the stack driver pass it on. The other choice is the printed line alone,
   with no card change, which reaches the working Driver only if the stack driver passes it on
   unasked. Keep as written?
