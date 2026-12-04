# The printed watcher line fits its session and names the seat first

## Goal

A session that follows the `watch: not running` line and its card ends up with a running watcher,
Chief of Staff and Foreman alike, or is not told to start one.

Eval run 7 (real-foreman, T3 Code, Windows, 2026-12-03, report
`evals/results/real-foreman-2026-12-03-run7.md`, PR #552) showed two failures:

- **Finding 8.** The first watcher ended with "watch: no seat for <project>, so no board started".
  `open` had printed the `watch: not running` line without saying that the seat comes first. It ran
  after `seat take`.
- **Finding 7.** The Foreman's watcher ended at once with "the seat of <project> is another
  session's now; ended". The Foreman had been given the line worded for the Chief of Staff.

Run 7 ran a cached `uvx` build of `55ae4bba` (built 2026-12-02T15:59Z), not `36f7d4b` as its report
and `01-intent.md` say; only the cards were read at `36f7d4b`. Every behaviour this specification
relies on was checked in the code at `0abd6260`. `hub/autostart.py`, `commands/seat.py`,
`commands/opening.py` and `plugin_files.py` are the same at `55ae4bba` and `0abd6260`.

## Causes

- `not_running_line` (`skills/chantier/scripts/cli/src/chantier/hub/autostart.py`) prints the Chief
  of Staff's line to every session that holds no watcher lock and is not the batch's Foreman. It
  never reads the seat. So it tells a session that cannot start a watcher to start one, and it says
  nothing of the seat when there is none.
- A session is the Foreman only when the batch's `foreman_transcript`, kept to `[A-Za-z0-9-]`,
  equals its own session key (`records_foreman`). On T3 Code the session's own id is
  `$T3CODE_THREAD_ID`, which can carry a prefix (`mcp:<uuid>`). In run 7 the report's finding 2
  says the transcript was recorded as the bare `<uuid>`, the card asking for
  `foreman transcript <uuid>`. The two keys never match: the Foreman gets the Chief of Staff's line,
  its watcher runs as a Chief of Staff's, and the seat check ends it.
- `mcp:launch:<hex>` is also a real own id. The batch-33 Foreman, a thread started by a thread
  launch, is recorded with an id of that form as both `foreman` and `foreman_transcript` in
  `4-batch/batch.json`.

## What changes, area by area

### 1. `foreman transcript` records the session's own id whole

This area is this CR's. File: `skills/chantier/scripts/cli/src/chantier/commands/seat.py`
(`_transcript`).

- This session's own id is `own_transcript` (the host's environment variable). When the value given
  differs from it, and it ends with `:` followed by the value, the CLI records the own id, whole.
  The match is exact: the value is everything after one of the own id's `:`. So `<uuid>` given by
  the thread `mcp:<uuid>` records `mcp:<uuid>`, and `<hex>` given by `mcp:launch:<hex>` records
  `mcp:launch:<hex>`.
- Any other value is recorded as given, as today. With no host told or no session id, the value is
  recorded as given and the command does not fail.
- When the record's `foreman_transcript` already equals the value given (a claim recorded before
  this change), nothing is corrected and the command does what it does today.
- Otherwise the "already run by transcript" refusal, `foreman_transcript`, `foreman_transcripts`,
  `foreman_claims`, the switch of `steering` and the output line `transcript <id>` all use the
  recorded, whole id. So repeating the command with the bare id is not refused.
- What reads the recorded id then agrees with the Foreman's own session: the watcher
  (`records_foreman`), `status`'s `foreman watch:` line (`hub/lines.py`) and the audience of a
  Driver's `msg steering` line (`commands/msg.py`). Those three are not changed.

### 2. `not_running_line` reads the seat

File: `skills/chantier/scripts/cli/src/chantier/hub/autostart.py`. Every command that prints the
line today keeps calling this one function. The first case that matches wins:

| The session, or the seat | What is printed |
| --- | --- |
| a command run for a client of the surface server (`CHANTIER_VIA_SERVER`) | nothing (unchanged) |
| the session holds a watcher lock of the project | nothing (unchanged) |
| it is the Foreman of the running or paused batch | the Foreman's line (unchanged), whatever the seat |
| it has no session key (`none`) | the Chief of Staff's line (unchanged) |
| `seat.json` cannot be read | the "seat cannot be told" line |
| no seat recorded | the "take the seat first" line |
| a seat with no transcript | the "seat cannot be told" line |
| it holds the seat | the Chief of Staff's line (unchanged) |
| the seat is another session's | nothing |

The seat cases follow the watcher's own seat rule (`hub/watch_seat.py`, `seat_rule`): "holds the
seat" means a seat with a session whose transcript `holds_seat` accepts.

The two new lines, one constant each, in this form:

```
watch: not running: for the Chief of Staff, take the seat first (<cli> seat take <session id>), then start in the background: <watch command>; after the user's no, at each user message: <pull command>
```

```
watch: not running: for the Chief of Staff, the seat cannot be told (<why>): repair or take it first (`help seat`), another session's only on the user's word, then start in the background: <watch command>; after the user's no, at each user message: <pull command>
```

- `<cli>` is `cli_command(repo)`, `<watch command>` is `watch_command` (with `--stream` where it
  has it today) and `<pull command>` is `pull_command`. `<session id>` stays a placeholder, as in
  the watcher's own "no seat" end line (`hub/watch_lines.py`, `NO_SEAT`).
- `<why>` is `no session transcript recorded` or `seat.json cannot be read`. The second line holds
  no `seat take` command.
- Both start with `watch: not running:`, so `cli.py`'s `TAIL` still keeps them last under a cut.
- A `seat.json` that cannot be read (bad JSON, wrong types, a read error) never makes this line fail
  the command that prints it.
- With no seat recorded, the CLI cannot tell which session will be the Chief of Staff: every session
  but the Foreman reads the "take the seat first" line, a Griller or a Driver too. The line names
  the Chief of Staff, and a Griller's card already leaves it to the Chief of Staff.
- While another session holds the seat, a Driver, a Griller, a Foreman that has not yet recorded its
  transcript, a replaced Foreman and the Foreman of a closed batch get no line. A Chief of Staff
  session taking over gets none until its `seat take --over`, on the user's word, which prints it.

The docstrings that state the cases follow (`autostart.py`, `hub/__init__.py`, `hub/lines.py`,
`commands/seat.py`).

### 3. Cards

A reload is the exception to the new line. At a reload with no seat recorded, the session only
reports the free seat: it takes no seat and starts no watcher. The line's "take the seat first"
applies outside a reload. A reload is read only, so the "seat cannot be told" line is only reported
there too. A reload of the session that holds the seat is unchanged: it starts its watcher.

- `skills/chief-of-staff/SKILL.md`, the paragraph "A `watch: not running` line in any output, a
  reload's too": a line that says to take the seat first: take it, then start the watcher; a line
  that says the seat cannot be told: repair or take it first, another session's only on the user's
  word; at a reload, either one is only reported (the free or untold seat), nothing taken or
  started; a line `for the Foreman` is only a Foreman's.
- `skills/chantier/references/topics/reload.md`: the same reload rule, beside "Open with one line
  ... and a free seat".
- `skills/chantier/references/topics/watcher.md`: the seat comes before the watcher; the two line
  forms and what to do for each; the reload exception. `seat take` reads `seat.json` first, so a
  file that cannot be read is repaired before any take.
- `skills/chantier/references/topics/watcher-lines.md`, the bullet "`watch: not running: ...`
  prints after...": it prints for the Foreman's session and the seat holder's; with no seat, or a
  seat that cannot be told, it says so first; with another session's seat there is none. "Start it
  at once" gives way to those cases and to a reload.
- `skills/chantier/references/topics/foreman-start.md`, step 5: when `open`'s line says to take the
  seat first, take it before the watcher.
- `skills/chantier/references/foreman.md`, the bullet "Heartbeat and watcher": the command to start
  is the one of the Foreman's line (`watch: not running: for the Foreman`); a line for the Chief of
  Staff is not the Foreman's. `topics/wakes.md` already says so and does not change.

The host rows (`references/hosts/*.json`) and the Griller's card do not change. The card tests stay
green (`test_brief_bytes.py`, `test_card_homes.py`, `test_card_names.py`, `test_help_topics.py`,
`test_reload_rules.py`).

### 4. The eval audit's claim match

File: `evals/kit/audit.py` (`claim_call`). The audit looks for the shell call that ran
`foreman transcript <recorded id>`. When the CLI recorded the whole id, a command typed with the bare
id is still found: the match accepts the recorded id, or what follows one of its `:`. Nothing else in
the audit changes.

### 5. Repository text that states the line

- `AGENTS.md`, the sentence on the `watch: not running` line (in the watchers' passage): the line is
  printed to the Foreman's session and the seat holder's; with no seat, or a seat that cannot be
  told, it says so first; with another session's seat, a session that is not the Foreman is told
  nothing.
- `scenario/README.md` and `scenario/run_scenario.py`: every check that expects the plain line where
  no seat is recorded, or a line in a session whose seat is another's, follows the new rule. A check
  with the seat held stays.

## Decisions

From `02-answers.md`:

- Owner order of 2026-12-03 ("Ok corrige"); every open point is decided with the cautious default,
  taken for the owner.
- Q1: scope is findings 7 and 8 of run 7.
- Q2: the printed line fits the session that reads it (Chief of Staff or Foreman); a session that
  needs no watcher of its own is not told to start one; the first-turn path names the seat before
  the watcher.
- Q3: who may hold the seat, and when a watcher ends, do not change.
- Q4: this CR makes the `foreman transcript` correction (the own id recorded whole);
  `t3-batch-cost-found-and-close-refuses` keeps the card and host-row wording and the cost lookup.
  This CR runs after that one (`order after`).
- Q5: with no seat recorded, any session but the Foreman reads the "take the seat first" line, a
  Griller too.
- Q6: at a reload with no seat recorded, the session only reports the free seat: it takes no seat
  and starts no watcher. The line's "take the seat first" applies outside a reload, and the cards
  say so. A reload of the session that holds the seat is unchanged.
- Q7: a seat recorded with no transcript, or a `seat.json` that cannot be read: the line says the
  seat cannot be told and that the Chief of Staff repairs or takes it, another session's only on the
  user's word; it gives no bare `seat take` command.
- Q8: the eval audit's claim match still finds a claim typed with the bare id when the CLI recorded
  the whole one.
- Destination: the running batch-33. Spec critic: yes.

## Order

This CR runs after `t3-batch-cost-found-and-close-refuses` (`order after`). That CR changes the
wording that tells a session which id to record (`references/foreman.md`, the Start line;
the `own-session-id` row of `references/hosts/t3code.json`; the usage texts of `foreman transcript`
in `commands/seat.py`) and the cost lookup; this CR keeps those changes and edits other parts of the
two shared files. The `foreman transcript` correction (area 1) is this CR's.

## Host matrix

No shipped default or configured value is involved.

| Host and own id | Value given to `foreman transcript` | Recorded | Line for that session once claimed |
| --- | --- | --- | --- |
| T3 Code, `mcp:<uuid>` | `<uuid>` | `mcp:<uuid>` | the Foreman's |
| T3 Code, `mcp:launch:<hex>` | `<hex>` | `mcp:launch:<hex>` | the Foreman's |
| T3 Code, any own id | the whole own id | as given | the Foreman's |
| Claude Code (ids with no `:`) | its own id | as given | the Foreman's, command with `--stream` |
| Copilot (ids with no `:`) | its own id | as given | the Foreman's, plain command |
| no host or no session id | any | as given, no failure | by the seat rule |

The seat rule of area 2 is the same on every host.

## Out of scope

- Who may hold the seat, `seat take` and its refusals, and when a watcher ends or what its end lines
  say (Q3), `NO_SEAT` and `SEAT_LINE` included. `hub/watch.py`, `watch_seat.py` and `watch_reads.py`
  do not change.
- The cost of a T3 Code run, the cost lookup, `close` with an unknown cost, and the card and host-row
  wording on the id to record (findings 2 and 3: `t3-batch-cost-found-and-close-refuses`).
- Run 7's other findings, the re-arming of an expired watcher (finding 12) and the T3 Code
  `run-watcher` row's mark, which stays `untested`.
- A recorded Foreman id that is wrong in another way than a missing prefix, and a closed or already
  claimed record: not corrected, not warned about.

## Evidence

Tests under `skills/chantier/scripts/cli/tests/`, parametrized and in-process, on made-up ids:

1. The table of area 2, one case per row (the Foreman with the seat another's; key `none`; bad
   JSON; wrong types; no seat; a seat with no transcript; the seat held; another's seat), checking
   the whole line or its absence, and that the "seat cannot be told" line holds no `seat take`.
2. Finding 8, followed to the end: after `open` with no seat, the last line names `seat take` before
   the watch command; after `seat take`, that command's watcher starts (a fake board, as in
   `test_watcher_autostart.py`) and does not end with `NO_SEAT`.
3. Finding 7: with `CHANTIER_HOST=t3code`, the seat held by another thread and
   `T3CODE_THREAD_ID=mcp:<uuid>`, `foreman transcript <uuid>` records `mcp:<uuid>`; the line is then
   the Foreman's, and a `Watch` of that session is the Foreman's watcher, which does not end with
   `SEAT_LINE`. A repeat with the bare id is accepted. Also `mcp:launch:<hex>` with `<hex>`; an
   unrelated value and a part that does not follow a `:` recorded as given; a record that already
   holds the bare id, repeated, left as it is.
4. The audit (`test_eval_audit_readers.py`, on `evals/kit/audit.py` of the checkout under test):
   with `mcp:<uuid>` recorded, a call typed with `<uuid>` and one typed with the whole id are both
   found; `mcp:launch:<hex>` with `<hex>` too; an unrelated id is not.
5. The existing tests that pin the line (`test_watcher_autostart.py`, `test_watch_foreman.py`,
   `test_rail_refusals.py`, `test_forge_hub.py`) pass, adjusted only where the seat rule changes
   what they expect.
6. The shipped cards of area 3, read by the Verifier at the PR's head: each of the two line forms
   has its action, and the reload rule is in `chief-of-staff/SKILL.md` and `topics/reload.md`.

Gates, per `AGENTS.md`: `just check`; `just eval-dry-run` (the CLI's `src/` and `evals/kit/` change);
the pipeline's `just scenario (ubuntu-latest)` job green at the PR's head. On Windows, the local
`scenario` gate where the batch's shape makes this CR owe it (in a stack, its part's top).

Not proved here: that a real T3 Code Foreman keeps its watcher running. Only a real run shows it.

## Questions for the Chief of Staff

One point the answers do not cover, written above with its cautious default:

1. A batch whose record already holds the bare id (claimed before this change), and the same session
   repeats `foreman transcript` with that value: correcting it there would hit the "already run by
   transcript ... stop now" refusal. Default: when the record already equals the value given,
   nothing is corrected and the command behaves as today.
