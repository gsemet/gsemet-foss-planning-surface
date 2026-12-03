# The printed watcher line fits its session and names the seat first

## Goal

A session that follows the `watch: not running` line and its card ends up with a running watcher,
Chief of Staff and Foreman alike, or is not told to start one. Eval run 7 (real-foreman, T3 Code,
Windows, 2026-12-03, chantier at 36f7d4b, report
`evals/results/real-foreman-2026-12-03-run7.md`, PR #552) showed two failures:

- **Finding 8.** The first watcher ended with "watch: no seat for <project>, so no board started".
  `open` had printed the `watch: not running` line without saying that the seat comes first. It ran
  after `seat take`.
- **Finding 7.** The Foreman's watcher ended at once with "the seat of <project> is another
  session's now; ended". The Foreman had been given the line worded for the Chief of Staff.

## Causes, from the code and the run

- `not_running_line` (`skills/chantier/scripts/cli/src/chantier/hub/autostart.py`) prints the Chief
  of Staff's line to every session that holds no watcher lock and is not the batch's Foreman. It
  never reads the seat. So it tells a session that cannot start a watcher to start one, and it says
  nothing of the seat when there is none.
- A session is the Foreman only when the batch's `foreman_transcript`, kept to `[A-Za-z0-9-]`,
  equals its own session key (`records_foreman`). In run 7 the Foreman's thread id was
  `mcp:26517da0-...` and the transcript recorded was the bare `26517da0-...` (the report's finding
  2; the Foreman's card asks for `foreman transcript <uuid>`). The run's git folder holds the
  Foreman's watcher lock under the key with the prefix (`mcp26517da0-....lock`). The two never
  matched: the Foreman got the Chief of Staff's line, its watcher ran as a Chief of Staff's, and the
  seat check ended it.

## What changes, area by area

### 1. `foreman transcript` records the session's own id whole

File: `skills/chantier/scripts/cli/src/chantier/commands/seat.py` (`_transcript`).

- When the value given is not this session's own transcript id (`own_transcript`, the host's
  environment variable) and that own id ends with `:` followed by the value, the CLI records the
  own id, whole. The match is exact: the value is everything after one of the own id's `:`. So
  `26517da0-...` given by the thread `mcp:26517da0-...` records `mcp:26517da0-...`.
- Any other value is recorded as given, as today. With no host told or no session id, the value is
  recorded as given and the command does not fail.
- The "already run by transcript" refusal, `foreman_transcript`, `foreman_transcripts`,
  `foreman_claims`, the switch of `steering` and the output line `transcript <id>` all use the
  recorded (whole) id. Repeating the command with the bare id is therefore not refused.
- Everything that reads the recorded id then agrees with the Foreman's own session: the watcher
  (`records_foreman`), `status`'s `foreman watch:` line (`hub/lines.py`) and the audience of a
  Driver's `msg steering` line (`commands/msg.py`). None of those three is changed.

### 2. `not_running_line` reads the seat

File: `skills/chantier/scripts/cli/src/chantier/hub/autostart.py`. Every command that prints the
line today keeps calling this one function (`open`, `seat take`, `take`, `take stack`, `order qa`,
`foreman transcript` on a switch to direct, `status`, plain `next`). The cases, in this order:

| The session | What it is told |
| --- | --- |
| a command run for a client of the surface server (`CHANTIER_VIA_SERVER`) | nothing (unchanged) |
| holds a watcher lock of the project | nothing (unchanged) |
| is the Foreman of the running or paused batch | the Foreman's line (unchanged), whatever the seat |
| has no session key (`none`: a bare terminal, no session id) | the Chief of Staff's line (unchanged) |
| any other, and no seat, a seat with no transcript or an unreadable `seat.json` | the Chief of Staff's line that names the seat first |
| holds the seat | the Chief of Staff's line (unchanged) |
| any other: the seat is another session's | nothing |

The new line, one constant, in this form:

```
watch: not running: for the Chief of Staff, take the seat first (<cli> seat take <session id>), then start in the background: <watch command>; after the user's no, at each user message: <pull command>
```

- `<cli>` is `cli_command(repo)`, `<watch command>` is `watch_command` (with `--stream` where it
  has it today) and `<pull command>` is `pull_command`. `<session id>` stays a placeholder, as in
  the watcher's own "no seat" end line (`hub/watch_lines.py`, `NO_SEAT`).
- It starts with `watch: not running:`, so `cli.py`'s `TAIL` still keeps it last under a cut.
- An unreadable `seat.json` never makes the printing command fail.
- So a Driver, a Griller, a Foreman that has not yet recorded its transcript, a replaced Foreman or
  the Foreman of a closed batch gets no line while another session holds the seat. A Chief of Staff
  session that does not yet hold a seat another session left gets none until its
  `seat take --over` on the user's word, which prints the line.

The module's docstring says these cases.

### 3. Cards

- `skills/chief-of-staff/SKILL.md`, the paragraph "A `watch: not running` line in any output...":
  when the line says to take the seat first, take it (`help seat`), then start the watcher; a line
  `for the Foreman` is only a Foreman's.
- `skills/chantier/references/topics/watcher.md`: the seat comes before the watcher. With no seat
  the line names `seat take`: take the seat, then run the command (`seat take` prints it again). A
  seat that names another session is not taken but on the user's word (`help seat`).
- `skills/chantier/references/topics/watcher-lines.md`, the bullet "`watch: not running: ...`
  prints after...": it prints for the Foreman's session and the seat holder's (and, with no seat,
  names `seat take` first); another session gets none.
- `skills/chantier/references/topics/foreman-start.md`, step 5: when `open`'s line says to take the
  seat first, take it before the watcher.
- `skills/chantier/references/foreman.md`, the bullet "Heartbeat and watcher": the command to start
  is the one of the Foreman's line (`watch: not running: for the Foreman`); a line for the Chief of
  Staff is not the Foreman's. `topics/wakes.md` already says so and does not change.

The host rows (`references/hosts/*.json`) do not change: "the command the `watch: not running` line
prints" still holds. Keep the card tests green (`test_brief_bytes.py`, `test_card_homes.py`,
`test_card_names.py`).

### 4. Repository text that states the line

- `AGENTS.md`, the sentence on the `watch: not running` line (in the watchers' passage): it is
  printed to the Foreman's session and the seat holder's; with no seat it names the seat first;
  another session is told nothing.
- `scenario/README.md` and `scenario/run_scenario.py`: every check that expects the plain line where
  no seat is recorded, or a line in a session whose seat is another's, follows the new rule. A check
  that expects the plain line with the seat held stays.

## Decisions

From `02-answers.md`:

- Q1: scope is findings 7 and 8 of run 7.
- Q2: the printed line fits the session that reads it (Chief of Staff or Foreman); a session that
  needs no watcher of its own is not told to start one; the first-turn path names the seat before
  the watcher.
- Q3: who may hold the seat, and when a watcher ends, do not change.

## Host matrix

| Host and session id | `foreman transcript` | The line |
| --- | --- | --- |
| T3 Code, own id `mcp:<uuid>` or `mcp:launch:<hex>`, bare tail given | records the own id whole | Foreman's line |
| T3 Code, whole own id given, or an id with no prefix | as given (unchanged) | Foreman's line |
| Claude Code (ids with no `:`) | as given (unchanged) | same seat rule; command with `--stream` |
| Copilot (ids with no `:`) | as given (unchanged) | same seat rule; plain command |

No shipped default or configured value is involved.

## Out of scope

- Who may hold the seat, `seat take` and its refusals, and when a watcher ends or what its end lines
  say (Q3), `NO_SEAT` and `SEAT_LINE` included. `hub/watch.py`, `watch_seat.py` and `watch_reads.py`
  do not change.
- The cost of a T3 Code run, the cost lookup, `close` with an unknown cost, and the wording of the
  card or host row that tells a session which id to record (findings 2 and 3: CR
  `t3-batch-cost-found-and-close-refuses`).
- Run 7's other findings, the re-arming of an expired watcher (finding 12) and the T3 Code
  `run-watcher` row's mark, which stays `untested`.
- A recorded Foreman id that is wrong in another way than a missing prefix: not corrected, not
  warned about.

## Evidence

Tests under `skills/chantier/scripts/cli/tests/`, parametrized and in-process:

1. The table of area 2, one case per row (the Foreman with the seat another's; no seat; a seat with
   no transcript; an unreadable `seat.json`; the seat held; another's seat; key `none`), checking
   the whole line or its absence.
2. Finding 8, followed to the end: after `open` with no seat, the last line names `seat take` before
   the watch command; after `seat take`, that command's watcher starts (a fake board, as in
   `test_watcher_autostart.py`) and does not raise `NO_SEAT`.
3. Finding 7: with `CHANTIER_HOST=t3code`, the seat held by another thread and
   `T3CODE_THREAD_ID=mcp:<uuid>`, `foreman transcript <uuid>` records `mcp:<uuid>`; the line is then
   the Foreman's and a `Watch` of that session is the Foreman's watcher, which does not end with
   `SEAT_LINE`. Also `mcp:launch:<hex>` with `<hex>`, and an unrelated value recorded as given.
4. The existing tests that pin the line (`test_watcher_autostart.py`, `test_watch_foreman.py`,
   `test_rail_refusals.py`, `test_forge_hub.py`) pass, adjusted only where the seat rule changes
   what they expect.

Gates, per `AGENTS.md`: `just check`; `just eval-dry-run` (the CLI's `src/` changes); the pipeline's
`just scenario (ubuntu-latest)` job green at the PR's head. On Windows, the local `scenario` gate
only where the batch's shape makes this CR owe it (in a stack, its part's top).

The Verifier reads the shipped cards of area 3 at the PR's head.

Not proved here: that a real T3 Code Foreman keeps its watcher running. Only a real run (the next
eval) shows it.

## Order

This CR and `t3-batch-cost-found-and-close-refuses` both concern the id a T3 Code Foreman records
and may both touch `commands/seat.py` and `foreman.md`: they are not coded side by side. If that one
lands first and already records the own id whole, area 1 is not written twice: only its test
(evidence 3) is added.

## Questions for the Chief of Staff

Each has a default, which this specification is written on.

1. The correction of a bare id at `foreman transcript` (area 1) is needed for finding 7 and sits next
   to finding 2's "the id is fixed at its source", which belongs to
   `t3-batch-cost-found-and-close-refuses` (its Q2). Default: this CR makes the CLI correction; that
   one keeps the card or host-row wording and the cost lookup; chain the two (`order after`).
2. With no seat recorded at all, the CLI cannot tell which session will be the Chief of Staff, so any
   session but the Foreman reads the "take the seat first" line, a Griller too (its card already
   says such lines are the Chief of Staff's). Default: accept it.
