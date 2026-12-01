# Hub missed merges: find the cause, add a safety net and a status line

One Driver, one PR, in the running batch (batch-33). Code read: `main` at `5776b305` (chantier
0.15.1). Short forms: `src/` is `skills/chantier/scripts/cli/src/chantier/`, `tests/` is
`skills/chantier/scripts/cli/tests/`. Issue: none.

## Goal

In the owner's terms (answers 1 and 2): a merge on the forge must never be lost between the
forge and the steering session. In batch-09 of markdown-okf-schema-studio (parallel shape) the
forge hub wrote `merged@1` for CR-480 (PR 498, journal seq 63), then wrote nothing for CR-481
(PR 499), CR-483 (PR 500) and CR-482 (PR 501): three merges in a row missed, with a Chief of
Staff watcher (`watch --after 63`) running, which ended on "no event for batch-09 in 2 h". The
owner found the first by hand and asked "tu ne reçois pas les événements ?". The Chief of Staff
recorded each with `order merged` by hand. Three outcomes, as the owner restated them:

1. Find why the hub missed them (the cause is unknown today) and fix it.
2. A safety net: when a watcher ends on its quiet timeout, or the hub is idle, the open PRs of the
   batch are checked on the forge and a merge the journal missed is reported, not lost.
3. `status` names a CR whose PR is merged on the forge while the journal has no `merged` event
   for it.

Scope A (answer 2, hub-Q1): the cause, the safety net and the `status` line. If the cause stays
unfound, the net and the `status` line still ship and the PR says so, in those words.

## What the code does today (read at `5776b305`)

The hub (`src/hub/cycle.py`, `loop.py`) cycles every 20 s only while `PushLoop.observed()`
(`src/board/api/push.py`) is true (a subscription or a long-poll held, or a long-poll within two
holds), else it marks its `hub` entry `idle` and reads nothing. Per project, `Hub._project` asks
the registry (`src/hub/interests.py`: `batch_prs.PROVIDER`, `waits.PROVIDER`, `issue_refs.PROVIDER`)
for the PR links, reads them in one `connectors.read`, lets each provider judge, and appends the
accepted events. `batch_prs.followed_batch` (`src/hub/batch_prs.py`) decides which batch is
followed, and returns `None` for a `batch.json` it cannot read, with no word anywhere. The
watcher (`src/hub/watch.py`) ends with `IDLE` only when `followed_batch` was `None` for the whole
`idle_end_s()` (2 h); a batch in flight never ends it. So the incident's end line, "no event for
batch-09 in 2 h", can only be printed while the watcher saw no batch in flight for two hours.
`status` (`src/hub/lines.py`, `src/commands/batch_status_rows.py` `_seen_lines`) tells the hub's
last read and the journal's lines, and reads no forge.

## What changes

### 1. The cause: hypotheses to prove or clear, each by a test

The Driver does not guess a fix. For each hypothesis below, it writes a test on a prepared state
(the `World` of `tests/forge_world.py`, `connectors.read` replaced, as `tests/test_forge_hub.py`
does) that fails at the head if the hypothesis is true. A hypothesis proven by a failing test is
fixed in this CR, with that test as its guard. One whose test passes is cleared and stays as a
regression test, parametrized with the others. One the Driver cannot try is named in the PR as
not tried. The PR's description says which hypotheses were proven, cleared or not tried, and, if
none was proven, "the cause of the three missed merges was not found".

- H1, a silent unreadable batch. `batch_prs.followed_batch` swallows `OSError`, `ValueError` and
  `ChantierError` from `read_batch_json` and answers "no batch". The hub then reads nothing for
  the project, and the watcher's `_flight` also sees no batch, so it ends on `IDLE` after 2 h:
  both symptoms of the incident, with no error in the hub's entry or in `status`. The incident's
  journal had an `arrived@1` line "unknown to this chantier" (`status` of that session), the sign
  of processes of different builds on one surface: a batch record written by a newer build that
  an older hub's models refuse is the case to build the test from.
- H2, one bad link poisons a project's whole read. `connectors.read` (`src/connectors/__init__.py`)
  raises `NOT_ONE_REPOSITORY` when the links are not of one repository, `connectors/run.py` raises
  when the answer holds any GraphQL `errors`, and `node()` raises "the forge does not show #n" for
  one PR it cannot see. Any of these fails the read of every PR of that project, so no
  `merged@1`, with only the hub entry's `error` as trace. The batch's own PR links are not
  filtered by repository (only waits are, `hub/waits.py` `split`).
- H3, one failure starves the cycle. `Hub.cycle` runs `_project` for each project with no guard
  around a non-`ChantierError` exception, and `_project` calls `interests.collect` (not
  `collect_each`): a provider that raises (the waits or issue provider, on a CR folder or wait it
  cannot read) skips the batch provider's events for that project, and an exception skips the
  projects after it in the same cycle.
- H4, a hub that sees no client while a watcher runs. `PushLoop._send` unsubscribes a subscription
  whose sink raised once ("a watcher that is gone"), while the watcher's link (`hub/feed.py`
  `LinkFeed`) goes on believing it is subscribed; `status` then says `idle (no client subscribed)`
  with a watcher lock held, as in the incident. Also: a watcher linked to a process that is not
  the hub's (`hub/watch_confirm.py`) and a long-poll client that stops polling.
- H5, a hub of another build. The hub is the surface server, started by whichever session's
  watcher or board started it, and keeps running that build until a version bump or a restart
  (`AGENTS.md`). Check what an older hub does with the current batch record, journal and
  `merged@1` payload (`Merged1`, `set_aside`: a refused event is set aside and only named in the
  entry's `skipped:` error).
- H6, a duplicate key that hides a new merge. `merged@1`'s key (`hub/schemas.py`) is
  `("merged", batch, cr, bool(landed_with))` and `journal.append` skips a line "already there":
  it does not include `pr`, so a CR that comes back with a new PR in the same batch never gets a
  second line. Lower probability for CR-481, CR-482 and CR-483 (each their first PR as far as the
  report says); prove or clear it.

Whatever is proven, the fix meets these, so the failure is never silent again:

- A project whose batch record cannot be read, or whose forge read fails, says so in the `hub`
  entry's `error` (the field `status` already prints as `last read failed at <t>: <text>`), not
  as "no batch". `status` prints that clause whenever a batch in `4-batch/` exists, the project's
  entry has an error and the batch is running or paused.
- One project's failure, one provider's failure and one unseen PR never stop the events the
  other projects, the other providers and the other PRs of the same read can give; the one failing
  is named in the entry's `error`.
- A watcher that runs, linked to the recorded server, is counted by the hub as a client until it
  ends or the link is lost.
- No published journal type or payload changes (`merged@1` stays as published).

### 2. The safety net

A new function in a new module `src/hub/missed.py`: `missed_merges(repo)`. It is read-only (no
journal line, no git, no write) and reads the forge, once per call, for the batch in `4-batch/`
when its status is `running` or `paused`, whatever `followed_batch` says:

- It reads `batch.json` itself. An unreadable record is a finding, not "no batch": it returns the
  text `batch record unreadable: <the error's first line>`.
- Its PRs are the CRs' recorded PR links whose status is not ended (`core/ended.py`); one
  `connectors.read` through the same seam, one judgment through `batch_prs.events_of`.
- A CR whose forge row says merged (`journal.merged_events` rows) while the record does not hold
  it merged and `journal.seen_merged` finds no `merged@1` for it and its recorded PR link, is
  missed. It returns the same `merged@1` event dicts the hub would have written.
- A read that fails returns the text `forge check not read: <one line>` and no event.

The net is told in two places:

- **A watcher's quiet end** (`src/hub/watch.py`, `Watch.lines`, reason `IDLE`: the Chief of
  Staff's and the Foreman's watcher alike): before its end line, the watcher calls
  `missed_merges` and tells each missed merge as `schemas.merged_text` tells it, with the clause
  `; the journal has no merged line for it (read on the forge by this watcher's end check)`, and
  a finding or a failed read as one `watch:` line. It tells nothing when it finds nothing. It does
  not run at an `EVENTS` end, a `SEAT` end or an `END` (a refusal), nor in `--once`. The
  module's docstring and the cards that say the watcher reads no forge say so with this one
  exception (Part 4).
- **`status`** (below).

The steering session reads such a line as it reads the hub's `forge saw merged` line
(`references/topics/wakes-forge.md`): check the forge first, then `order merged <cr> --epoch <n>`;
`not landed` records nothing.

### 3. The `status` line

`chantier status` (every form that prints the batch's lines) calls `missed_merges` once per call
while a batch in `4-batch/` is running or paused with a CR whose PR is open in the record, and
prints, with the lines of `_seen_lines` (`src/commands/batch_status_rows.py`):

- one line per missed merge: `forge saw merged: <cr> <pr> into <base> at <t>` (as
  `schemas.merged_text` words it) and `; the journal has no merged line for it`, then the same
  sentence for the steering session as the hub's line carries;
- on a finding or a failed read, the one line named above, never an error exit, never a block of
  any other line: the pattern of `ship`'s unread base (`base ? (not read from <link>: …)`).

`status` runs this whether the hub reports `idle`, `none running` or a recent read: the incident
hub looked idle, and a hub that reads fine can still miss. No new field in `STATUS.json` (so the
board pane's screenshot rule of `AGENTS.md` does not apply); the lines go where `_seen_lines`'s
lines go today (the Driver reads `status/write.py` and says in the PR whether `STATUS.md` carries
them).

### 4. Documents that say what reads the forge (keep each true)

- `AGENTS.md`: the paragraph that says each watcher "never reads the journal file or the forge",
  and the list "The forge calls of the batch's commands" gain one sentence each for the end check
  and `status`'s check: read-only, `missed_merges`, once per call, a failed read blocks nothing,
  measured cost named (three missed merges in a row in batch-09 of markdown-okf-schema-studio,
  one owner round trip each).
- `skills/chantier/references/concepts.md` (the sentence "no forge command beyond `forge-stack`
  and the reads of `ship`, `take`, `round` and `handoff`"), `references/topics/wakes-forge.md`
  (the new clause), the `watcher*` topics (`watcher-events-p1.md` already says `forge saw merged` comes "also at the next `status`") and `board*` topics under `references/topics/` and
  `docs/web-board.md` (its "The signal" and "read only when a `status` runs" bullets: the board's
  PRs page already appends a missed `merged@1` while a page is open, and stays as it is),
  `docs/planning-folder.md`: search them for any sentence about who reads the forge or what
  `status` tells of it, and keep each true. No card gains a rule beyond that.
- The module docstring of `src/hub/watch.py`.

## Decisions of `02-answers.md`

- Answer 1 (the owner, 2026-12-01, "On grille tout ça et on empile pour cette nuit"): grilled in
  the night's lot, restatement without objection: find why the hub missed three merges in a row
  (cause unknown); a safety net (a watcher's 2 h quiet end, or an idle hub: the batch's open PRs
  are checked on the forge and a missed merge is reported); `status` names a CR whose PR is merged
  on the forge with no `merged` event. Parts 1, 2 and 3 above are that, and nothing else.
- Answer 2, hub-Q1 (2026-12-01, the owner): scope A, the cause, the safety net and the `status`
  line; if the cause stays unfound, the net and the line still ship and the CR says so. The PR
  description says so (Part 1). Destination: the running batch, batch-33.

## Out of scope

- The `arrived@1` "unknown to this chantier" side note: only looked at as a sign of H5; fixed here
  only if H5 proves a defect of this change's own area (the hub).
- A new journal type, a payload change, or a change to the board's PRs page (`board/prs.py`), the
  reading of `merged@1` by `order merged`, `chain_check`, `driver` or `facts`.
- The net recording anything: no `merged@1` appended, no `order merged`, no message to an agent,
  no batch record write. The steering session records, as today.
- A timer or a heartbeat that makes the hub read while no client is subscribed (the user's own
  rule of 2026-11-21 stands: the hub reads only while observed, or `--forge-always`).
- The Foreman's watcher timer and the `events.wake_every` rule.

## Evidence

- Tests, parametrized and offline (`connectors.read` replaced; no test reaches a forge, none
  sleeps), in `tests/test_forge_hub.py` for the hub fixes (one case per hypothesis, as Part 1
  says), and in a new `tests/test_missed_merges.py`:
  - `missed_merges`: merged on the forge with no journal line -> one event; with a `merged@1` for
    the CR and its PR -> none; the record already holds the CR merged -> none; a merge into
    another CR's branch -> the `into_cr` words of `merged_text`; unreadable `batch.json` -> the
    finding text; a failing read (`ChantierError`) -> `forge check not read: …`, no event; a batch
    `paused` with an open PR and a `running` one with none -> as in `followed_batch`'s tests.
  - The watcher's end: an `IDLE` end prints the missed-merge line before its end line (Chief of
    Staff's and Foreman's); an `EVENTS` end, a `SEAT` end and `watch --once` read no forge
    (assert `connectors.read` is not called).
  - `status`: the line appears with the hub `idle`, `none running` and reading, once; none when
    the journal has the line; a failed read leaves every other line and the exit code unchanged.
  - Every existing test of `status` and of the watcher that has a PR link stays offline: the
    Driver finds them (grep `connectors.read`, `World`) and makes the shared test fixture replace
    the seam, with no flag or switch in the CLI to go without the read (no fallback).
- `just check`, and `just eval-dry-run` (a change under the CLI's `src/`); the long gate
  `scenario` on the pipeline's ubuntu job, and locally at the PR's head (`chantier gate <cr>
  scenario`, the Windows rule of `AGENTS.md`). The Driver reads the scenario's `status` calls: a
  scenario run reaches no real forge, so its `status` shows the `forge check not read` clause or
  none, and any scenario assertion on `status` output that this changes is updated, not skipped.
- The PR names, for each of H1 to H6, proven, cleared or not tried, with the test.

## Questions for the Chief of Staff

1. The body assumes the watcher runs the end check itself, which needs the named exception in
   `AGENTS.md` (Part 4). The alternative is that the watcher asks the surface server for one
   immediate read of the project and prints its answer, with no forge reader added, but it then
   fails exactly when the server link is the problem (H4, a stray or absent server). Recommended:
   the watcher reads itself. Which?
2. The body assumes `status` reads the forge on every call while a batch is running or paused with
   an open PR. The alternative is to read only when the hub is `idle`, `none running` or its last
   read is older than a minute or carries an error: one fewer forge call per `status`, but a hub
   that reads fine and still misses (the incident, if H1 to H3 are not the cause) is not caught.
   Recommended: every call. Which?
3. The body prints the missed merge and records nothing in the journal. The alternative is to
   append the `merged@1` line (source `cli`, one append function, no duplicate whatever writes it
   later, by its key), so a Foreman's or another watcher's cursor carries it. Recommended: print
   only. Which?
4. Does the owner still hold the incident's data (the okf surface's `forge-journal.jsonl`, the
   `hub` and `server` entries of its `server.json`, the batch-09 `batch.json` as it stood at the
   merges)? If so, put a copy outside the CR's folder (it can hold paths) and name where, so the
   Driver can read it. Without it the cause comes from the hypotheses' tests only, and "not found"
   is the likely outcome for anything but H1 to H3.
