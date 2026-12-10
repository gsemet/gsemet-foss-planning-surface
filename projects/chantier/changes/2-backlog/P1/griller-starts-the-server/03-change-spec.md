# An isolated Griller starts the surface server with its own watcher

## Goal

A user opens a plain session on a machine where no surface server runs and starts a Griller. The
owner (offline-Q1, verbatim): « C'est une session brute, je fais un griller, il me dit qu'il ne
vois pas de CoS et il propose de lancer le serveur pour faire sa session. Quand un CoS est lancé
sur cette machine, il prend le serveur et le griller arrête son background job server et garde ou
restart son watcher. »

So:

- the Griller says it sees no Chief of Staff and offers to start the surface server for its
  session; on a yes it runs a watcher of its own, which starts the server, whose writer then
  publishes what the Griller records, by itself, as today (offline-Q1, offline-Q2, offline-Q6);
- its watcher tells it only the essentials: publication problems, the take-over by a Chief of
  Staff, and its own end (offline-Q7);
- when a Chief of Staff later starts on that machine, it takes the server over: the server the
  Griller started stops cleanly, the Chief of Staff's serves, and the Griller keeps, or restarts,
  its watcher (offline-Q1);
- on a no, or a server that does not start, or a host that can run the board but not the watcher,
  the Griller goes on locally, unpublished, as CR 610 delivers (offline-Q5, offline-Q8).

This CR is the second of two (offline-Q10, « Deux »). It builds on CR 610
`offline-griller-and-on-demand-surface-sy` (batch-35, `4-batch/1-pending/`): the isolated
Griller, its `--unpublished` writes, the `writer:` line's Griller clause and the topic
`griller-offline` are that CR's. This CR adds the server, the watcher and the take-over: the
drafted specification's sections 2, 3 and 7 (`intake/first-part-spec-before-split.md`) and the
spec critic's findings 2, 3, 5, 7 and 8 (`intake/critic-findings.md`).

## Decisions of the grill

The answers are in `02-answers.md` and, for offline-Q2 to Q9, in CR 610's `02-answers.md`, which
stand for this CR.

| Answer | Decision | Where it lands |
|---|---|---|
| offline-Q1 | No offline mode. A Griller that sees no Chief of Staff offers to start the server for its session. A Chief of Staff started later on the machine takes the server; the Griller stops its background server and keeps or restarts its watcher. | Areas 1, 2, 3 |
| offline-Q2 | « Démarrer le serveur »: publication is the server's writer, started by the Griller. No one-shot publication command; `sync now` unchanged. | Areas 1, 2; Out of scope |
| offline-Q4 | An isolated Griller files and grills; the specification waits for a Chief of Staff. | Unchanged by a server it started (area 1) |
| offline-Q5 | On a no, or a server that does not start: file and grill locally (CR 610's path). | Area 1 |
| offline-Q6 (answer) | The writer publishes by itself, as today; the Griller runs no `sync now`. | Areas 1, 2 |
| offline-Q7 | The Griller's watcher tells « l'essentiel »: publication problems, the take-over, its own end. | Area 2, "What it tells" |
| offline-Q8 | A host that runs the board but not the watcher: continue locally. | Area 3 |
| offline-Q9 | A live Chief of Staff on this machine whose watcher the user declined: record nothing, as today. | Area 1 (no offer there) |
| offline-Q10 | Two CRs: this one is the server, its watcher, the take-over (sections 2, 3, 7). | Whole spec |
| offline-Q11 | « batch-35 ». | Destination |
| Critic finding 2 | A seat the Griller cannot tell alive: ask the user once and follow the answer. | Area 1 (CR 610's rule, applied before the offer) |
| Critic finding 3 | The take-over is under the Chief of Staff's one watcher-and-board yes; the Chief of Staff takes the server, the Griller's stops. | Area 2, "Take-over" |
| Critic finding 5 | The Griller's watcher ends after 2 h with nothing to tell, and when a Chief of Staff on this machine holds the seat and it cannot link again; the Griller restarts it at the user's next message, with no new question. | Area 2, "End" |
| Critic finding 7 | Each host's mark as its row holds it; the take-over wake unproved on every host until the manual check. | Area 3, Evidence |
| Critic finding 8 | Name the printed line that gives an isolated Griller its watch command; not `TAKE_SEAT_FIRST`. | Area 2, "The command" |

The merged request's constraint holds: one writer per surface and machine, no force push,
conflicts surfaced, and nothing assumes two machines can talk to each other.

## Words

- **Isolated Griller**: as CR 610 defines it (`help griller-offline`): a Griller whose
  `$CHANTIER seat` shows the writer `not running` or `stopped`, with a seat free or naming a
  session not alive on this machine (a seat it cannot tell: the user's answer). `seat.json` is
  never published, so the seat names only a session of this machine.
- **Seatless watcher**: a watcher run with the new flag (provisional `watch --no-seat`) by a
  session that holds no seat. The CLI knows no role: the flag says what the watcher does.
- **Griller's server**: the surface server a seatless watcher started.

## What changes

### 1. The Griller's card (`skills/chantier/references/griller-skill.md`) and its topic

- **Start**, after step 1 "Seat": an isolated Griller (CR 610's test, a seat it cannot tell asked
  of the user first) says in one line, in the user's language, that it sees no Chief of Staff on
  this machine, and asks once per session, by `$CHANTIER host ask-questions`, whether to start the
  surface server for this session so that what it records is published. Two options: start it
  (recommended) and continue locally. The question says in one sentence that the server runs in
  the background while the session lasts, publishes the surface through the user's own git, and
  yields to a Chief of Staff that starts on this machine.
- **Yes**: start the seatless watcher by the host row (`$CHANTIER host run-watcher`), with the
  command `$CHANTIER seat` prints for it (area 2, "The command"); the watcher starts the server.
  The yes holds for the session: a later start of the watcher, or of the server through it, goes
  on without asking (as the Chief of Staff's yes does).
- **No**, a watcher that ends without a server (its line says so), or a host whose `run-watcher`
  row gives no way to run it (area 3): CR 610's local path, with its one line per episode.
- **Beside a live Chief of Staff** on this machine (offline-Q9): no offer; record nothing, as
  CR 610 leaves it.
- The "Never" line "Start the board or the watcher; only the Chief of Staff does." becomes: start
  the board, never; start a watcher only as an isolated Griller, the seatless one, on the user's
  yes (`help griller-offline`).
- **Unchanged with a server running** (the Griller's or a Chief of Staff's): an isolated Griller
  still files and grills only; the specification waits for a Chief of Staff (offline-Q4). A
  Griller whose server is now a Chief of Staff's after a take-over is a Griller beside a live
  Chief of Staff: today's rules (it may start the spec-writer on the user's word). No `sync now`
  after an answer (offline-Q6). Writes go through without `--unpublished` once a writer runs, as
  CR 610's flag changes nothing with a live writer.
- **What it says of the watcher's lines**: a publication problem, in one line once per episode,
  and it grills on, never stopping the grill for it; the take-over, in one line; its watcher's
  end, by the end rule (area 2).
- `topics/griller-offline.md` (CR 610's topic) gains the offer, the yes and no paths, the host
  with no watcher row, the take-over, what the watcher tells and its end. The card keeps one line
  per rule and names the topic.

### 2. The seatless watcher and the Griller's server (CLI)

Files: `hub/watch.py`, `hub/watch_seat.py`, `hub/watch_lines.py`, `hub/watch_cmd.py`,
`hub/feed.py` (`serve_argv`), `hub/autostart.py` (`watch_command`, `not_running_line`), the
`watch` declaration (`declare/`), `board/command.py` and `hub/state.py` (the `server` entry),
`commands/seat` (its printed lines).

Today a watcher starts a server only for the session that holds the seat
(`watch_seat.seat_rule`); with none, it ends (`NO_SEAT`, `NO_KEY`, `SEAT_LINE`). A board started
by `serve --seat` follows its seats (`board/seats.py`); one started with no `--seat` (as `webui`
starts it) follows none and stops only by hand or after `IDLE_STOP_S` (30 min) with no client.

- **The flag.** `watch --no-seat` runs a watcher that takes no seat, writes nothing in
  `seat.json`, and skips the seat rule: with no server recorded and live, it starts one, detached,
  by the same `spawn` as today, as `serve --stop-idle` with no `--seat` (it follows no seat), and
  marks it in its `server.json` `server` entry as a seatless watcher's (the field's name is the
  implementer's). With a server already running, it links and starts nothing. The dev-build rule
  is kept (`autostart.other_dev_build`: a chantier dev session's seat with another build: no
  server, it links when that board runs). It needs a session key: with none (`NONE`), it ends
  with one line saying so, no server started. `--no-seat` with `--once` is refused as
  meaningless; `watch --no-seat` in the session a batch records as its Foreman is refused with
  one line (the Foreman's watcher keeps its own rules).
- **The command** (critic finding 8). `$CHANTIER seat`, in a session that does not hold the seat,
  with the writer `not running` or `stopped`, prints one more line after CR 610's `writer:` line
  (provisional text: `watch (no seat): for an isolated Griller, on the user's yes, in the
  background: <cli> watch --no-seat --after <n>`), the cursor being the journal's last seq.
  `TAKE_SEAT_FIRST` and the other `watch: not running` lines are the Chief of Staff's and are
  unchanged. The seatless watcher's own `still running` and idle lines print its command with
  `--no-seat` (`watch_command` carries it), so a restart from the last line keeps it.
- **Life of the Griller's server.** It stops by itself 30 minutes after its last subscribed
  client (`--stop-idle`), as a watcher's server does today, and at a take-over (next point). The
  Griller's watcher, its subscribed client, keeps it alive while it runs. Its writer, forge hub
  and journal are any server's: it reads the forge only for a running or paused batch's PRs while
  a client is subscribed (an isolated Griller's surface usually has none).
- **Take-over by a Chief of Staff** (offline-Q1, critic finding 3). When a watcher that holds the
  seat (the Chief of Staff's, under its one watcher-and-board yes) finds the recorded server
  marked as a seatless watcher's, it takes it over: the Griller's server is stopped cleanly, after
  its writer's last cycle, as `server.stop` stops a board today (no kill, nothing written lost;
  refused, and tried again, while a client's command runs), then the Chief of Staff's watcher
  starts its own server with `--seat` as it does when none runs, and says so in its start line
  (provisional clause: `; took over the server a seatless watcher started (PID <old>)`). At every
  moment one process serves the surface on this machine (`chantier/hub.lock`). Who sends the
  stop and how the lock passes is the implementer's, within these rules. A server started by
  hand, by `webui` or by `serve --seat` is not taken over: today's join is unchanged.
- **The Griller's watcher at a take-over.** It sees the recorded server's PID change (today's
  `watch_confirm.moved`), tells its session one line (provisional text: `watch: a Chief of
  Staff's watcher took over the surface server of <project> (PID <new>); still watching`), and
  links to the new server from its cursor. It never stops on the seat moving to a Chief of Staff:
  it has no seat. When it cannot link to the new server within the 20 s a watcher waits today
  (`SILENT_S`, `START_S`), it ends with its end line (next point) and starts no server while the
  seat names a session (the Chief of Staff's).
- **End** (critic finding 5). The seatless watcher ends: 2 h after its start or its last line
  that wakes, with nothing to tell (its own idle line, provisional: `watch: no publication event
  for <project> in 2 h; ended: for an isolated Griller, start again at the user's next message:
  <command>`); and when, a seat being held on this machine, it cannot link again (provisional:
  `watch: the surface server of <project> did not answer after the take-over; ended: start again
  at the user's next message: <command>`). In both cases the Griller starts it again at the
  user's next message, with no new question. A plain (non-stream) run also ends after each block
  it tells, as every watcher does.
- **What it tells** (offline-Q7, « l'essentiel »). The seatless watcher wakes its session only
  for: the writer's lines that need a hand or end such a need (`sync-conflict@1`,
  `sync-blocked@1`, `sync-late@1`, `sync-resumed@1`, and the writer `stopped`), the take-over
  line, and its own end. It passes every other line, moving its cursor: no `arrived@1`,
  `board@1`, `config@1`, `merged@1`, `checks-red@1`, `pr-conflicting@1`, `wait-cleared@1`,
  `msg@1`, `issue@1`, no forge check of the net (`watch_net.py`), no stack line
  (`watch_stack.py`), no `state:` line. Those stay the Chief of Staff's and the Foreman's.
- **Locks and lines elsewhere.** It holds its watcher lock (`chantier/watch-<project>/<session>.lock`)
  like any watcher. `not_running_line` and `status`'s `watch: not running` line stay the Chief of
  Staff's and the Foreman's: a session that does not hold the seat is told nothing by them, as
  today.

### 3. Host rows (`skills/chantier/references/hosts/claude-code.json`, `copilot.json`, `t3code.json`)

- `run-watcher`: add `griller` to `roles` on the three hosts, with one sentence in `means`: the
  Griller runs the `watch (no seat)` command `$CHANTIER seat` printed, by the same way as the
  Chief of Staff (Claude Code: `Monitor` with `--stream`; T3 Code: its first way whose tool is in
  the session's list, `Monitor` with `--stream`, else the background command; Copilot: the
  background shell, no `--stream`), with no `schedule_task` heartbeat (the Griller has no batch);
  at the expiry of a `Monitor`, it is not armed again: started again at the user's next message;
  with no background command, one line, and CR 610's local path.
- The marks stay as each row holds them today (critic finding 7): Claude Code `run-watcher`
  untested; Copilot `run-watcher` untested; T3 Code `run-watcher` proved, its `Monitor` way
  proved and its background-command way untested. The take-over wake (the Griller's session
  woken by the take-over line) is unproved on every host until the manual check (Evidence) runs
  there; no mark is raised by this CR without that run.
- `run-board` is not opened to the Griller on any host (offline-Q8): on a host that can run the
  board but not the watcher, the Griller continues locally.
- `list-sessions` is unchanged (CR 610's ask-the-user rule covers a seat it cannot tell).

### 4. Topics and other cards

- `topics/seat.md`: "Only the Chief of Staff starts the board and the watcher; their lines a
  Griller meets are the Chief of Staff's." becomes: only the Chief of Staff starts the board and
  its watcher; an isolated Griller starts the seatless watcher (`help griller-offline`); the Chief
  of Staff's lines a Griller meets stay the Chief of Staff's.
- `topics/board.md`: "A Griller, a Foreman, a Driver and the router never start it." keeps the
  four, and adds: an isolated Griller's seatless watcher starts one (`help griller-offline`).
- `topics/watcher.md`: one sentence: a Chief of Staff's watcher that finds a server a seatless
  watcher started takes it over; nothing for it to do, and the Griller's watcher links on.
- `topics/writer.md`: unchanged by this CR (CR 610 sends the Griller to `help griller-offline`).
- `chief-of-staff.md`, `session-start.md`: unchanged; the take-over is the watcher's and is
  covered by the one watcher-and-board yes.
- `griller.md` ("Started from the board", the board's Griller) is unchanged.
- `topics.json`: the size figures and any `roles` of the changed topics, as the tests hold them.

### 5. The project's rules (`AGENTS.md`)

The rule that lists who starts the forge hub ("started by a session's watcher, detached ..., when
none runs and the session holds the seat ..., or by the Chief of Staff on a host that cannot run
the watcher, or by `chantier webui`") gains, in the same PR and the rule's own style: or by a
seatless watcher (`watch --no-seat`), which an isolated Griller runs on the user's one yes, and
which takes no seat; such a server stops by itself 30 minutes after its last client or when a
seat holder's watcher takes it over (a clean stop after its writer's last cycle, then that
watcher's own start). The watchers' paragraph names the seatless watcher beside the Chief of
Staff's and the Foreman's: what it reads (the writer's `sync-*@1` lines and its own lines),
that it never ends on the seat, and its end (2 h with nothing to tell, or no link after a
take-over). Built on the owner's answers offline-Q1, Q2, Q7, Q8 and Q11 (2026-12-10), with no
measured cost.

## Out of scope

- The local path itself, the `--unpublished` flag, the narrowed refusals and their texts, and the
  topic's creation: CR 610.
- An offline board, an offline batch, an offline specification (offline-Q4), or any role but the
  Griller running a seatless watcher.
- A Griller starting the board alone (`run-board`), on any host (offline-Q8).
- A one-shot publication command, a change to `sync now`, a `sync now` run by the Griller
  (offline-Q2, offline-Q6).
- A Griller writing beside a live Chief of Staff whose writer is not running (offline-Q9).
- A take-over of a server started by hand, by `webui` or by `serve --seat`.
- The board's Griller (`board-griller`).
- Two machines talking to each other: a Griller's server on machine B and a Chief of Staff on
  machine A each publish through the git remote, as two writers on two machines do today;
  conflicts follow `help writer` (rebase, never a force push).

## Evidence

Tests (`skills/chantier/scripts/cli/tests/`, few, parametrized, in-process, with the fakes of
`watch_fakes.py`):

1. `test_watcher_autostart.py`, parametrized: `watch --no-seat` with no server and (a) no seat,
   (b) a seat naming another session, spawns `serve --stop-idle` with no `--seat` (the fake
   `spawn` records the argv), writes nothing in `seat.json`, and its start line names the started
   board; with a server running, it links and spawns nothing; with no session key, it ends with
   its line and spawns nothing; with a dev session of another build holding its seat, it spawns
   nothing and waits.
2. Same file: a seat holder's watcher that finds the recorded server marked as a seatless
   watcher's sends the clean stop, then spawns `serve --seat <session> --stop-idle`, and its start
   line carries the take-over clause; one finding a server with no such mark (started by hand or
   `webui`) joins it and stops nothing, as today.
3. `test_watch_events.py` (or a new `test_watch_seatless.py`): a seatless watcher fed a block
   holding `sync-conflict@1`, `sync-resumed@1`, `arrived@1`, `board@1`, `merged@1`,
   `checks-red@1` and `msg@1` tells only the two `sync-*` lines and moves its cursor past all;
   when the recorded server's PID changes, it prints the take-over line once and links from its
   cursor; it does not end when the seat is taken by another session; after 2 h with nothing to
   tell it ends with its idle line carrying `--no-seat`; with a seat held and no link after the
   take-over within the wait, it ends with its line and spawns nothing.
4. `test_watcher_line_seat.py` (or the `seat` command's test): `seat` in a session that does not
   hold the seat, with no writer, prints the `watch (no seat)` line with `--no-seat --after <n>`;
   with a live writer, or in the seat holder's session, it does not.
5. A structure test reading the shipped files at the head under test (`griller-skill.md`,
   `topics/griller-offline.md`, `topics/seat.md`, `topics/board.md`, `topics/watcher.md`, the
   three host JSON files, `AGENTS.md`): `griller` is in each `run-watcher` row's `roles` and in
   no `run-board` row's; each row's `mark` is unchanged from today's; the card no longer says
   "only the Chief of Staff does" for the watcher, says the board never, and names `help
   griller-offline`; the topic names the offer, the take-over and the watcher's end; neither the
   card nor the topic tells the Griller to run `sync now`; `AGENTS.md` names the seatless watcher
   in the hub's start list. The card and topic size figures the tests hold are updated.

`just scenario` (the long gate; the CR changes the CLI and the cards): its surface part runs, with
no server, a seatless watcher that starts the server; one inbox CR filed and one answer recorded
are published by the writer (the rig's bare remote holds them, once); then a seat is taken and a
seat holder's watcher started: the scenario checks one server serves after the take-over (one
`server` entry, a new PID, `hub.lock` held by it), the seatless watcher told the take-over line
and linked on, and no commit was lost or force-pushed.

Hosts: the change depends on each host's `run-watcher` row. Claude Code (untested) and T3 Code
(`Monitor` way proved) wake the Griller's session by `Monitor`'s block; Copilot (untested) by the
background shell's end. The take-over wake is unproved on every host until the manual check runs
there.

A manual check, the request's acceptance examples 3 and 5 (examples 1, 2 and 4 are CR 610's), on
the user's Windows machine before the PR is called ready, on the host the batch runs on: (3) a
Griller in a plain session, nothing running, offers the server; on yes its watcher starts it and
its writer publishes the filed CR and its answers with no manual git; (5) a Chief of Staff then
starts on the machine and runs its watcher: one server serves after the take-over, the Griller's
session is woken by the take-over line and grills on, nothing written is lost, no force push.

## Questions for the Chief of Staff

1. This CR builds on CR 610 (its `--unpublished` flag, its `writer:` line clause, its topic
   `griller-offline`). Both are in batch-35: should this CR record `depends.json` on CR 610 (or be
   stacked above it)? The spec-writer writes only this file and the summary.
