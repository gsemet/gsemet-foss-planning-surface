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
- when a Chief of Staff later starts on that machine, it takes the server over, by its watcher or
  by its `serve --seat`: the server the Griller started stops cleanly, the Chief of Staff's
  serves, and the Griller keeps, or restarts, its watcher (offline-Q1);
- on a no, a server that does not start, a server that runs with no live writer, or a host that
  can run the board but not the watcher, the Griller goes on locally, unpublished, as CR 610
  delivers (offline-Q5, offline-Q8).

This CR is the second of two (offline-Q10, « Deux »). It builds on CR 610
`offline-griller-and-on-demand-surface-sy` (batch-35, `4-batch/1-pending/`): the isolated
Griller, its `--unpublished` writes, the `writer:` line's Griller clause and the topic
`griller-offline` are that CR's. This CR adds the server, the watcher and the take-over: the
drafted specification's sections 2, 3 and 7 (`intake/first-part-spec-before-split.md`) and the
spec critic's findings 2, 3, 5, 7 and 8 on the unsplit draft (`intake/critic-findings.md`), then
the spec critic's findings 1 to 7 on this specification (`work/critic-findings.md`), settled by
the user (`02-answers.md`, "Settled by the critic's recommended options").

The CR folder's `depends.json` (`{"after": ["offline-griller-and-on-demand-surface-sync"]}`)
names CR 610: `slugify` cuts the slug to `offline-griller-and-on-demand-surface-sy`, which is
`cr_slug` of CR 610's folder (`commands/opening.py`, `_dependency`), so the entry resolves.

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
| offline-Q9 | A live Chief of Staff on this machine whose watcher the user declined: record nothing, as today. | Area 1 (no offer there); area 2 (no server started beside a seat) |
| offline-Q10 | Two CRs: this one is the server, its watcher, the take-over (sections 2, 3, 7). | Whole spec |
| offline-Q11 | « batch-35 ». | Destination |
| First critic, finding 2 | A seat the Griller cannot tell alive: ask the user once and follow the answer. | Area 1 (CR 610's rule, applied before the offer) |
| First critic, finding 3 | The take-over is under the Chief of Staff's one watcher-and-board yes; the Chief of Staff takes the server, the Griller's stops. | Area 2, "Take-over" |
| First critic, finding 5 | The Griller's watcher ends after 2 h with nothing to tell, and when a Chief of Staff on this machine holds the seat and it cannot link again; the Griller restarts it at the user's next message, with no new question. | Area 2, "End" |
| First critic, finding 7 | Each host's mark as its row holds it; the take-over wake unproved on every host until the manual check. | Area 3, Evidence |
| First critic, finding 8 | Name the printed line that gives an isolated Griller its watch command; not `TAKE_SEAT_FIRST`. | Area 2, "The command" |
| Finding 1 (user, 2026-12-10) | A server is started only at the start the user's yes covered; after a take-over or at any restart, none while the seat names a session: the watcher ends with its line and the Griller applies the isolation test again. | Area 1 "Restart"; area 2 "The flag", "End" |
| Finding 2 (user, 2026-12-10) | A Chief of Staff's `serve --seat` takes the Griller's server over too, as its watcher would. | Area 2, "Take-over" |
| Finding 3 (user, 2026-12-10) | With the writer `stopped`, no offer and no `watch (no seat)` line: CR 610's local path, saying a Chief of Staff restarts the board. | Words; area 1; area 2 "The command", "What it tells" |
| Finding 4 (user, 2026-12-10) | The end of a publication problem (`sync-resumed@1`) does not wake the Griller; it is told with the next block. | Area 2, "What it tells" |
| Finding 5 (applied) | The docs that restate the hub's start rule, `server.stop`'s senders, and each host's `run-watcher` proof name the seatless watcher and the take-over. | Area 4 |
| Finding 6 (applied) | The `run-watcher` rows say the Griller has no pull path (`watch --once`): where the end wakes no turn, one line and CR 610's local path. | Area 3 |
| Finding 7 (applied) | The `depends.json` question dropped: the entry resolves to CR 610. | Goal; no question left |

The merged request's constraint holds: one writer per surface and machine, no force push,
conflicts surfaced, and nothing assumes two machines can talk to each other.

## Words

- **Isolated Griller**: as CR 610 defines it (`help griller-offline`): a Griller whose
  `$CHANTIER seat` shows the writer `not running` or `stopped`, with a seat free or naming a
  session not alive on this machine (a seat it cannot tell: the user's answer). `seat.json` is
  never published, so the seat names only a session of this machine.
- **Server with no live writer**: a server recorded and live whose writer is `stopped`, or an
  older board serving with no writer (the `writer:` line's `older` case, `writer/lines.py`). An
  isolated Griller that meets one gets no offer (finding 3): the seatless watcher would only link
  to it and nothing would be published.
- **Seatless watcher**: a watcher run with the new flag (provisional `watch --no-seat`) by a
  session that holds no seat. The CLI knows no role: the flag says what the watcher does.
- **Griller's server**: the surface server a seatless watcher started.
- **Covered start**: the launch of a seatless watcher by the Griller after it applied the
  isolation test, at the user's yes or at a restart at the user's next message (finding 1). Only
  a covered start may start a server while the seat names a session.

## What changes

### 1. The Griller's card (`skills/chantier/references/griller-skill.md`) and its topic

- **Start**, after step 1 "Seat": an isolated Griller (CR 610's test, a seat it cannot tell asked
  of the user first) whose `seat` shows no server running (the writer `not running`, with no
  older board) says in one line, in the user's language, that it sees no Chief of Staff on this
  machine, and asks once per session, by `$CHANTIER host ask-questions`, whether to start the
  surface server for this session so that what it records is published. Two options: start it
  (recommended) and continue locally. The question says in one sentence that the server runs in
  the background while the session lasts, publishes the surface through the user's own git, and
  yields to a Chief of Staff that starts on this machine.
- **A server with no live writer** (the writer `stopped`, or an older board with no writer;
  finding 3): no offer. CR 610's local path, its line saying that a Chief of Staff restarts the
  board. A `stopped` that comes later, while the Griller's watcher runs, reaches the Griller
  through `seat`'s `writer:` line at its next write (CR 610's), not through the watcher.
- **Yes**: start the seatless watcher by the host row (`$CHANTIER host run-watcher`), with the
  command `$CHANTIER seat` prints for it (area 2, "The command"); the watcher starts the server.
  The yes holds for the session: a later start of the watcher goes on without asking (as the
  Chief of Staff's yes does).
- **Restart** (finding 1, first critic's finding 5): after its watcher ended (its end line), the
  Griller starts it again at the user's next message, with no new question, but only after
  applying the isolation test again: still isolated, with no server running, it starts it (a
  covered start); a server running (a Chief of Staff's, say), it starts it too, and the watcher
  links; not isolated with no server (a live Chief of Staff holds the seat with its watcher
  declined, offline-Q9), it starts nothing and records nothing.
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
  and it grills on, never stopping the grill for it; the end of the problem, told with the next
  block, in no line of its own; the take-over, in one line; its watcher's end, by the restart
  rule above.
- `topics/griller-offline.md` (CR 610's topic) gains the offer and when it is not made (a server
  with no live writer), the yes and no paths, the host with no watcher row and no pull path, the
  take-over, what the watcher tells, its end and the restart rule. The card keeps one line per
  rule and names the topic.

### 2. The seatless watcher and the Griller's server (CLI)

Files: `hub/watch.py`, `hub/watch_seat.py`, `hub/watch_lines.py`, `hub/watch_cmd.py`,
`hub/feed.py` (`serve_argv`), `hub/autostart.py` (`watch_command`, `not_running_line`), the
`watch` declaration (`declare/`), `board/command.py` (`_joined`, `board`), `board/restart.py`
(the `server.stop` call), `board/seats.py`, `hub/state.py` (the `server` entry), `commands/seat`
(its printed lines).

Today a watcher starts a server only for the session that holds the seat
(`watch_seat.seat_rule`); with none, it ends (`NO_SEAT`, `NO_KEY`, `SEAT_LINE`). A lost link is
retried after `RETRY_S`, and with no server recorded goes back to `start_board()`
(`hub/watch.py`, `connect`, `_link`). A board started by `serve --seat` follows its seats
(`board/seats.py`); one started with no `--seat` (as `webui` starts it) follows none and stops
only by hand or after `IDLE_STOP_S` (30 min) with no client. A second `serve --seat` registers
its seat on the board that runs (`board/command.py`, `_joined`) and replaces nothing.

- **The flag** (finding 1). `watch --no-seat` runs a watcher that takes no seat, writes nothing in
  `seat.json`, and skips the seat rule at its launch only: with no server recorded and live, it
  starts one, detached, by the same `spawn` as today, as `serve --stop-idle` with no `--seat` (it
  follows no seat), and marks it in its `server.json` `server` entry as a seatless watcher's (the
  field's name is the implementer's). That launch is the covered start (Words), whatever the seat
  says: the Griller judged the seat. During its run, once its first link is made, it never starts
  a server while the seat names a session: a lost link with no server recorded (the take-over's
  gap, a server that died) and a seat naming a session make it wait for a server as a lost link
  does today, then end by its end rule (below); with the seat free, it may start one again by the
  same `spawn`. With a server already running, it links and starts nothing. The dev-build rule
  is kept (`autostart.other_dev_build`: a chantier dev session's seat with another build: no
  server, it links when that board runs). It needs a session key: with none (`NONE`), it ends
  with one line saying so, no server started. `--no-seat` with `--once` is refused as
  meaningless; `watch --no-seat` in the session a batch records as its Foreman is refused with
  one line (the Foreman's watcher keeps its own rules).
- **The command** (first critic's finding 8, finding 3). `$CHANTIER seat`, in a session that does
  not hold the seat, with the writer `not running` and no server live (no older board), prints
  one more line after CR 610's `writer:` line (provisional text: `watch (no seat): for an
  isolated Griller, on the user's yes, in the background: <cli> watch --no-seat --after <n>`), the
  cursor being the journal's last seq. With the writer `stopped`, an older board with no writer,
  or a live writer, it prints no such line. `TAKE_SEAT_FIRST` and the other `watch: not running`
  lines are the Chief of Staff's and are unchanged. The seatless watcher's own `still running` and
  idle lines print its command with `--no-seat` (`watch_command` carries it), so a restart from
  the last line keeps it.
- **Life of the Griller's server.** It stops by itself 30 minutes after its last subscribed
  client (`--stop-idle`), as a watcher's server does today, and at a take-over (next point). The
  Griller's watcher, its subscribed client, keeps it alive while it runs. Its writer, forge hub
  and journal are any server's: it reads the forge only for a running or paused batch's PRs while
  a client is subscribed (an isolated Griller's surface usually has none).
- **Take-over by a Chief of Staff** (offline-Q1, first critic's finding 3, finding 2). Two
  starters take the Griller's server over, both under the Chief of Staff's one watcher-and-board
  yes:
  - a watcher that holds the seat (the Chief of Staff's), when it finds the recorded server
    marked as a seatless watcher's;
  - `serve --seat <id>` (with or without `--forge-always`, the Chief of Staff's start on a host
    that cannot run the watcher), when the board that runs is marked as a seatless watcher's: it
    takes it over in place of registering its seat on it (`_joined`).

  The take-over: the Griller's server is stopped cleanly, after its writer's last cycle, by the
  same `server.stop` op `serve --restart` sends today (`board/restart.py`: no kill, nothing
  written lost; refused, and tried again, while a client's command runs), then the starter starts
  its own server as it does when none runs (the watcher: `serve --seat <id> --stop-idle`; `serve
  --seat`: itself, with its own flags, `--forge-always` included), and says so in its start line
  (provisional clause: `; took over the server a seatless watcher started (PID <old>)`). At every
  moment one process serves the surface on this machine (`chantier/hub.lock`). Who sends the stop
  and how the lock passes is the implementer's, within these rules. A server started by hand, by
  `webui` or by `serve --seat` (no seatless mark) is not taken over: today's join is unchanged.
- **The Griller's watcher at a take-over.** It sees the recorded server's PID change (today's
  `watch_confirm.moved`), tells its session one line (provisional text: `watch: a Chief of
  Staff's session took over the surface server of <project> (PID <new>); still watching`), and
  links to the new server from its cursor. It never stops on the seat moving to a Chief of Staff:
  it has no seat. In the take-over's gap (the old server stopped, the new one not yet recorded),
  it starts none, the seat naming the Chief of Staff's session (the flag, above). When it cannot
  link to the new server within the 20 s a watcher waits today (`SILENT_S`, `START_S`), it ends
  with its end line (next point).
- **End** (first critic's finding 5). The seatless watcher ends: 2 h after its start or its last
  line that wakes, with nothing to tell (its own idle line, provisional: `watch: no publication
  event for <project> in 2 h; ended: for an isolated Griller, start again at the user's next
  message: <command>`); and when, a seat being held on this machine, it has no link within the
  wait and starts no server (provisional: `watch: the surface server of <project> did not answer
  and the seat names a session; ended: start again at the user's next message, after the
  isolation test: <command>`). In both cases the Griller starts it again at the user's next
  message, with no new question, after the isolation test (area 1, "Restart"). A plain
  (non-stream) run also ends after each block it tells, as every watcher does.
- **What it tells** (offline-Q7, « l'essentiel », findings 3 and 4). The seatless watcher wakes
  its session only for: the writer's journal lines that wake today and need a hand
  (`sync-conflict@1`, `sync-blocked@1`, `sync-late@1`), the take-over line, and its own end. It
  tells `sync-resumed@1` with its next block, waking nothing, as today (`hub/schemas.py`: its
  `wakes` is False). The writer's `stopped` has no journal line (`writer/record.py` writes only
  `server.json`) and is not told by the watcher (area 1). It passes every other line, moving its
  cursor: no `arrived@1`, `board@1`, `config@1`, `merged@1`, `checks-red@1`, `pr-conflicting@1`,
  `wait-cleared@1`, `msg@1`, `issue@1`, no forge check of the net (`watch_net.py`), no stack line
  (`watch_stack.py`), no `state:` line. Those stay the Chief of Staff's and the Foreman's.
- **Locks and lines elsewhere.** It holds its watcher lock (`chantier/watch-<project>/<session>.lock`)
  like any watcher. `not_running_line` and `status`'s `watch: not running` line stay the Chief of
  Staff's and the Foreman's: a session that does not hold the seat is told nothing by them, as
  today.

### 3. Host rows (`skills/chantier/references/hosts/claude-code.json`, `copilot.json`, `t3code.json`)

- `run-watcher`: add `griller` to `roles` on the three hosts, with sentences in `means` (in each
  way, on T3 Code): the Griller runs the `watch (no seat)` command `$CHANTIER seat` printed, by
  the same way as the Chief of Staff (Claude Code: `Monitor` with `--stream`; T3 Code: its first
  way whose tool is in the session's list, `Monitor` with `--stream`, else the background
  command; Copilot: the background shell, no `--stream`), with no `schedule_task` heartbeat (the
  Griller has no batch); at the expiry of a `Monitor`, it is not armed again: started again at
  the user's next message, after the isolation test; with no background command, one line, and
  CR 610's local path.
- The pull path (finding 6). Copilot's row ("Until then the Chief of Staff also runs the printed
  `watch --once` command at each user message") and T3 Code's background-command way ("At each
  user message, run the printed `watch --once` ...") gain: the Griller has no pull path
  (`--no-seat` with `--once` is refused); where its watcher's end starts no turn, one line and
  CR 610's local path.
- The marks stay as each row holds them today (first critic's finding 7): Claude Code
  `run-watcher` untested; Copilot `run-watcher` untested; T3 Code `run-watcher` proved, its
  `Monitor` way proved and its background-command way untested. The take-over wake (the Griller's
  session woken by the take-over line) is unproved on every host until the manual check
  (Evidence) runs there; no mark is raised by this CR without that run.
- `run-board` is not opened to the Griller on any host (offline-Q8): on a host that can run the
  board but not the watcher, the Griller continues locally.
- `list-sessions` is unchanged (CR 610's ask-the-user rule covers a seat it cannot tell).

### 4. Topics, other cards and the docs

- `topics/seat.md`: "Only the Chief of Staff starts the board and the watcher; their lines a
  Griller meets are the Chief of Staff's." becomes: only the Chief of Staff starts the board and
  its watcher; an isolated Griller starts the seatless watcher (`help griller-offline`); the Chief
  of Staff's lines a Griller meets stay the Chief of Staff's.
- `topics/board.md`: "A Griller, a Foreman, a Driver and the router never start it." keeps the
  four, and adds: an isolated Griller's seatless watcher starts one (`help griller-offline`); a
  Chief of Staff's `serve --seat` takes such a board over rather than joining it.
- `topics/watcher.md`: one sentence: a Chief of Staff's watcher that finds a server a seatless
  watcher started takes it over; nothing for it to do, and the Griller's watcher links on.
- `topics/writer.md`: unchanged by this CR (CR 610 sends the Griller to `help griller-offline`).
- `chief-of-staff.md`, `session-start.md`: unchanged; the take-over is the watcher's or `serve
  --seat`'s and is covered by the one watcher-and-board yes.
- `griller.md` ("Started from the board", the board's Griller) is unchanged.
- `topics.json`: the size figures and any `roles` of the changed topics, as the tests hold them.
- Docs (finding 5), each in its own style:
  - `CONTRIBUTING.md`, the forge hub paragraph ("started by a session's watcher, detached, when
    none runs and the session holds the seat, ... or by the Chief of Staff on a host that cannot
    run the watcher"; "one a watcher started stops by itself ...") and the watchers' sentence
    after it: the seatless watcher as a starter, its server's stop at a take-over, and what the
    seatless watcher reads and when it ends.
  - `docs/web-board.md`, "Started by a watcher": the same starter, and that a seat holder's
    watcher or `serve --seat` takes such a board over (a clean stop after its writer's last
    cycle, then its own start).
  - `docs/proofs/claude-code.md`, `copilot.md`, `t3code.md`, each `## run-watcher` section: one
    Griller line, unproved, with its trial (the manual check below: the seatless watcher started,
    the server it starts, the take-over line waking the Griller's session).

### 5. The project's rules (`AGENTS.md`)

The rule that lists who starts the forge hub ("started by a session's watcher, detached ..., when
none runs and the session holds the seat ..., or by the Chief of Staff on a host that cannot run
the watcher, or by `chantier webui`") gains, in the same PR and the rule's own style: or by a
seatless watcher (`watch --no-seat`), which an isolated Griller runs on the user's one yes, and
which takes no seat; such a server stops by itself 30 minutes after its last client or when a
Chief of Staff's session takes it over (its watcher holding the seat, or its `serve --seat`): a
clean stop after its writer's last cycle, then that session's own start. The sentence on
`server.stop` ("any board, whoever started it, stops on a private-key client's `server.stop` ...:
`chantier serve --restart` sends it, ... run by the Chief of Staff on the user's yes each time")
gains the take-over as its second sender, under the Chief of Staff's one watcher-and-board yes,
and only for a board a seatless watcher started (finding 5). The watchers' paragraph names the
seatless watcher beside the Chief of Staff's and the Foreman's: what it reads (the writer's
`sync-*@1` lines and its own lines), that it starts a server only at its launch while the seat
names a session, that it never ends on the seat, and its end (2 h with nothing to tell, or no
link while the seat names a session). Built on the owner's answers offline-Q1, Q2, Q7, Q8 and Q11
and the user's choice of the critic's options (2026-12-10), with no measured cost.

## Out of scope

- The local path itself, the `--unpublished` flag, the narrowed refusals and their texts, and the
  topic's creation: CR 610.
- An offline board, an offline batch, an offline specification (offline-Q4), or any role but the
  Griller running a seatless watcher.
- A Griller starting the board alone (`run-board`), on any host (offline-Q8).
- A one-shot publication command, a change to `sync now`, a `sync now` run by the Griller
  (offline-Q2, offline-Q6).
- A Griller writing beside a live Chief of Staff whose writer is not running (offline-Q9).
- A new journal line for the writer's `stopped`; a restart of a server with no live writer by the
  Griller (finding 3: a Chief of Staff restarts the board).
- A take-over of a server started by hand, by `webui` or by `serve --seat`.
- The board's Griller (`board-griller`).
- Two machines talking to each other: a Griller's server on machine B and a Chief of Staff on
  machine A each publish through the git remote, as two writers on two machines do today;
  conflicts follow `help writer` (rebase, never a force push).

## Evidence

Tests (`skills/chantier/scripts/cli/tests/`, few, parametrized, in-process, with the fakes of
`watch_fakes.py`):

1. `test_watcher_autostart.py`, parametrized: `watch --no-seat` launched with no server and (a) no
   seat, (b) a seat naming another session, spawns `serve --stop-idle` with no `--seat` (the fake
   `spawn` records the argv), writes nothing in `seat.json`, and its start line names the started
   board; with a server running, it links and spawns nothing; with no session key, it ends with
   its line and spawns nothing; with a dev session of another build holding its seat, it spawns
   nothing and waits.
2. Same file, parametrized on the starter: a seat holder's watcher, and `serve --seat <id>` with
   and without `--forge-always`, that find the recorded server marked as a seatless watcher's
   send the clean stop, then start their own server (the watcher spawns `serve --seat <session>
   --stop-idle`; `serve` serves with its own flags), and their start line carries the take-over
   clause; each finding a server with no such mark (started by hand or `webui`) joins it and stops
   nothing, as today.
3. `test_watch_events.py` (or a new `test_watch_seatless.py`): a seatless watcher fed a block
   holding `sync-conflict@1`, `sync-resumed@1`, `arrived@1`, `board@1`, `merged@1`,
   `checks-red@1` and `msg@1` tells the two `sync-*` lines, is woken by `sync-conflict@1` only, and
   moves its cursor past all; fed `sync-resumed@1` alone it does not wake; when the recorded
   server's PID changes, it prints the take-over line once and links from its cursor; it does not
   end when the seat is taken by another session; after its first link, with no server recorded
   and the seat naming a session, it spawns nothing and ends after the wait with its end line;
   with the seat free in the same case, it spawns again; after 2 h with nothing to tell it ends
   with its idle line carrying `--no-seat`.
4. `test_watcher_line_seat.py` (or the `seat` command's test), parametrized: `seat` in a session
   that does not hold the seat, with no writer and no server, prints the `watch (no seat)` line
   with `--no-seat --after <n>`; with the writer `stopped`, an older board with no writer, a live
   writer, or in the seat holder's session, it does not.
5. A structure test reading the shipped files at the head under test (`griller-skill.md`,
   `topics/griller-offline.md`, `topics/seat.md`, `topics/board.md`, `topics/watcher.md`, the
   three host JSON files, `AGENTS.md`): `griller` is in each `run-watcher` row's `roles` and in
   no `run-board` row's; each row's `mark` (and each T3 Code way's) is unchanged from today's;
   Copilot's row and T3 Code's background-command way say the Griller has no pull path; the card
   no longer says "only the Chief of Staff does" for the watcher, says the board never, and names
   `help griller-offline`; the topic names the offer, the case of a server with no live writer,
   the take-over, the watcher's end and the restart after the isolation test; neither the card
   nor the topic tells the Griller to run `sync now`; `AGENTS.md` names the seatless watcher in
   the hub's start list and the take-over beside `server.stop`. The card and topic size figures
   the tests hold are updated.

`just scenario` (the long gate; the CR changes the CLI and the cards): its surface part runs, with
no server, a seatless watcher that starts the server; one inbox CR filed and one answer recorded
are published by the writer (the rig's bare remote holds them, once); then a seat is taken and a
seat holder's watcher started: the scenario checks one server serves after the take-over (one
`server` entry, a new PID, `hub.lock` held by it), the seatless watcher told the take-over line
and linked on, and no commit was lost or force-pushed.

Hosts: the change depends on each host's `run-watcher` row. Claude Code (untested) and T3 Code
(`Monitor` way proved) wake the Griller's session by `Monitor`'s block; Copilot (untested) by the
background shell's end, with no pull path for the Griller. The take-over wake is unproved on
every host until the manual check runs there.

A manual check, the request's acceptance examples 3 and 5 (examples 1, 2 and 4 are CR 610's), on
the user's Windows machine before the PR is called ready, on the host the batch runs on: (3) a
Griller in a plain session, nothing running, offers the server; on yes its watcher starts it and
its writer publishes the filed CR and its answers with no manual git; (5) a Chief of Staff then
starts on the machine and runs its watcher: one server serves after the take-over, the Griller's
session is woken by the take-over line and grills on, nothing written is lost, no force push. Its
date and result go in the host's `run-watcher` proof section.

## Questions for the Chief of Staff

None. The `depends.json` question of the previous draft is closed: the entry resolves to CR 610
(Goal). The critic's findings 1 to 4 were settled by the user's choice of the recommended options
(2026-12-10), and findings 5 to 7 are applied.
