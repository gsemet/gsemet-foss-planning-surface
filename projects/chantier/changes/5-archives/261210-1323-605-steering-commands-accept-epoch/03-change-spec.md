# note, log, handoff and asks accept --epoch

## Goal

The steering session (the Foreman, or the Chief of Staff in direct mode) passes `--epoch <n>` on
its commands. `note`, `log`, `handoff` and `asks` refuse it today with an argparse usage error
(exit 2), so the Foreman of batch-33 lost 4 calls to it, and one note was not recorded until run
again. Wanted (`02-answers.md`, steering-epoch-Q1, the request as filed): every command a steering
session runs accepts `--epoch`.

## What changes

### The parser: four commands take the shared `--epoch`

Each of the four is declared with the `BATCH_EPOCH` scope of
`skills/chantier/scripts/cli/src/chantier/commands/registry.py` (`add_command`) instead of `BATCH`,
so it gets the one shared `--epoch` option, its help text and the `` `--epoch N` before the command
name `` line of its `--help` epilog:

- `note`: `declare/driver.py`, `_register_notes`.
- `log`: `declare/driver.py`, `_register_notes`.
- `handoff`: `declare/facts.py`, `register`.
- `asks`: `declare/batch_status.py`, `register`.

`near_misses.EPOCH_COMMANDS` (`skills/chantier/scripts/cli/src/chantier/near_misses.py`) gains
`asks`, `handoff`, `log` and `note`, kept in alphabetical order, so `--epoch N` before the command
name is moved after it as for the other epoch commands. `handoff <cr> --log --epoch N` keeps its
fold to `log <cr> --epoch N` (`near_misses._folded`), which now parses.

### The handlers: optional, and a stale number is refused

`--epoch` stays optional on all four: a Driver, a worker and the Chief of Staff run them without
it, and nothing they run today changes. No `require_epoch` call is added; no command is turned
into one that needs `--epoch`.

When `--epoch` is given, the number is compared with the batch's Foreman number, as the option's
shared help already states ("stale exits 3"), with the existing functions of
`skills/chantier/scripts/cli/src/chantier/core/batch.py`:

- `note` (`commands/driver_notes.py`, `note`) and `asks` (`commands/batch_status.py`, `asks`), which
  write the record: `check_epoch(b, args.epoch)` inside their `RenderedBatch`, before anything is
  written, so a stale Foreman's note or ask is not recorded (exit 3, `stale Foreman: …`).
- `log` (`commands/driver.py`, `log`) and `handoff` (`commands/facts.py`, `handoff`), which read
  only: `stale_epoch(batch, d.foreman_epoch, args.epoch)` on the record they read, as `next` and
  `judge` do, before printing (exit 3).

A right number changes nothing in what the four commands do or print. `--epoch` and `--lease` on
the same call are each checked as today's code checks them alone; neither is refused for the
other's presence.

### The cards

Two card sentences say `note` takes no `--epoch`; they become true to the new parser without
turning the number into a duty:

- `skills/chantier/references/topics/direct-mode.md`: the parenthesis "`note` carries no
  `--epoch`" is removed.
- `skills/chantier/references/topics/main-checkout.md`: "no `--epoch`, no ask" becomes "no ask".

No other card changes: none tells the steering session to put `--epoch` on these four, and the
change adds no duty. A size figure that a test holds for these two topics is updated to the new
size, downward.

## Decisions (from `02-answers.md`)

- steering-epoch-Q1: the request as filed; no choice was left to the user. Every command a
  steering session runs accepts `--epoch`: the four named are the ones that refused it.
- Spec critic: none (a small defect fix; the tests prove it).
- Destination: the running batch, batch-35.

## Out of scope

- Making `--epoch` required on any of the four, or on any other command.
- Commands outside the four the request names (`order after`, `order note`, `order accept` and
  the others the cards mark "no `--epoch`" keep their parsers; `order` already takes `--epoch`).
- The eval kit's audit (`evals/kit/audit.py`, its `EPOCH_COMMANDS` and `DIRECT_EPOCH_COMMANDS`
  regexes): they name the commands that must carry the number, which this change does not extend.
- Any change to what the four commands print or record with a right number.

## Evidence

Tests in `skills/chantier/scripts/cli/tests/`, in-process, on a prepared batch (the `leased`
fixture of `test_near_misses.py` or its like):

1. `test_near_misses.py::test_the_epoch_commands_are_the_parsers` passes with the four added to
   `EPOCH_COMMANDS` (the parser and the list agree).
2. `test_near_misses_help.py::test_help_says_where_the_epoch_goes_on_every_epoch_command` passes
   for the four (their `--help` names the before-the-name form).
3. `test_an_epoch_before_the_command_is_read_and_one_before_handoff_is_refused` is rewritten: with
   the batch's right number, `--epoch 1 handoff <cr>` and `handoff <cr> --epoch 1` exit 0; the
   test's name says so.
4. One parametrized test over `note <cr> <text>`, `log <cr>`, `handoff <cr>` and `asks` (and
   `asks <text>`): with the right number each exits 0 (the note and the ask are recorded); with a
   stale number each exits 3 with `stale Foreman`, and the record holds no new note or ask;
   without `--epoch` each exits 0 as today.
5. `handoff <cr> --log --epoch 1` exits 0 and prints the CR's events (the fold reaches `log`).
6. `just check` green on Linux, macOS and Windows; `just test` stays within its time bound.

## Questions for the Chief of Staff

1. A stale `--epoch` on these four exits 3, the shared option's contract (its help says "stale
   exits 3") and what every other epoch command does. On the two read-only ones (`log`,
   `handoff`), a stale Foreman then loses a read it could have made. Keep exit 3 on all four, or
   accept and ignore the number on `log` and `handoff`?
