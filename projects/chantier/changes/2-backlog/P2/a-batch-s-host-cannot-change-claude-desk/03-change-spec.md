# Resume a batch on another host

## Goal

A batch started on one host (Claude Desktop) can be resumed on another (T3 Code). When its next
Foreman claims it there, the batch follows: the Foreman reads that host's rows, so it starts Drivers
the right way; its watcher starts; and the batch's cost still counts what was spent on the first
host, so the batch can be closed.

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
reader, and a transcript of the other host is refused. Hence part 3.

## What changes

Code paths are under `skills/chantier/scripts/cli/src/chantier/`.

### 1. `foreman set` moves the batch to the claiming session's host

In `_claim` (`commands/seat.py`), once the epoch is accepted, the host `detect_host()` gives is
compared with the batch's. When they differ, in the same write of the record:

- `host` becomes the new host, and one event is logged: kind `host`, with the new host, the old one
  and the epoch;
- each earlier claim with no host of its own gets the **old** host first. Otherwise an old claim,
  which defaults to the batch's host, would be read with the new host's reader;
- `timing` is read again for the new host (`read_timing`, `plugin_files.py`) and replaces the
  recorded one;
- `playbook` is kept as the batch opened with it. Models are not recorded: each start already reads
  the lists of the batch's host, so it now reads those of the new host.

The output gains one line after `foreman <session> epoch <n>` (and after the "recorded this session's
own thread id" line, when there is one):

```
host: batch-07 moved from claude to t3code
```

The Foreman's brief was written before the claim, with the old host's rows. So, on a move only, the
`next:` line tells it to run `$CHANTIER brief foreman --batch <batch> --epoch <n>` again and read its
file whole, for the new host's rows, timing and models. With no move the `next:` line stays as it is.

**Warnings.** They come after the `host:` line, only on a move, and never refuse the claim:

- no user file sets a `model` for any role on the new host: one line says so, names the host, and
  says the shipped lists apply (`$CHANTIER models` shows them). The CLI copies no list from the old
  host and writes none. `read_starts` (`plugin_lists.py`) gives the lists; one the user set carries a
  `layer`;
- the configuration cannot be read for the new host (a `chantier.yaml` that is not valid): the line
  gives the problem. The recorded timing is then removed, so `recorded_timing` answers with the new
  host's shipped defaults, never the old host's values.

**The batch does not move, and nothing new is printed, when:**

- the claim is refused (wrong epoch): nothing is written;
- the host is the same, or `detect_host()` knows none;
- the command runs for a client of the Board (`CHANTIER_VIA_SERVER`): its environment is not the
  typing session's, as `_claimed` already says;
- the detected host is `copilot` (out of scope as a target);
- the session is the batch's Chief of Staff, that is, its own transcript id is in
  `chief_sessions(d)` (direct mode, out of scope).

A move works in both directions between `claude` and `t3code`, and from `copilot` to either. There is
no new command or option.

### 2. `foreman transcript` records the T3 Code session's own id

On T3 Code, `_transcript` (`commands/seat.py`) records this session's own thread id whatever value is
typed, by the same rule as `foreman set` (`_claimed`): not under a Board, and not when the host gives
no id. When the two differ, it says so with the same line as `foreman set`:
`recorded this session's own thread id ($T3CODE_THREAD_ID), not <typed>`.

- A record that already holds the typed value is left as it is, as today: a Foreman that runs the
  command again after an upgrade must not be told that another one runs the batch.
- The refusal of a second session, "already run by transcript …; stop now", stays.
- On Claude Code and Copilot nothing changes.

The watcher's key and the record then agree, with no change in `forge/autostart.py`.

### 3. Each stint is priced by its own host

**The record.** `ClaimRecord` (`core/records.py`) gains `host: str | None = None`. `foreman
transcript` fills it with the host the session runs on; with no known host, or under a Board, with the
batch's. A claim with none reads as the batch's host. The Chief of Staff's own claims carry it too:
part 2 now records its thread id on T3 Code, which only the T3 Code reader can price.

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

The other readers of the batch's host (`activity`, `context_size`, `rails_idle`, `ready_line`, the
Board's state) follow the new host with no change of their own.

### 4. Docs

`docs/hosts.md`: a short paragraph says that a batch follows its Foreman to another host at
`foreman set`; what is read again (host rows, timing, models), what is kept (the agents, skills and
tools it opened with), that the new Foreman restarts the Drivers left on the old host, and that
Copilot is not a target. No card, host row or `CONSTITUTION.md` section changes: the CLI's output
guides the Foreman, and there is no new file, network use, git write or forge call.

### Existing tests that change

- `test_watcher_line_seat.py`: the two T3 Code cases of `CLAIMS` that keep an unrelated or partial
  typed value now record the own id; the T3 Code cases of `SETS` claim a `claude` batch, so they now
  also print the lines of a move, except under a Board.
- Fixtures that claim on `claude`, then rewrite `host` in `batch.json` (`t3_world.py`,
  `test_driver_elsewhere_cost.py`, `test_cost_copilot.py`, and `test_close_stopped_unreadable.py`
  where it prices), must give the claim the same host.

## Out of scope

- Drivers still running on the old host: the new Foreman restarts them.
- Copilot as a target.
- A Chief of Staff that changes host in direct mode: the batch's host stays.
- The write guard for `delegate_task` children, and the read-back of the Driver's model.
- A new command, and any copy of model lists from one host to another.
- Repairing past records: a batch already resumed on another host moves at its next Foreman claim.
- The opening brief in `4-batch/`: it keeps the host the batch opened on.
- The eval kit (`evals/kit/`), which reads one host per batch: no campaign changes host.

## Evidence

One parametrized test carries C1 to C4, as decided: a claim on another host, then the rows, the
watcher key and the cost. C5 to C7 extend existing tests where they can. All run in-process, with
made-up transcripts and a made-up T3 Code store (`cost_world.py`, `t3_world.py`).

Host matrix (batch's host, claiming host):

| From | To | Expected |
|---|---|---|
| `claude` | `t3code` | moves |
| `t3code` | `claude` | moves |
| `claude` | `claude` | no change |
| `claude` | `copilot` | no change of host |

- **C1**: after `foreman set` from the other host, `batch.json` holds the new host, its timing and the
  same `playbook`; there is one `host` event; the output holds one `host:` line, and its `next:` line
  names `brief foreman`. Both moving rows of the matrix.
- **C2**: after the move, `$CHANTIER host start-driver` and a new `brief foreman` give the new host's
  rows; on T3 Code, `start-driver` names `delegate_task`.
- **C3**: on T3 Code, `foreman transcript` typed with the Claude session id records the thread id and
  says so; the recorded id, kept as the key is, equals `session_key()`, and the CLI prints the
  Foreman's watcher line.
- **C4**: a batch with one Foreman stint and one Driver on each host costs the sum of the four, to the
  tenth of a cent, with no `unknown` part, in both moving directions; `close` is not refused for its
  cost. The first claim has no `host` in the prepared record, as an old one.
- **C5**: no move for the two other rows of the matrix, a refused epoch, a command under a Board, and
  the Chief of Staff's own claim: `host`, `timing` and the output's `next:` line are as before.
- **C6**: a Claude transcript named by a `claude` stint and by a T3 Code stint is priced once.
- **C7**: the model warning shows when no user file sets a model for the new host, and not when one
  does; with a `chantier.yaml` that is not valid, the claim passes, names the problem, and the timing
  shown is the new host's shipped one.
- **C8**: the cost tests of batches on one host pass with their expected figures and text unchanged.
- **C9**: `just check-changed <base>` passes, then the long gate (`scenario`) at the PR's head, as the
  project's rules ask for a change to the CLI.

Not proved by these: a real batch moved from Claude Desktop to T3 Code. The PR says so.

## Questions for the Chief of Staff

1. **Starting the Foreman on the new host.** Before the claim the batch still has its old host. So a
   Chief of Staff on T3 Code who runs `brief foreman` or `$CHANTIER host start-foreman` for a `claude`
   batch gets Claude Desktop's means and model, and `--offered` is refused. The answers move the host
   at the claim only, so this specification leaves it. Is that accepted, the Chief of Staff starting
   the thread by its own host's means, or should these two use the session's host when it differs?
2. **"No model list".** The shipped defaults give every host its lists, so none is ever without one.
   This specification reads the words as "the user's files set no model for the new host". Is that
   right?
3. **The Chief of Staff's own cost, outside the budget.** The answers price each Foreman stint by its
   host, not the Chief of Staff's sessions, which have no recorded host unless they claimed.
   `chief_read` keeps the batch's host, so after a move a Chief of Staff session of the old host shows
   as not read, with its cause. The batch's spend and `close` are not affected. Is that accepted?
