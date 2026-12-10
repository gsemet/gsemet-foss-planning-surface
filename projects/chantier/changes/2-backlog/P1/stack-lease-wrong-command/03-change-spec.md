# Stack lease: a clear refusal on ship/gate, no forced take-over

## Goal

Two faults of the stack's lease, both from real batches, corrected together (stack-lease-Q1, « Les deux »):

1. **The misleading refusal.** A stack driver passes its stack lease number to a CR's `ship` or
   `gate` and reads `claim lost: … stop now`. The words say its claim is gone; it is not: the
   number is simply the stack's, and these two commands check it against the CR's own lease. In
   batch-33 the stack driver read this three times (leases 13, 18, 19; events.jsonl 2952, 3487,
   3499) and each time went on by its own judgement that its lease was live. Wanted: the refusal
   says the number is the stack's and names the form to run.
2. **The stale stack lease that needs a forced take-over.** In a stack batch the stack lease went
   stale three times while no stack driver ran (markdown-okf-schema-studio batch-09 retro, chantier
   0.15.1, merged into this CR on 2026-12-10). Each time `take stack` was refused until
   `--reclaim`, and the first time it took an answer from the Chief of Staff. Wanted: a stack lease
   that no stack driver holds is taken over by the next `take stack` with no `--reclaim` and no ask.

## Where the faults come from (read at main, 511b6e37)

All paths under `skills/chantier/scripts/cli/src/chantier/`.

- `core/leases.py`, `unit_for`: maps a `--lease` number to the stack's unit when the CR is in the
  chain and the stack lease (not ended) has that number. `verdict`, `wait`, `log` and `handoff` go
  through it. `ship` (`commands/delivery.py`, `leases.require` then `leases.claim(b, c.id, …)`) and
  `gate` (`commands/gate.py`, `leases.renewed_in_session(repo, batch, c.id, …)` and
  `_record_step`) do not: they claim `c.id` directly, so a stack number meets the CR's own lease
  and `leases.lost` answers `claim lost: <cr> was taken again (lease k) at HH:MM; stop now` (or
  `<cr>'s lease n ended`), exit 3. The same holds for `round`, `handback`, `note`, `phase`
  (`commands/driver.py`, `commands/driver_notes.py`) and the release commands
  (`commands/release.py`).
- The stack driver's ship of a handed-back CR is meant to run with **no** `--lease`
  (`leases.require(..., ended_ok=True)`: the CR's lease ended at its hand-back), and its gate too
  (`gate` takes `required=False`). Nothing tells it so: the lease line `take stack` prints
  (`commands/driver.py`, `_take_stack`'s block, `lease: stack <n> (pass --lease <n> on stack
  <crs>, …)`) and the cards' `Lease:` line (`references/topics/stack-gate.md`,
  `stack-gate-t3code.md`) list where the number goes, not where it does not.
- `commands/agents.py`, `_end_live_lease`: `agents set stack -` ends the stack lease only when it
  is live; a not confirmed one "stays, for the host check and `--reclaim`". `_take_stack` then
  calls `leases.check_free(repo, d, "stack", reclaim)`, which refuses a not confirmed lease
  (`check with the host that its Driver ended, then take stack --reclaim --epoch <n>`, exit 3).
  `_take_stack` already refuses while a stack agent is recorded (`d.stack_agent`), so at that
  point no stack driver is on the record.

## What changes

### 1. A stack number on a CR's command: its own refusal

In `core/leases.py`, the one claim path (`claim`, through `lost` or beside it) of a command whose
unit is a CR: when the number given is not the CR's current lease (or that lease ended), and the
batch's stack lease is not ended and has that number, the command is refused with a text of its
own, not `claim lost`:

- exit `EXIT_PRECONDITION` (the code of `needs --lease <n>`), not `EXIT_CONFLICT`;
- no `claim lost`, no `stop now`;
- nothing recorded, the stack lease not renewed;
- the text says the number is the stack's and names the form to run, by command:
  - `ship`: `ship <cr>: lease <n> is the stack's, not <cr>'s: run `ship <cr> <pr link>` with no
    --lease (nothing recorded; `help lease`)`;
  - `gate`: `gate <cr>: lease <n> is the stack's, not <cr>'s: run `gate <cr> <name>…` with no
    --lease (nothing recorded; `help lease`)`;
  - when the CR's own lease is live (a Driver works on it), the tail says so instead of the
    form: `<cr>'s lease <k> is live: its Driver runs it` (the stack driver does not move a
    `working` CR, `stack-driver.md`);
  - any other CR command (`round`, `handback`, `note`, `phase`, a release command): `lease <n> is
    the stack's: `<what>` is <cr>'s Driver's; the stack's number goes on `stack`, `forge-stack`,
    `push <cr> --unit stack` and `lease stack``.

  The exact wording is the coder's, within these facts; every command it names must exist
  (`tests/test_refusal_gate.py` checks that).
- `ship` and `gate` keep refusing; they do not start accepting the stack's number (the answer
  asks for the refusal to name the command, not for a new form).
- A number that is neither the CR's nor the stack's stays `claim lost` as today; the CR's own
  current number is accepted as today.

`commands/access.py`, `_lease_lost`: for the same case, it says the number is the stack's
(`lease <n> is the stack's, not <cr>'s`), not `claim lost`, so `access <cr> --lease <n>` agrees
with the refusal.

### 2. The stack driver is told where its number does not go

- `commands/driver.py`, `_take_stack`'s `lease:` line: adds that `ship <cr>` and `gate <cr>` run
  with no `--lease`.
- `references/topics/stack-gate.md` and `stack-gate-t3code.md`, the `Lease:` line: the same
  clause, a few words.

### 3. A stale stack lease is taken over with no `--reclaim`

- `commands/agents.py`: `agents set stack -` ends the stack lease whether it is live or not
  confirmed. The steering session records `-` only after the host showed the stack driver ended
  (`help lease-steering`): that record is the host check. CRs and QA orders keep today's rule
  (open question 1).
- `commands/driver.py`, `_take_stack`: with no stack agent recorded (already required there), a
  not confirmed stack lease is taken over with no `--reclaim`: it is ended and logged `reclaim`
  with its number and state `not confirmed`, as `leases.reclaim` does today, and the new lease is
  its number plus one. A **live** stack lease is still refused as today (`agents set stack -`
  ends it; `take stack --reclaim` only on the user's word).
- `status/due.py`, `_reclaims`: unchanged in behaviour (it already lists the stack only while a
  stack agent is recorded); its text for the stack stays true.
- `references/topics/lease-steering.md`, the `lease not confirmed` line: the stack's case reads
  that a stale stack lease with no stack driver recorded is taken by `take stack` with no
  `--reclaim`; `take stack --reclaim` stays for a recorded driver's stale lease after the host
  check. `references/topics/direct-mode-switch.md` step 8 is checked for the same words and
  changed only if it says otherwise.

## Decisions (02-answers.md)

- stack-lease-Q1: both faults are corrected in this CR: the stale stack lease needs no forced
  take-over (part 3), and the refusal on a stack lease passed to `ship` or `gate` names the
  command to run (parts 1 and 2).
- Destination: the running batch, batch-35.

## Out of scope

- `ship` or `gate` accepting the stack's number (renewing the stack lease): not asked.
- The not confirmed lease of a CR or a QA order after `agents set <unit> -` (open question 1).
- Taking the stack lease only when a stack driver starts (the intake's other idea): part 3 makes
  it unneeded.
- The lease's 10-minute life, `lease hold`, and the watcher's `stack overdue` line.

## Evidence

In-process tests (`tests/`), few and parametrized, beside `tests/test_lease_commands.py` and
`tests/test_leases.py`:

1. In a stack batch, a handed-back CR in the chain, `ship <cr> <link> --lease <stack n>` and
   `gate <cr> <name> --lease <stack n>`: exit `EXIT_PRECONDITION`, the text holds `is the stack's`
   and the command's form with no `--lease`, holds neither `claim lost` nor `stop now`; the
   batch's events and the stack lease's `renewed` are unchanged.
2. The same with the CR's own lease live: the tail names its Driver.
3. A number that is neither the CR's nor the stack's: `claim lost`, exit 3, as today. The CR's
   own current number: accepted, as today.
4. `ship <cr> <link>` with no `--lease` on that handed-back CR: accepted (unchanged; it is the
   form the refusal names).
5. `access <cr> --lease <stack n>`: says the number is the stack's.
6. `take stack --epoch <n>` with a not confirmed stack lease and no stack agent: accepted with no
   `--reclaim`; the old lease ended, a `reclaim` event with `state: not confirmed`, the new
   lease's number one more. With a live stack lease: refused as today.
7. `agents set stack - --epoch <n>` with a not confirmed stack lease: the lease ends.
8. `tests/test_refusal_gate.py` passes on the new texts (each command named exists); the
   `test_lease_commands.py` row for a not confirmed stack in `check_free` is kept or moved to
   where the code lands, never deleted without a row that proves part 3.
9. The brief size figures the tests hold for the stack driver move by the added clause only.

`just check-changed <base>` green; the long gate `scenario` (this CR changes the CLI and the
cards).

## Open questions for the Chief of Staff

1. Should `agents set <cr>|O-k -` also end a **not confirmed** lease (as part 3 does for the
   stack), so a CR's or a QA order's stale lease needs no `--reclaim` after the steering session
   recorded the end? The answer covers the stack only; this spec keeps the others as today.
2. Part 3 takes over a not confirmed stack lease when no stack agent is recorded. If the
   steering session ran `take stack`, started a driver and did not yet record it (`agents set
   stack <id>`), that driver could still run while its lease is only late; the takeover ends its
   lease, so its next command reads `claim lost` and it stops. Is that risk accepted, or should
   only the `agents set stack -` change apply, a stale lease with no agent ever recorded still
   needing `--reclaim`?
