# Resume a batch on another host

## Goal

A batch started on one host (Claude Desktop) can be resumed on another (T3 Code), and the other way
round. The Chief of Staff starts the next Foreman by the new host's means. When that Foreman claims
the batch, the batch follows: the Foreman reads that host's rows, so it starts Drivers the right way;
its watcher starts; and the batch's cost still counts what was spent on the first host, so the batch
can be closed.

## Why

Today `host` is written once, by `open` (`new_record`, `commands/opening_record.py`). A batch opened
on Claude Desktop whose next Foreman runs in a T3 Code thread keeps `claude`, and three things break:

- its briefs and `$CHANTIER host` give Claude Desktop rows, such as starting a Driver by a background
  `Agent` where T3 Code wants `delegate_task`;
- the `claude` row makes the Foreman record `$CLAUDE_CODE_SESSION_ID`, while the watcher's key is
  the thread id (`session_key`, `forge/autostart.py`): they never match, so `status` says
  `foreman watch: not running`;
- the spend of Drivers started by `delegate_task` is not counted, so a budget cap does not stop them.

Changing `host` alone would break the cost: `cost_rows` reads every Foreman transcript with one host's
reader, and a transcript of the other host is refused. Hence part 4.

## What changes

Code paths are under `skills/chantier/scripts/cli/src/chantier/`.

**Which batches move.** Between `claude` and `t3code`, in both directions. `copilot` is neither a
source nor a target. Parts 1 and 2 use this one rule.

### 1. `foreman set` moves the batch to the claiming session's host

In `_claim` (`commands/seat.py`), once the epoch is accepted, the host `detect_host()` gives is
compared with the batch's. When they differ and the batch can move, in the same write of the record:

- `host` becomes the new host, and one event is logged: kind `host`, with the new host, the old one
  and the epoch;
- each earlier claim with no host of its own gets the **old** host first. Otherwise an old claim,
  which defaults to the batch's host, would be read with the new host's reader;
- `timing` and the team (`playbook`: the agents, skills and tools of each role) are read again for the
  new host (`read_timing` and `read_playbook`, `plugin_files.py`) and replace the recorded ones, in
  the form `open` records them (`_freeze_rules`, `commands/opening.py`). With no user file there is
  no team to record, and the old one is removed. From then on they are frozen again;
- models are not recorded, as today: each start reads the lists of the batch's host, so it now reads
  those of the new host.

The output gains one line:

```
host: batch-07 moved from claude to t3code
```

**The brief to read.** A brief printed from the new host already has its rows, timing and team (part
2). One printed on the old host does not. So, on a move only, the `next:` line adds that if the
brief's `=== host rows:` line does not name the new host, the Foreman runs
`$CHANTIER brief foreman --batch <batch> --epoch <n>` again and reads its file whole. With no move the
`next:` line stays as it is.

**Warnings.** They come after the `host:` line, only on a move, and never refuse the claim:

- no user file sets a `model` for any role on the new host: one line says so, names the host, and
  says the shipped lists apply (`$CHANTIER models` shows them). The shipped defaults give every host
  its lists, so "no model list" means this. The CLI copies no list from the old host and writes none.
  `read_starts` (`plugin_lists.py`) gives the lists; one the user set carries a `layer`;
- the configuration cannot be read for the new host (a `chantier.yaml` that is not valid): the line
  gives the problem, and says that the batch keeps the new host's shipped team and timing. The
  recorded ones are removed, so the old host's values never apply.

**The session's host differs, but the batch does not move.** The claim is accepted as today, and one
`host:` line gives the reason, such as:

```
host: batch-07 stays on claude: a batch does not move to or from copilot
```

- one of the two hosts is `copilot`;
- the session is the batch's Chief of Staff, that is, its own transcript id is in
  `chief_sessions(d)`: the reason is that a batch does not change host in direct mode.

**Nothing new is printed or moved** when the host is the same; when `detect_host()` knows none; when
the command runs for a client of the Board (`CHANTIER_VIA_SERVER`: its environment is not the typing
session's, as `_claimed` already says); or when the claim is refused (wrong epoch).

There is no new command or option.

### 2. Starting the Foreman from the new host

Before the claim, the batch still has its old host. So `$CHANTIER brief foreman` and
`$CHANTIER host start-foreman` use the **calling session's host** when it differs from the batch's and
the batch can move to it. Without this, the Foreman could not be started the new host's way.

- **`host start-foreman`** gives that host's row, and its first line reads `host: t3code (this
  session)`. Every other capability, and `host` with none, keep the batch's host.
- **`brief foreman`** uses that host for the whole brief: the wrapper and the short prompt, the
  `=== start` block (so `--offered` and `--provider` are accepted when that host is T3 Code), the host
  rows, the review steps, and the timing and team that the claim will record. It is read-only: the
  record moves at the claim only.
- **The batch's host applies** in direct mode (`steering` is `direct`); when the calling session is
  the one that steers the batch (the recorded Foreman, `records_foreman`); when one of the two hosts
  is `copilot`; under a Board; and when no host is known.

A Chief of Staff that stayed on the old host and starts a Foreman there after a move therefore gets
its own host's means, and that Foreman's claim moves the batch back.

### 3. `foreman transcript` records the T3 Code session's own id

On T3 Code, `_transcript` (`commands/seat.py`) records this session's own thread id whatever value is
typed, by the same rule as `foreman set` (`_claimed`): not under a Board, and not when the host gives
no id. When the two differ, it says so with the same line as `foreman set`:
`recorded this session's own thread id ($T3CODE_THREAD_ID), not <typed>`.

- A record that already holds the typed value is left as it is, as today: a Foreman that runs the
  command again after an upgrade must not be told that another one runs the batch.
- The refusal of a second session, "already run by transcript …; stop now", stays.
- On Claude Code and Copilot nothing changes.

The watcher's key and the record then agree, with no change in `forge/autostart.py`.

**The order of the lines.** CR-702 (`changes/4-batch/1-pending/702-session-declares-batch-progress-link`)
also adds lines to `foreman transcript`, and none to `foreman set`. Whichever of the two lands second
keeps both, in this order; each line is printed only in its case:

| | `foreman set` | `foreman transcript` |
|---|---|---|
| 1 | `foreman <session> epoch <n>` | `transcript <id>` |
| 2 | `recorded this session's own thread id …` | `recorded this session's own thread id …` |
| 3 | `host: …` (moved, or stays and why) | `steering direct: …` |
| 4 | the warnings of a move | CR-702's two lines, together: its instruction, then `progress link: …` |
| 5 | `next: …`, last | `watch: not running …`, last |

### 4. Each stint is priced by its own host

**The record.** `ClaimRecord` (`core/records.py`) gains `host: str | None = None`. `foreman
transcript` fills it with the host the session runs on; with no known host, or under a Board, with the
batch's. A claim with none reads as the batch's host. The Chief of Staff's own claims carry it too:
part 3 now records its thread id on T3 Code, which only the T3 Code reader can price.

**The reading.** `cost_rows` (`commands/cost/sessions.py`) no longer takes one host for the whole
batch; its five callers are `board/costs.py`, `commands/batch_status.py`, `commands/close_archive.py`,
`commands/closing.py` and `commands/cost/command.py`. For each steering transcript it uses the reader
of its claim's host, and a transcript with no claim uses the batch's. The rows are summed as today.
The rules to keep:

- **Windows.** `steering_windows` is unchanged: a stint ends where the next claim starts, whatever
  the hosts.
- **Drivers.** The T3 Code reader looks in T3 Code's store only for the agents recorded (`agent`
  events) during a T3 Code stint. A Driver recorded on Claude Desktop is a subagent of that Foreman's
  transcript and is already priced there; looked up in the store, it would add "a Driver's thread: not
  in T3 Code's store" and turn an exact cost into a floor.
- **No double count.** A Claude transcript that two stints reach is priced once, over the union of
  their windows, as `Shared` (`commands/cost/t3rows.py`) does between T3 Code threads. This case is
  real: a Foreman that recorded its `$CLAUDE_CODE_SESSION_ID` before this change, then claims again
  from the same thread, names the same Claude transcript twice.
- **Notes.** What the cost says is not measured on a host (`_explain_notes`, `T3_NOTE`,
  `orchestration_share`) applies as soon as one stint ran on that host.
- **Refusals.** A steering transcript that cannot be read still refuses with its cause, as today. A
  batch that ran on one host gives the same figures and text as today.

### 5. A Driver of the old host that the record still holds

The new Foreman restarts these Drivers. Until it clears or replaces the recorded agent, the other
readers of the batch's host (`activity`, `context_size`, `rails_idle`, `ready_line`, the Board's
state) follow the new host with no change of their own. After a move from T3 Code to Claude Code, the
held id has no Claude transcript:

- `status` says `activity <cr> not measured`, and never that the Driver was stopped;
- `pause` refuses or passes by the CRs' states, as today, whatever the host;
- `close` lists the held agent as one that cannot be read ("no transcript found") and gives today's
  ways out: `agents set <cr> - --epoch <n>`, or `--stopped <name>` on the user's word. With a live
  lease it says to wait for its end. It never says that the Driver runs, or that it ended.

After a move from Claude Code to T3 Code, the leases judge, as on any T3 Code batch.

### 6. Docs and project rules

- `docs/hosts.md`: a short paragraph says that a batch follows its Foreman to another host at
  `foreman set`, between Claude Code and T3 Code only; how the Foreman is started from the new host;
  what is read again (host rows, timing, team, models); and that the new Foreman restarts the Drivers
  left on the old host.
- `docs/agents-and-models.md`: the two sentences that say a running batch keeps the timing, and the
  agents, skills and tools, it opened with add "until it moves to another host".
- `CONSTITUTION.md`, `host`: "the batch's recorded host, else the session's" gains the case of
  `start-foreman`. `brief`: one sentence says which host the Foreman's brief uses. No new exception:
  there is no new file, network use, git write or forge call.
- No card and no host row changes: the CLI's output guides the Foreman.

### Existing tests that change

- `test_watcher_line_seat.py`: the two T3 Code cases of `CLAIMS` that keep an unrelated or partial
  typed value now record the own id; the T3 Code cases of `SETS` claim a `claude` batch, so they now
  also print the lines of a move, except under a Board.
- Fixtures that claim on `claude`, then rewrite `host` in `batch.json` (`t3_world.py`,
  `test_driver_elsewhere_cost.py`, `test_cost_copilot.py`, and `test_close_stopped_unreadable.py`
  where it prices), must give the claim the same host.

## Out of scope

- Drivers still running on the old host: the new Foreman restarts them.
- Copilot, as a source or a target.
- A Chief of Staff that changes host in direct mode: the batch's host stays.
- The write guard for `delegate_task` children, and the read-back of the Driver's model.
- A new command, and any copy of model lists from one host to another.
- Repairing past records: a batch already resumed on another host moves at its next Foreman claim.
- The opening brief in `4-batch/`: it keeps the host the batch opened on.
- The eval kit (`evals/kit/`), which reads one host per batch: no campaign changes host.

## Known limits

- **The Chief of Staff's own cost, outside the budget.** Its sessions have no recorded host unless
  they claimed the batch, and `chief_read` reads them by the batch's host. After a move, a session of
  the old host shows there as not read, with its cause. The batch's spend and `close` are not
  affected. Accepted.
- **A configuration that is not valid at the move.** The team and timing are not read again when the
  file is repaired: the batch keeps the new host's shipped ones until its next move. The warning says
  so.

## Evidence

One parametrized test carries C1 to C4, as decided: a claim on another host, then the rows, the
watcher key and the cost. The others extend existing tests where they can. All run in-process, with
made-up transcripts and a made-up T3 Code store (`cost_world.py`, `t3_world.py`).

Host matrix (batch's host, claiming host):

| From | To | Expected |
|---|---|---|
| `claude` | `t3code` | moves |
| `t3code` | `claude` | moves |
| `claude` | `claude` | no change, nothing new printed |
| `t3code` | `t3code` | no change, nothing new printed |
| `claude` | `copilot` | stays, one line with the reason |
| `copilot` | `t3code` | stays, one line with the reason |

- **C1**: after `foreman set` from the other host, `batch.json` holds the new host, its timing and its
  team (a user's agent set for the old host only is gone, one set for the new host is there); there is
  one `host` event; the output holds one `host: <batch> moved from <old> to <new>` line, and its
  `next:` line names `brief foreman`. Both moving rows of the matrix.
- **C2**: after the move, `$CHANTIER host start-driver` and a new `brief foreman` give the new host's
  rows; on T3 Code, `start-driver` names `delegate_task`.
- **C3**: on T3 Code, after the move, `$CHANTIER foreman transcript <Claude session id> --epoch <n>`
  prints `transcript <thread id>`, then `recorded this session's own thread id ($T3CODE_THREAD_ID),
  not <Claude session id>`. Then `$CHANTIER status` prints:
  - in that session, with no watcher: `watch: not running: for the Foreman, start in the background:
    <CLI> watch --after <n>`;
  - in the Chief of Staff's session: `foreman watch: not running`, and `foreman watch: running` once
    the watcher lock of the Foreman's thread is held.
- **C4**: a batch with one Foreman stint and one Driver on each host costs the sum of the four, to the
  tenth of a cent, with no `unknown` part, in both moving directions; `close` is not refused for its
  cost. The first claim has no `host` in the prepared record, as an old one.
- **C5**: the batch does not move for the four other rows of the matrix, a refused epoch, a command
  under a Board, and the Chief of Staff's own claim: `host`, `timing`, the team and the `next:` line
  are as before. With `copilot` on either side, and for the Chief of Staff's claim from another host,
  the claim passes and prints one `host: <batch> stays on <host>: <reason>` line; the other cases
  print none.
- **C6**: a Claude transcript named by a `claude` stint and by a T3 Code stint is priced once.
- **C7**: the model warning shows when no user file sets a model for the new host, and not when one
  does; with a `chantier.yaml` that is not valid, the claim passes, names the problem, the record
  holds no team, and the timing shown is the new host's shipped one.
- **C8**: the cost tests of batches on one host pass with their expected figures and text unchanged.
- **C9**: `just check-changed <base>` passes, then the long gate (`scenario`) at the PR's head, as the
  project's rules ask for a change to the CLI.
- **C10**: before the claim, from a session that does not steer, on T3 Code with a `claude` batch and
  the reverse: `$CHANTIER host start-foreman` and `$CHANTIER brief foreman` give the calling session's
  host (row, `=== start` block, `=== host rows:` line, timing and team), `--offered` is accepted on
  T3 Code, `$CHANTIER host start-driver` still gives the batch's host, and `batch.json` is unchanged.
  The batch's host is given instead for a direct batch, for the recorded Foreman, and for a session on
  Copilot.
- **C11**: a batch moved from `t3code` to `claude` whose CR still holds its T3 Code Driver: `status`
  succeeds and says `activity <cr> not measured`, with no "stopped from outside"; `pause` refuses for
  a live CR with today's text, and passes once every CR is merged; `close` is then refused with the
  held id, "no transcript found" and the two ways out, and passes the idle check after
  `agents set <cr> - --epoch <n>`.
- **C12**: `foreman set` and `foreman transcript` print their lines in the order of part 3's table,
  CR-702's two lines included once both are in.
- **C13**: read at the head under test, not from a copy: `CONSTITUTION.md` and the two docs pages say
  what part 6 asks.

Not proved by these: a real batch moved from Claude Desktop to T3 Code. The PR says so.
