# A Griller with no server: grill locally, start one to publish

## Goal

A user opens a plain session on a machine where no Chief of Staff runs (none started yet, or one
on another machine it cannot reach, behind a corporate firewall for instance) and starts a
Griller. Today the Griller reads `writer: not running` in `$CHANTIER seat`, records nothing and
waits for a Chief of Staff (`griller-skill.md`, "Never"); `file` and `summary set` are refused by
the store (`store/surface.py`, `check_publish`). The owner wants the Griller to work there:

- it says it sees no Chief of Staff and offers to start the surface server for its session; the
  server's writer then publishes the Griller's files (offline-Q1, offline-Q2);
- what it records is published by the server's writer, by itself, as today (within 5 minutes of a
  change); the Griller runs no `sync now` after an answer (offline-Q6, which supersedes offline-Q3's
  "after each answer");
- it files and grills; the specification waits for a Chief of Staff (offline-Q4, repeated in the
  first offline-Q6);
- when the user says no, or the server does not start, it files and grills anyway in the normal
  Markdown layout, says nothing is published, and a server started later publishes the same files
  (offline-Q5);
- when a Chief of Staff later starts on that machine, it takes the server over: the Griller stops
  its own background server and keeps, or restarts, its watcher (offline-Q1).

There is no separate "offline mode" and no offline file format: the files are the CR folder's
usual files, and publication is the writer's usual commit, rebase and push (offline-Q1).

## Decisions of the grill (02-answers.md)

| Answer | Decision | Where it lands below |
|---|---|---|
| offline-Q1 | No offline mode. A Griller that sees no Chief of Staff offers to start the server for its session. A Chief of Staff started later on the machine takes the server; the Griller stops its background server and keeps or restarts its watcher. | Areas 1, 2, 3 |
| offline-Q2 | "Démarrer le serveur": publication is the server's writer, started by the Griller. No one-shot publication command; `sync now` keeps its present behaviour. | Areas 2, 5 |
| offline-Q3 | Publish after each answer of the grill. Superseded by the second offline-Q6: the cadence is the writer's own. | Area 4 |
| offline-Q4 | An isolated Griller files and grills; no spec-writer or spec-critic until a Chief of Staff is there. | Area 1 |
| offline-Q5 | On a no, or a server that does not start: file and grill locally, say nothing is published; a server started later publishes. | Areas 1, 5 |
| offline-Q6 (first) | "A Griller with no Chief of Staff does not end with a spec": repeats offline-Q4. | Area 1 |
| offline-Q6 (answer) | The server's writer publishes by itself, as today; the Griller runs no `sync now` after an answer. | Area 4 |
| offline-Q7 | The Griller's watcher tells "the essentials": publication problems, the take-over by a Chief of Staff, and its own end. | Area 2 |
| offline-Q8 | A host that runs the board but not the watcher: the Griller continues locally (writes, does not publish). | Areas 1, 3 |
| offline-Q9 | A live Chief of Staff on this machine whose watcher the user declined: as today, the Griller records nothing. | Areas 1, 5 |

The merged request (`intake/merged-allow-isolated-grillers-to-start-the-sur.md`) adds one
constraint, kept: the existing publishing and collaboration safeguards stay (one writer per
surface and machine, no force push, conflicts surfaced), and nothing assumes two machines can talk
to each other.

## Words

- **Isolated Griller**: a Griller session whose `$CHANTIER seat` shows the writer `not running` or
  `stopped` on this machine and no live Chief of Staff on this machine (the seat is free, or names
  a session the host's reference, `$CHANTIER host list-sessions`, does not show alive here). A
  seat naming a Chief of Staff on another machine counts as "no Chief of Staff here": the Griller
  cannot see it, and the owner's case is precisely that one.
- **Griller's server**: the surface server an isolated Griller started, with its watcher, on the
  user's yes.

## What changes

### 1. The Griller's card (`skills/chantier/references/griller-skill.md`)

- **Start**, a new step after "Seat": an isolated Griller says in one line, in the user's
  language, that it sees no Chief of Staff on this machine, and asks once per session, by
  `$CHANTIER host ask-questions`: "I start the surface server for this session, so that what we
  write is published?" with two options, start it (recommended) and continue locally. The
  question explains in one sentence that the server runs in the background while the session
  lasts, publishes the surface through the user's own git, and yields to a Chief of Staff that
  starts on this machine.
- A yes: start the Griller's watcher by the host row (`$CHANTIER host run-watcher`), which starts
  the server (area 2). The yes holds for the session, as the Chief of Staff's does: a later start
  or restart of the Griller's server goes on without asking.
- A no, a server that does not come up (the watcher's line saying so), or a host whose
  `run-watcher` row gives the Griller no way to run its watcher (offline-Q8, area 3): go on. The Griller files
  and grills as usual, and says once per episode, in one line, that its writes are kept on this
  machine and not published, and that a surface server started later (its own or a Chief of
  Staff's) publishes them.
- The "Never" line "In a planning surface: ... with `writer: not running` or `stopped` in
  `$CHANTIER seat`, record nothing, say so in one line and wait for a Chief of Staff to start the
  server" is replaced by: commit, pull and push nothing in a planning surface; with the writer not
  running or stopped and no live Chief of Staff on this machine, the Start step above applies;
  with the writer not running or stopped and a live Chief of Staff on this machine holding the
  seat (the user declined its watcher), record nothing, say so in one line and wait for that Chief
  of Staff to start the server, as today (offline-Q9).
- The "Never" line "Start the board or the watcher; only the Chief of Staff does" becomes: start
  the board or the watcher only as an isolated Griller, on the user's yes (the Start step); never
  while a live Chief of Staff on this machine holds the seat.
- **How far an isolated Griller goes** (offline-Q4), a new line in "How you grill": an isolated
  Griller files, triages to a priority row and grills; at "grilled enough" it records the
  destination as usual, then tells the user the specification waits for a Chief of Staff, and
  starts no spec-writer or spec-critic. A Griller beside a live Chief of Staff on this machine
  keeps today's rules (it starts the spec-writer on the user's word).
- The ending's `[griller→chief-of-staff] <slug> specified` line and `triage --ready` stay for a CR
  that was specified; an isolated Griller sends neither, since it specifies nothing.

### 2. The Griller's server and watcher (CLI: `hub/watch_seat.py`, `hub/autostart.py`, `hub/feed.py`, `board/seats.py`)

Today a watcher starts a server only for the session that holds the seat (`seat_rule`), and a
Griller takes no seat. This CR adds a watcher that holds no seat:

- **Start.** A watcher run for a session that does not hold the seat, with the flag the CLI names
  for it (provisional name: `watch --no-seat`; the CLI knows no role, so the flag says what the
  watcher does, not who runs it), starts the server, detached, by the same `spawn` as today, when
  none runs for the surface on this machine and the seat names no session alive on this machine.
  With a server already running, it links to it and starts nothing. It takes no seat and writes
  nothing in `seat.json`.
- **Life.** The server it starts stops by itself as a watcher's server does today (30 minutes
  after its last subscribed client, `--stop-idle`), and when a Chief of Staff takes it over (next
  point). The Griller's watcher, as its subscribed client, keeps it alive while the session runs.
- **Take-over by a Chief of Staff** (offline-Q1). When a Chief of Staff on this machine takes the
  seat and runs its watcher while the Griller's server runs, the Chief of Staff's server serves the
  surface and the Griller's stops: the Griller's watcher tells its session one line (provisional
  text: `watch: a Chief of Staff (<link>) took the surface server`), the server it started stops
  cleanly, after its writer's last cycle (as `server.stop` stops a board today: no kill, nothing
  written lost), and the Chief of Staff's watcher starts its own server as it does when none runs.
  The Griller's watcher links again to the new server from its cursor (as a watcher does after a
  restart today); when it cannot, the Griller restarts it by the host row. Who sends the stop, and
  whether the Chief of Staff's session joins and then replaces the running server or the
  Griller's ends first, is implementation; the behaviour is: one serving process per surface and
  machine at every moment (`chantier/hub.lock`), no write lost, the Griller's session told in one
  line and grilling on.
- **What it tells** (offline-Q7, "the essentials"). The Griller's watcher wakes its session only
  for: publication problems (the writer's states that need a hand: `conflict`, `blocked`,
  `stopped`, `offline`), the take-over line above, and its own end. It tells nothing else: no
  arrivals, no board writes, no batches, merges, PRs or stacks (those stay the Chief of Staff's and
  the Foreman's watchers').
- **Forge.** The Griller's server reads the forge as any server does: only for a running or
  paused batch's PRs while a client is subscribed. An isolated Griller's surface usually has none.

### 3. Host rows (`skills/chantier/references/hosts/claude-code.json`, `copilot.json`, `t3code.json`)

The `run-watcher` and `run-board` rows list the roles that may use them (`chief-of-staff`,
`foreman`, ...): add `griller` to `run-watcher` on each host whose watcher row exists, with the
flag of area 2 named in the row's way. A host with no background command: the Griller says it in
one line and continues locally (area 1's no path). The `run-board` row (the board alone, on a host
that cannot run the watcher) is not opened to the Griller: on such a host it continues locally,
writing without publishing (offline-Q8).

### 4. Publication cadence: the writer's own (offline-Q6, superseding offline-Q3)

The Griller adds no publication step to the grill. With a writer running (the Griller's or a
Chief of Staff's), the server's writer publishes what the Griller records by itself, as today:
it commits, rebases and pushes the published paths within 5 minutes of a change, and retries on
its own after an `offline`, a `conflict` or a `blocked` state (`help writer`). The Griller runs no
`$CHANTIER sync now` after an answer or after `file`. A publication problem reaches the Griller
through its watcher (area 2, offline-Q7), and the Griller says it in one line once per episode and
grills on; it never stops the grill for it.

### 5. The store's refusal with no writer (`store/surface.py`, `writer/lines.py`, `store/base.py`)

Today `SurfaceStore.check_publish` refuses any published write with no live writer
(`lines.refusal`: "`<command>`: the surface's writer is not running: nothing written; for the
Chief of Staff: ..."). For offline-Q5 a Griller's own writes must go through:

- A published write whose paths all lie in the inbox (`1-inbox/`) or the backlog
  (`2-backlog/P1`...`P4`) is written with no live writer, and the command adds one line in place of
  the refusal (provisional text: `writer: not running: written on this machine, not published; a
  surface server started later publishes it`). This covers `file`, `summary set` and `triage` to a
  priority row, the commands an isolated Griller runs (`triage <folder> --priority`, `summary
  lint`, `summary set`, `file`).
- Every other published write keeps today's refusal: `3-ready`, `4-batch/`, the archives, the
  trash, `seat.json`, the project's `chantier.yaml` (board and `models set`), and a move out of the
  inbox or backlog into them. A batch, the configuration and the seat are never written unpublished.
- A writer in `stopped` is treated as not running for this rule.
- The store does not tell a Griller from another caller (the CLI knows no role): the case of a
  live Chief of Staff on this machine whose watcher the user declined (offline-Q9) is held by the
  Griller's card (area 1), which records nothing there, not by the store.
- The writer needs no change to publish these files later: its cycle reads
  `git status --porcelain=v1 -z --untracked-files=all` on the published paths
  (`writer/git_ops.py`, `writer/paths.py`) and commits what it finds, whoever wrote it and when.
  The arrivals line (`arrived@1`) of another machine's pull is unchanged.
- `sync now` keeps its present behaviour and texts (offline-Q2): with no writer it still answers
  that none runs; no one-shot publication command is added.

The refusal texts that name only the Chief of Staff (`START` in `writer/lines.py`: "for the Chief
of Staff: start the watcher, ...") name the Griller's way too where a Griller reads them (`seat`'s
`writer:` line): provisional addition "; for an isolated Griller: offer the surface server
(`help griller-offline`)". The `writer:` line texts of the other states are unchanged.

### 6. Topics and other cards

- New topic `skills/chantier/references/topics/griller-offline.md` (registered in
  `references/topics.json`, serving `griller`): the isolated Griller's question, its yes and no
  paths (the host with no watcher row included), the take-over, the local line, what its watcher
  tells, that publication is the writer's own (no `sync now` by the Griller), the case of a live
  Chief of Staff with no writer (record nothing), and that the specification waits for a Chief of
  Staff. `griller-skill.md` keeps one line per rule and names the topic.
- `topics/writer.md`: its last sentence "A Griller with the writer not running or stopped records
  nothing." becomes "A Griller with the writer not running or stopped: `help griller-offline`."
- `topics/seat.md`: "Only the Chief of Staff starts the board and the watcher; their lines a
  Griller meets are the Chief of Staff's." becomes: only the Chief of Staff starts the board and
  its watcher, but an isolated Griller its own (`help griller-offline`); the Chief of Staff's
  lines a Griller meets stay the Chief of Staff's.
- `topics/board.md`: "A Griller, a Foreman, a Driver and the router never start it." keeps the
  Foreman, Driver and router, and names the isolated Griller's exception by its topic.
- `topics/watcher.md`: one sentence: a Chief of Staff whose watcher finds a Griller's server
  running takes it over (area 2); nothing for it to do.
- `chief-of-staff.md` is unchanged: the Chief of Staff's own rule (with the writer not running,
  record nothing until it starts the server) stays.
- `griller.md` ("Started from the board", the board's Griller) is unchanged: that run always has a
  server.

### 7. The project's rules (`AGENTS.md`)

The rule that lists who starts the forge hub ("started by a session's watcher ... when none runs
and the session holds the seat ..., or by the Chief of Staff on a host that cannot run the
watcher, or by `chantier webui`") gains the isolated Griller's seatless watcher, its stop on a
Chief of Staff's take-over, and the store's local write of inbox and backlog paths with no writer
("chantier writes only in the planning folder" is unchanged: the write is in it). The text is
changed in the same PR, in the rule's own style, naming the owner's answers offline-Q1 to Q9
(2026-12-10) and "no measured cost". The watchers' paragraph names the Griller's seatless
watcher's tells (offline-Q7) beside the Chief of Staff's and the Foreman's.

## Out of scope

- An offline board, an offline batch, offline specification (offline-Q4) or any role but the
  Griller working with no server.
- A one-shot publication command, or any change to `sync now` (offline-Q2), and a `sync now` run
  by the Griller after an answer (offline-Q6).
- An isolated Griller on a host that can run the board but not the watcher starting the board
  alone (offline-Q8).
- A Griller writing beside a live Chief of Staff whose writer is not running (offline-Q9).
- The board's Griller (`board-griller`, `griller.md` "Started from the board").
- Two machines talking to each other: a Griller's server on machine B and a Chief of Staff on
  machine A each publish through the forge's git remote, as two writers on two machines do today;
  their conflicts follow `help writer` (rebase, never a force push).
- The Chief of Staff's rule with no writer (it still records nothing until it starts the server).

## Evidence

Tests (`skills/chantier/scripts/cli/tests/`, few and parametrized, in-process, as the project's
rules ask):

1. `test_writer_commands.py` (or the store tests): with no `writer` entry, `file` into the inbox,
   `summary set` on an inbox and a `2-backlog/P2` folder, and `triage --priority P1` succeed, write
   the usual files, and print the `not published` line; the same with a `stopped` entry.
2. Same file, parametrized: with no writer, `triage --ready` (to `3-ready`), `order add`, an
   `open`, `models set` and a `seat take` keep today's refusal text, exit 2, nothing written.
3. `test_writer_cycle.py`: files written with no writer, then a writer cycle started: it commits
   and pushes them (the rig's bare remote shows the commit); nothing is duplicated.
4. `test_watcher_autostart.py`: a seatless watcher (the area 2 flag) with no server and a free
   seat spawns `serve ... --stop-idle` (the fake `spawn` records the argv) and takes no seat; with
   a seat naming a session alive here, it spawns nothing and ends with its line; with a server
   running, it links and spawns nothing.
5. `test_watch_*`: a seatless watcher whose server is replaced by a Chief of Staff's (the record's
   `server` entry names a new PID, the seat now held) prints the take-over line once and links to
   the new server from its cursor; it tells a `writer` `conflict` line and does not tell a
   `merged@1`, `checks-red@1`, `arrived@1` or `board@1` line (offline-Q7).
6. A structure test reads the shipped `griller-skill.md`, `topics/griller-offline.md`,
   `topics/writer.md`, `topics/seat.md`, `topics/board.md` and the three host files at the head
   under test: the old "record nothing, ... wait for a Chief of Staff" sentence is gone from
   `griller-skill.md` in its no-Chief-of-Staff form and kept for a live Chief of Staff with no
   writer (offline-Q9), `griller` is in each `run-watcher` row's roles and in no `run-board` row's
   (offline-Q8), neither `griller-skill.md` nor `topics/griller-offline.md` tells the Griller to
   run `sync now` (offline-Q6), and `griller-offline` is in `topics.json` for the role `griller`.
   The card size figures the tests hold are updated.

`just scenario` (the long gate): the scenario's surface part runs one Griller step with no server
(file an inbox CR, record one answer, `summary set`), then starts the server and checks that the
writer published both commits to the remote. Host matrix (the change depends on the host's
`run-watcher` row):

- Claude Code: the seatless watcher runs by its Monitor row; the take-over line wakes the session.
- T3 Code: the same by its row; the row is marked not proved until a real run.
- Copilot: the same by its row, or one line and the local path when its row has no background
  command.

A manual check, the request's acceptance examples, run once on the user's Windows machine before
the PR is called ready: (1) board and watcher stopped, a Griller files and records answers;
(2) it does not stop on `writer: not running`; (3) with the network, its server publishes with no
manual git; (4) with the network cut, files stay, the line says not published, and once the
network is back the writer publishes; (5) with a Chief of Staff starting meanwhile, one server
serves after the take-over, nothing lost, no force push.

## Questions for the Chief of Staff

None. The four questions of the previous draft are answered by offline-Q6 (the writer's own
cadence, no `sync now` by the Griller), offline-Q7 (what the watcher tells), offline-Q8 (local
path on a host with the board but no watcher) and offline-Q9 (record nothing beside a live Chief
of Staff with no writer).
