# Study: the Foreman as a long task held by a server

A Griller's study (2026-12-01), on the owner's word: study only, no specification, no code, the
CR stays in `2-backlog/P3`. Sources: `01-intent.md`, `02-answers.md` (Q1 to Q4), `AGENTS.md`,
`skills/chantier/references/floor.md`, `foreman.md`, the host rows
`references/hosts/t3code.json` and their proofs `docs/proofs/t3code.md`, the topics
`lost-restart`, `lost-context`, `host-compact-t3code`. Nothing here was tried for this study.

## (a) What the owner wants, and the hosts that matter

From the answers:

- **Q1, the goal**: a batch runs alone for days. With the application closed or the machine
  restarted, it is taken up where it was, with no one starting it again.
- **Q2, what runs**: the same Foreman, same cards, hosted by a server as a headless agent,
  started again when it dies; its context and its compactions stay (it is not a fresh Foreman each
  time).
- **Q3, who talks to it**: the board and the Chief of Staff, equally; every action from both.
- **Q4, operations not allowed in advance**: a way to validate the legitimate ones must exist; how
  is open.

What it is not: a new orchestrator written in server code (Q2 refused that), nor a Foreman that
decides more than today (the floor stays; see (d)).

Hosts, in order:

1. **T3 Code**, first: the owner reports far fewer problems there. Its own architecture already
   puts the agent threads in a server process (the T3 Code server), the window being one client;
   `schedule_task` with `bindToCurrentThread` wakes a thread (seen firing on 2026-12-01).
   `start-foreman`, `heartbeat`, `message-session` and `resume-subagent` are still **untested**
   there.
2. **Claude Code / Claude Desktop**: where the long Foreman sessions were measured (up to 79 h,
   522 agents, 9 compactions in one session). Headless `claude -p` is what the board's Griller
   uses today.
3. **Copilot**: not in scope until 1 and 2 are proved (as for the board's Griller).

## (b) How a hosted Foreman could work

Two readings of "hosted by the server". The study recommends trying the first before building the
second; the owner chose B1 first (server-foreman-Q9, 2026-12-01).

### B1. On T3 Code: the host's server holds the Foreman, chantier's server only relays

- **Start**: unchanged: the Chief of Staff starts the Foreman as a T3 Code thread
  (`t3_thread_launch`), on the user's go. The thread lives in the T3 Code server, not in the
  window: closing the window does not end it (to prove).
- **Death and restart**: a T3 Code scheduled task bound to the Foreman's thread, armed at its
  start, fires every N minutes; its prompt is the Foreman's wake (`next --epoch`). If the last turn
  died (provider error, T3 server restart), the next firing starts a new turn **in the same
  thread**: same conversation, same context, compactions kept (Q2). Drivers die with a T3 server
  restart (proved: "all subagents and background tasks were stopped"); the existing new-epoch path
  (`lost-restart`) restarts them from the record.
- **Machine restart**: needs the T3 Code server to start with the session and its scheduled tasks
  to fire again. Not tried; may need the OS to start T3 Code at login.
- **Messages**: the board writes a `board@1` journal line (as it does today for a drop on the
  running batch); the Foreman's own watcher, which already reads `merged@1`, `checks-red@1` and
  `wait-cleared@1`, would also carry the board's lines addressed to its batch. The chantier server
  still messages no agent. The Chief of Staff keeps `t3_thread_send`.
- **Context**: no compaction hook on T3 Code; the reload after a compaction is manual
  (`chantier reload`). A Foreman alone for days has no one to say it: the scheduled wake prompt
  would carry `chantier reload` when the context fell (to define and prove).

### B2. Anywhere: chantier's server runs a headless host CLI as the Foreman

- **Start**: on the user's go (from the board or the Chief of Staff), `chantier serve` starts the
  host's headless CLI (`claude -p`) with the Foreman's brief, as it starts the board's Griller.
- **Life**: a `-p` run ends at the end of its turn; the Foreman needs to stay up for days with
  its Drivers running beside it. Two ways: one long process fed by stdin
  (`--input-format stream-json`, each event a turn), or one run per event resumed with
  `--resume` (like the Griller). In both, the Drivers are subagents of that process: they die with
  it. Not tried: a `-p` process alive for days, 20 agents at once in it, `ScheduleWakeup` and
  `Monitor` in `-p`.
- **Death and restart**: the server watches its own child by its handle (never by name, floor 10),
  restarts it with `--resume` of the same conversation (Q2), as a new epoch so the Drivers restart
  from the record. A restart loop needs a bound (for instance: three deaths in an hour ends in an
  ask to the user, no fourth start).
- **Messages**: the server passes to the run the board's words and the Chief of Staff's words, and
  the watcher's events, as the Griller gets the typed text today. This is the server messaging an
  agent: the main rule change (c).
- **Context**: auto-compaction happens inside the host CLI; chantier's compaction hook is a
  Claude Code hook, so a run that loads none of the user's settings (as the Griller's) must load
  the plugin's hook explicitly, or the server sends `chantier reload` after a compaction it sees in
  the stream.
- **Limits** seen on 2026-11-25: a `-p` run has `Agent` and `SendMessage` but none of Claude
  Desktop's session tools (task list, title, wrap-up); the Foreman card's title step and
  `foreman set <session id>` need a headless form.

Cost in both: the Foreman carries its whole context across restarts (Q2), about 180k tokens on
average in the measured sessions; resuming keeps paying for it where a fresh Foreman from the
record would not. The idle wakes (17 to 19 % of its cost, `foreman-idle-wakes`) stay.

## (c) Rules that would change, quoted, and the risk of each

| Rule (quoted) | B1 | B2 | Risk |
|---|---|---|---|
| AGENTS.md, server: "it never edits a batch and never messages an agent" | kept (journal line read by the Foreman's watcher) | changed: the server passes words and events to its Foreman run | a board client with the private key steers a batch; the board speaks plain HTTP, so on the network the words travel in clear |
| AGENTS.md: "it takes its dependencies like the rest of the CLI and knows no role but the board's Griller" | kept | a second named role, `foreman` | the CLI's "roles as data" weakens; each host's headless flags must give the Foreman's full tool set (more than the Griller's four commands) |
| AGENTS.md, Griller: "at most one run per planning surface ... at most 10 minutes per run, and no process between two runs" | kept | a new, separate limit for the Foreman (one per batch, days) | a stuck or looping run spends unseen; needs a spend and restart bound |
| AGENTS.md: a board "stops by itself when its seat leaves or 30 minutes after its last subscribed client"; `server.stop` "refused while a client's command runs" | kept | the server stays while its Foreman runs; `server.stop` and `serve --restart` must pause the batch or be refused | a board restart kills the Foreman and all Drivers (a new epoch each time) |
| AGENTS.md: the hub "records nothing in a batch, runs no git and messages no agent" | kept | kept (the Foreman records through the CLI, as today) | none if the server never records itself |
| AGENTS.md: the Foreman's watcher "reads only that batch's `merged@1`, `checks-red@1` and `wait-cleared@1` lines" | widened to the board's lines for its batch | same | a board line taken as an order without the user behind it; must keep the private key and the user's word |
| AGENTS.md writes list ("chantier writes only in the planning folder ... ") | an OS autostart of T3 Code (if needed) is the user's own setting | the server keeps the run's handle and state; an autostart of `chantier serve` at login would be a new write outside the list | an autostart is a durable change to the user's machine; it needs the user's yes and a named exception |
| foreman.md, Never 5: "Obey your chat but for "stop" and "hold" ... Please give orders to the Chief of Staff." | changed: orders from the board too (Q3) | same | two sources of orders: they must go through the same record (`order`), never both acted on |
| foreman.md, Start: "Set your prompt's session title", `foreman set <session id>` | kept | a headless identity (the run's id) | an id the seat and `status` cannot link to a session |
| floor 7: "Only the user starts work." | a restart is a continuation of the go, not new work | same | a restart that starts a CR the user had not let start; restart only what the record had running |
| floor 10: "Never stop a process by name or pattern; use `close --yes` only on the user's yes." | kept | the server stops its own child by handle only | a supervisor that "cleans up" by name would break it |

## (d) Validating an operation not allowed in advance

The floor stays: 1 (no merge without the user's word), 6 (an irreversible release action waits
for the user), 7 (only the user starts work), 9 (a refusal reported with its exact text, never
worked around), 10 (no process stopped by name). Options:

1. **Refuse and ask (today's rule, made reachable)**: the run works from an allow list; a refused
   operation stops that unit, the Foreman records an ask with the refusal's exact text, the user
   answers on the board or in the Chief of Staff, and the answer goes back as an `order`. Simple,
   safe; the batch waits while the user is away, which is against Q1 only for that unit.
2. **The host's permission request, routed to the user**: Claude's headless permission prompt
   (`--permission-prompts host`, listed by `claude --help` 2.1.326, not tried) or T3 Code's own
   pending requests: the run blocks on the request, the server or T3 Code shows it on the board and
   to the Chief of Staff, the user says yes or no once. Keeps 1, 6, 9 (the user decides, no
   workaround). Risk: a request waiting for days holds the Foreman's turn; a timeout must end as a
   refusal, reported verbatim, never as a yes.
3. **Each legitimate operation becomes a chantier command** (as `chantier push` did for the force
   push, from 13 measured classifier refusals): one allow rule covers chantier, and the CLI's rails
   decide. Strongest, no prompt at all; grows the CLI, and AGENTS.md asks for a measured cost per
   new tool.
4. **A broad allow or an automatic classifier**: rejected: a refusal by a classifier is a lost
   Driver (measured), and a broad allow lets a run do what no one validated (against 1 and 9).

Recommended: 3 for the frequent operations, measured from the refusals of the existing batches,
and 2 for the rest, with option 1 as the end of a timed-out request.

## (e) What must be true on T3 Code, and what was never tried

Must be true (none tried for this item):

- A Foreman thread started by `t3_thread_launch` keeps running with the T3 Code window closed.
- A thread-bound `schedule_task` fires while no one is in the thread, after a T3 server restart and
  after a machine restart, and its prompt starts a new turn in the same thread with its context.
- A delegated Driver's death in a T3 server restart reaches the Foreman as a notice (proved for
  direct mode on 2026-11-30) and the new-epoch path restarts it.
- The Foreman's watcher (`watch --stream` under a background command or the scheduled task) wakes
  the Foreman thread with no one watching.
- A permission request of a T3 Code thread can wait and be answered from another client (the phone,
  the board) or from the Chief of Staff's thread.
- The compaction of a long T3 Code thread does not lose the Foreman's rules without a reload.

Never tried anywhere: a Foreman of more than a few hours on T3 Code; `start-foreman`,
`heartbeat`, `message-session`, `resume-subagent` on T3 Code (rows marked untested); a headless
`claude -p` alive for days with subagents; `--permission-prompts host`.

## (f) A cut into small CRs

1. **Trial: a T3 Code Foreman left alone** (first slice, no product code): an eval batch on T3
   Code, its Foreman thread with a bound scheduled wake; close the window, restart the T3 server,
   restart the machine; with no action of the user after the go. Proof: the batch's events show
   each Driver restarted on a new epoch and the batch reaching its last CR, and the proofs file
   marks `start-foreman` and `heartbeat` proved (or names what failed). This answers B1 or B2.
2. **The Foreman's wake after a death** (cards and host row): the wake prompt and the bound
   schedule as the Foreman's start step on T3 Code, with the reload after a compaction. Proof: a
   killed provider turn resumed by the next firing.
3. **The board as a second channel** (Q3): the board's order lines read by the Foreman's watcher,
   the Foreman card's Never 5 changed, both channels going through `order`. Proof: an order typed
   on the board done with the Chief of Staff's session closed.
4. **Validation** (Q4/Q5): the measured list of refused operations, then option 3 for the top ones
   and option 2 for the rest. Proof: a refused operation answered from the phone, the unit going
   on, the exact text in the record.
5. **Start after a reboot**: the OS autostart, on the user's yes, if slice 1 shows it is needed.
6. **B2, chantier's server holds a headless Foreman**: only if slice 1 fails or for Claude
   Desktop; its own grill (rule changes of (c)).
7. **The session Foreman's future** (Q7): kept as is, or replaced once 1 to 4 are proved.

## (g) Open questions for the owner (behaviour)

- **Q5, validation**: when the Foreman, alone, meets an operation no rule allowed, should the
  unit wait for your yes (on the board or the phone), and what happens if you do not answer:
  the unit stays blocked, or it is handed back blocked after a delay?
- **Q6, after a reboot**: must the batch go on by itself after the machine restarts (something
  starts at login without you), or is it enough that it goes on as soon as you open T3 Code?
- **Q7, the session Foreman**: once the hosted Foreman works, does the Foreman in a session of its
  own stay as a choice, or is it replaced?
- **Q8, hosts**: T3 Code only at first, or Claude Desktop (and Copilot) too before it is called
  done?
