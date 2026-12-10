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

All code paths under `skills/chantier/scripts/cli/src/chantier/`; cards under
`skills/chantier/references/`; tests under `skills/chantier/scripts/cli/tests/`.

- `core/leases.py`, `unit_for`: maps a `--lease` number to the stack's unit when the CR is in the
  chain and the stack lease (not ended) has that number. `verdict`, `wait`, `log` and `handoff` go
  through it. `ship` (`commands/delivery.py`, `leases.require` then `leases.claim(b, c.id, …)`) and
  `gate` (`commands/gate.py`, `leases.renewed_in_session(repo, batch, c.id, …)` and
  `_record_step`) do not: they claim `c.id` directly, so a stack number meets the CR's own lease
  and `leases.lost` answers `claim lost: <cr> was taken again (lease k) at HH:MM; stop now` (or
  `<cr>'s lease n ended`), exit 3. The same holds for `round`, `handback`, `note`, `phase`
  (`commands/driver.py`, `commands/driver_notes.py`) and the release commands
  (`commands/release.py`).
- Lease numbers are counted per unit (`leases.start`, `old.n + 1 if old else 1`): a CR's ended
  lease and the live stack lease often carry the same number. So a number can be at once the
  CR's own ended lease (its old Driver's) and the stack's live one.
- The stack driver's ship of a handed-back CR is meant to run with **no** `--lease`
  (`leases.require(..., ended_ok=True)`: the CR's lease ended at its hand-back), and its gate too
  (`gate` takes `required=False`), and its `note` (`driver_notes.py`, `required=False`;
  `topics/stack-checks.md` has it run `note <cr> "gaps: …"`). Nothing tells it so: the lease
  line `take stack` prints (`commands/driver.py`, `stack_block`, `lease: stack <n> (pass --lease
  <n> on stack <crs>, …)`) and the cards' `Lease:` line (`topics/stack-gate.md`,
  `stack-gate-t3code.md`) list where the number goes, not where it does not.
- `commands/agents.py`, `_end_live_lease`: `agents set stack -` ends the stack lease only when it
  is live; a not confirmed one "stays, for the host check and `--reclaim`". `_take_stack` refuses
  whenever a stack agent is recorded (`d.stack_agent`), with or without `--reclaim`, then calls
  `leases.check_free(repo, d, "stack", reclaim)`, which refuses a not confirmed lease (`check
  with the host that its Driver ended, then take stack --reclaim --epoch <n>`, exit 3).
- The route the texts name for a stale stack lease cannot be run: `status/due.py`, `_reclaims`,
  lists the stack only while a stack agent is recorded and advises
  `leases.reclaim_command("stack", …)` = `take stack --reclaim --epoch <n>`, which `_take_stack`
  refuses in that very state; `leases._late_ship_tail`'s not-confirmed text for `stack` (the
  refused `stack`/`forge-stack` with no `--lease`) names the same command; and
  `topics/lease-steering.md`, the `lease not confirmed` line, says `the stack: take stack
  --reclaim`.

## What changes

### 1. A stack number on a CR's command: its own refusal

In `core/leases.py`, the one claim path (`claim`, through `lost` or beside it) of a command whose
unit is a CR, and `renewed_in_session` for `gate`: when the number given is not the CR's current
live claim (another number, or the CR's lease ended) and the batch's stack lease is not ended,
has that number and the CR is in the chain, the command is refused with a text of its own:

- exit `EXIT_PRECONDITION` (the code of `needs --lease <n>`), not `EXIT_CONFLICT`;
- nothing recorded, the stack lease not renewed;
- by case:
  - **The number is the stack's only** (the CR's own lease has another number): no `claim lost`,
    no `stop now`. The text says the number is the stack's and names the form with no `--lease`:
    - `ship`: `ship <cr>: lease <n> is the stack's, not <cr>'s: run `ship <cr> <pr link>` with no
      --lease (nothing recorded; `help lease`)`;
    - `gate`: `gate <cr>: lease <n> is the stack's, not <cr>'s: run `gate <cr> <name>…` with no
      --lease (nothing recorded; `help lease`)`;
    - `note`: the same, `run `note <cr> …` with no --lease` (finding 2: the stack driver runs
      `note`, so it gets the same refusal as `ship` and `gate`, not the Driver-only text).
  - **The number is both the CR's own ended lease and the stack's live one** (finding 1): one
    refusal says both: `<cr>`'s lease `<n>` ended: if it was yours, stop at once, nothing
    recorded; if you are the stack driver, run `<the form with no --lease>`. The old Driver's
    instruction to stop (`topics/lease.md`, "Stop at once"; `topics/restart.md`) is kept in the
    text, before the stack driver's form.
  - **The CR's own lease is live** (a Driver works on it): the tail says so instead of the form:
    `<cr>'s lease <k> is live: its Driver runs it` (the stack driver does not move a `working`
    CR, `stack-driver.md`).
  - **Any other CR command** (`round`, `handback`, `phase`, a release command): `lease <n> is
    the stack's: `<what>` is <cr>'s Driver's; the stack's number goes on the stack's commands
    (`stack`, `forge-stack`, `push <cr> --unit stack`, `lease stack`, among others)`. The list is
    stated as not exhaustive (finding 6: `verdict`, `wait`, `log`, `handoff`, `msg steering --cr
    stack` and `next stack` take it too); with the both-numbers case above, the stop clause comes
    first.

  The exact wording is the coder's, within these facts; every command it names must exist
  (`tests/test_refusal_gate.py` checks that).
- `ship`, `gate` and `note` keep refusing; they do not start accepting the stack's number (the
  answer asks for the refusal to name the command, not for a new form).
- A number that is neither the CR's nor the stack's stays `claim lost` as today; the CR's own
  current live number is accepted as today.

`commands/access.py`, `_lease_lost`: for a `working` CR in the chain given the stack's number,
it says the number is the stack's (`lease <n> is the stack's, not <cr>'s`), not `claim lost`, so
`access <cr> --lease <n>` agrees with the refusal. A handed-back CR keeps today's
`push: refused: <cr> is <status>` line, which `_push_lines` prints before `_lease_lost` runs
(finding 4).

### 2. The stack driver is told where its number does not go

- `commands/driver.py`, `stack_block`'s `lease:` line: adds that `ship <cr>`, `gate <cr>` and
  `note <cr>` run with no `--lease`.
- `topics/stack-gate.md` and `stack-gate-t3code.md`, the `Lease:` line: the same clause, a few
  words.
- `topics/lease.md` (the topic the new refusals point to with `help lease`, finding 5): one clause
  for this refusal: a CR's command given the stack's number is refused with what to run; the
  stack driver runs `ship`, `gate` and `note` of a CR with no `--lease`; an old Driver whose own
  ended number it was stops as for `claim lost`.

### 3. A stale stack lease is taken over with no `--reclaim`

- `commands/agents.py`: `agents set stack -` ends the stack lease whether it is live or not
  confirmed. The steering session records `-` only after the host showed the stack driver ended
  (`help lease-steering`): that record is the host check. CRs and QA orders keep today's rule
  (writer's question 1: the stack only).
- `commands/driver.py`, `_take_stack`: with no stack agent recorded (already required there), a
  not confirmed stack lease is taken over with no `--reclaim`: it is ended and logged `reclaim`
  with its number and state `not confirmed`, as `leases.reclaim` does today, and the new lease is
  its number plus one. The risk that a driver the steering session started but did not yet record
  (`agents set stack <id>`) is still running on a late lease is accepted (writer's question 2):
  its next command reads `claim lost` and it stops. A **live** stack lease is still refused as
  today.
- The texts for a stale stack lease with a stack driver still recorded (finding 3) name the route
  that runs: once the host shows the stack driver ended, `agents set stack - --epoch <n>`, then
  `take stack --epoch <n>`; `take stack --reclaim` is named only for a **live** lease, on the
  user's word. This changes:
  - `core/leases.py`, `reclaim_command("stack", …)` (used by `_reclaims`, `_late_ship_tail` and
    `check_free`) or its callers for the stack, so that `status/due.py` `_reclaims`' due line and
    the not-confirmed tail of `_late_ship_tail` for `stack` read `agents set stack - --epoch <n>`
    then `take stack --epoch <n>`;
  - `check_free`'s live refusal for the stack keeps `take stack --reclaim …` "only on the user's
    word" (already so);
  - `topics/lease-steering.md`, the `lease not confirmed` line: the stack's case reads `the
    stack: agents set stack - --epoch <n>, then take stack --epoch <n>` (no `--reclaim`); the line
    `take --reclaim of a live lease only on the user's word` stays.
  - `topics/direct-mode-switch.md` step 8 already restarts the stack driver by `agents set …
    -` then `take stack --note …` with no `--reclaim`: checked, changed only if it says otherwise.

## Decisions (02-answers.md)

- stack-lease-Q1: both faults are corrected in this CR: the stale stack lease needs no forced
  take-over (part 3), and the refusal on a stack lease passed to `ship` or `gate` names the
  command to run (parts 1 and 2).
- Finding 1 (settled): one refusal says both, the CR's lease `<n>` ended, stop if it was yours,
  and, for the stack driver, the form with no `--lease` (part 1, the both-numbers case).
- Finding 2 (settled): `note <cr> --lease <stack n>` refuses as `ship` and `gate`, naming `note
  <cr> …` with no `--lease` (part 1).
- Finding 3 (settled): once the host shows the stack driver ended, `agents set stack - --epoch
  <n>` then `take stack --epoch <n>`; `take stack --reclaim` named only for a live lease on the
  user's word (part 3).
- Writer's question 1 (settled): only the stack; `agents set <cr>|O-k -` keeps today's rule.
- Writer's question 2 (settled): the risk of taking over a driver not yet recorded is accepted.
- Findings 4 to 7 applied (part 1's `access` paragraph, `topics/lease.md` in part 2, the
  not-exhaustive list in part 1, Evidence 5 and 9).
- Destination: the running batch, batch-35.

## Out of scope

- `ship`, `gate` or `note` accepting the stack's number (renewing the stack lease): not asked.
- The not confirmed lease of a CR or a QA order after `agents set <unit> -` (writer's question 1).
- Taking the stack lease only when a stack driver starts (the intake's other idea): part 3 makes
  it unneeded.
- The lease's 10-minute life, `lease hold`, and the watcher's `stack overdue` line.

## Evidence

In-process tests in `skills/chantier/scripts/cli/tests/`, few and parametrized, beside
`test_lease_commands.py` and `test_leases.py`:

1. In a stack batch, a handed-back CR in the chain whose own ended lease has another number than
   the stack's: `ship <cr> <link> --lease <stack n>`, `gate <cr> <name> --lease <stack n>` and
   `note <cr> "…" --lease <stack n>`: exit `EXIT_PRECONDITION`, the text holds `is the stack's`
   and the command's form with no `--lease`, holds neither `claim lost` nor `stop now`; the
   batch's events and the stack lease's `renewed` are unchanged.
2. The same CR whose own ended lease has the stack's number: the refusal holds both the stop
   clause for the old Driver and the stack driver's form with no `--lease`; nothing recorded.
3. The same with the CR's own lease live: the tail names its Driver.
4. `round <cr> --lease <stack n>`: the Driver-only text, which names the stack's commands as not
   exhaustive.
5. A number that is neither the CR's nor the stack's: `claim lost`, exit 3, as today. The CR's
   own current number: accepted, as today.
6. `ship <cr> <link>` with no `--lease` on that handed-back CR: accepted (unchanged; it is the
   form the refusal names).
7. `access <cr> --lease <stack n>` on a `working` CR in the chain: says the number is the
   stack's; on a handed-back CR: `push: refused: <cr> is <status>` as today.
8. `take stack --epoch <n>` with a not confirmed stack lease and no stack agent: accepted with no
   `--reclaim`; the old lease ended, a `reclaim` event with `state: not confirmed`, the new
   lease's number one more. With a live stack lease: refused as today.
9. `agents set stack - --epoch <n>` with a not confirmed stack lease: the lease ends; a following
   `take stack --epoch <n>` is accepted with no `--reclaim`.
10. With a stack agent recorded and its lease not confirmed: `next --epoch`'s due line and the
    refused `stack`/`forge-stack` with no `--lease` name `agents set stack - --epoch <n>` then
    `take stack --epoch <n>`, and no `take stack --reclaim`.
11. `test_refusal_gate.py` passes on the new texts (each command named exists); the
    `test_lease_commands.py` row for a not confirmed stack in `check_free` is kept or moved to
    where the code lands, never deleted without a row that proves part 3.
12. Size figures: the brief figures the tests hold for the stack driver move by the added clause
    only; `test_help_topics.py`'s figures for `stack-gate` (and its t3code variant),
    `lease-steering` and `lease` move by their added words only (finding 7). The pending
    `2-backlog/P1/owed-local-long-gate` CR, also bound for batch-35, edits the same two
    `stack-gate` topics and sets the same figures: whichever of the two lands later sets them
    again on the rebased head.

`just check-changed <base>` green; the long gate `scenario` (this CR changes the CLI and the
cards).

## Open questions for the Chief of Staff

None: the answers of 2026-12-10 settle the critic's findings and the writer's two questions.
