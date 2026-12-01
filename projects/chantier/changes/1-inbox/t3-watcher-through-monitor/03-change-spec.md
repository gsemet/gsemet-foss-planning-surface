# On T3 Code, the watcher streams through Monitor and a task keeps it

## Goal

On T3 Code, a steering session (the Chief of Staff, the Foreman, the Chief of Staff in direct mode)
whose agent has the `Monitor` tool runs the watcher through it: the watcher keeps running after each
event and wakes the session at each one, instead of ending and being started again at every event.
When `Monitor` expires (30 minutes at most), the session arms it again. An agent without `Monitor`
keeps today's background command, which ends at each event. Every such session also has one
scheduled task that checks its watcher and starts it again, so that a watcher the host stopped does
not stay dead; the task goes away when the batch closes.

The way is chosen by the tools the session really has, not by the provider's or the host's name.
Each way is one small entry of the host's data (the tool it needs, what to do, tried or not), so
that a future tester adds the way of their own agent by a pull request, with no refactor and no
local setting.

The README says chantier fits Claude Code best, notably thanks to `Monitor`.

## Today

Paths are relative to `skills/chantier/` unless they say otherwise; the CLI's code is under
`scripts/cli/src/chantier/`, its tests under `scripts/cli/tests/`.

- `references/hosts/t3code.json`, row `run-watcher` (untested): the printed `watch --after ...`
  command "verbatim in a background shell (no `--stream`: it exits after each event block so
  completion wakes the session)", and `watch --once` at each user message "until reactive wake is
  confirmed on the active provider".
- `references/hosts/claude-code.json`, row `run-watcher`: `Monitor`, "with no timeout", running the
  printed command, which ends with `--stream`.
- `hub/autostart.py`: `STREAM_HOSTS = frozenset({"claude"})`; `watch_command(repo, n)` adds
  `--stream` only on Claude Code. Every restart command the watcher prints goes through it:
  `not_running_line`, and in `hub/watch.py` `Watch.tell` (`STREAM_TOLD`) and `Watch.lines`
  (`EVENTS_END`, `IDLE_END`, `FOREMAN_EVENTS_END`, `FOREMAN_IDLE_END`, `hub/watch_lines.py`).
- `host_rows.py`: a row is `capability`, `name`, `roles`, `means` (2 to 4 lines, 160 characters at
  most, no history), `mark`; `row_lines` prints it for `chantier host` (`commands/host.py`) and for
  the briefs (`commands/brief.py`, `_rows`). A row has no way to hold several alternatives.
- `references/topics/host-heartbeat-t3code.md`: the steering session's heartbeat is a scheduled
  task (`schedule_task`), deleted at every pause. Nothing keeps the Chief of Staff's watcher, and
  nothing keeps a watcher across a pause.
- Observed on T3 Code (`intake/request.md`, `intake/trial-result.md`): on the Claude provider the
  Claude Code harness offers `Monitor` (each output line wakes the thread; at most 30 minutes) and
  a background shell is stopped after at most 2 hours, which killed the Chief of Staff's watcher in
  a quiet period; on the Antigravity provider (Gemini) there is no `Monitor`, the end of a
  background command wakes the agent and a printed line does not, and T3 Code's `schedule_task`
  tools are declared to it.

## 1. A host row can hold ways

`host_rows.py`:

- A row may carry an optional `ways` list, in the JSON of any host. Each way is an object with
  `tool` (the name of the tool the session must have, as the session sees it in its own tool list,
  or a plain description for the way any agent has, such as `a background command`), `means` (1 to
  4 lines, 160 characters at most each, no history: the same `HISTORY` check as a row's means) and
  `mark` (`proved` or `untested`). A new frozen dataclass `HostWay` holds it; `HostRow` gains
  `ways: tuple[HostWay, ...]`, empty when the key is absent. A bad way is the same precondition
  failure as a bad row, naming the file, the row and the way's index.
- Order is meaning: the session uses the first way whose `tool` is in its own tool list; the last
  way is the one for any agent, and is used by a session that has none of the others' tools (an
  agent never tried included).
- `row_lines` prints, after the row's means (and its untested sentence), each way as
  `  way: <tool> (<mark>)`, its means indented by four spaces, and on a way not proved
  `    This path was never tried for real here.` (`UNTESTED`, indented). `chantier host` and the
  briefs print the ways with no other change.
- Adding a way is one JSON object in the host's file and one paragraph in its proof file (section
  4); no code changes. `docs/proofs/t3code.md` says so in one short "Adding a way" paragraph under
  `## run-watcher` (a `###` heading, so the proof-heading test still matches).
- No other host's row gains ways in this change.

## 2. T3 Code's `run-watcher` row

`references/hosts/t3code.json`, row `run-watcher` (roles `foreman`, `chief-of-staff`, mark
`untested`):

- Its means (at most 4 lines), in substance:
  1. Use the first way below whose tool is in this session's own tool list; with none, the last.
  2. Also arm one recurring `schedule_task` bound to this thread (`bindToCurrentThread: true`), at
     the interval of question 1, whose prompt runs `$CHANTIER status` and, on its
     `watch: not running` line, starts the watcher again by this row; keep its `scheduledTaskId`.
  3. Delete it with `delete_scheduled_task` when the batch closes, never at a pause; it is not the
     heartbeat (`host-heartbeat-t3code.md`), which ends at every pause.
- Way 1, `tool: "Monitor"`, mark `untested`:
  - Run the printed command with ` --stream` added, through `Monitor`, with the longest timeout it
    accepts; each block (closed by `... still watching`) wakes the session.
  - At its end (its expiry), while the batch runs or is paused awaiting the owner's merges, start
    it again at once with the command its last `still watching` line printed, as is.
- Way 2, `tool: "a background command"`, mark `untested`: today's means, unchanged in substance:
  the printed command as is in a background shell (it ends after each event block, and its end
  wakes the session), and the printed `watch --once` at each user message until a wake at the
  command's end is confirmed for the session's agent.
- The scheduled task is for every session that runs a watcher on T3 Code, whatever its way: the
  Chief of Staff (in Foreman mode or in direct mode) and the Foreman, each in its own thread. It
  stays during a pause in which merges are awaited, and is deleted when the batch closes.
- `docs/proofs/t3code.md`, `## run-watcher`: one paragraph per way: `Monitor` offered by the Claude
  Code harness on the Claude provider, not tried, capped at 30 minutes; the background command, its
  end seen waking the Antigravity agent (`gemini-4-neon`) and the Claude provider's thread, a printed
  line not waking the Antigravity agent; the 2-hour stop of a background shell seen on the Claude
  provider; `schedule_task` not run. The row and both ways stay `untested`; `Monitor` on T3 Code is
  called proved only after a real trial there.

## 3. The command the CLI prints

`hub/autostart.py` and `hub/watch.py`:

- A session's first start line (`not_running_line`, the `watch: not running` line) keeps the form of
  its host: plain on T3 Code (way 2 is the way for any agent; way 1 adds `--stream` as its means
  say), `--stream` on Claude Code, plain on Copilot. `STREAM_HOSTS` is unchanged.
- A watcher that runs with `--stream` prints its own restart commands with `--stream`, whatever the
  host: `watch_command` takes whether the running watcher streams (`Watch.stream`), and `Watch.tell`
  and `Watch.lines` pass it. So the `still watching` line that `Monitor` last showed, and the
  `no event ... in 2 h` line, give a command the session runs as is to arm `Monitor` again. On
  Claude Code nothing changes (its form is already `--stream`). A plain watcher's lines stay plain.
- The scheduled task's `status` prints the plain `watch: not running` line; a session on way 1 adds
  `--stream` to it, as way 1's means say.

## 4. The cards

- `references/topics/watcher.md`, "Start it by the host row, the printed command as is, no flag
  added": becomes "the printed command as is, with no flag added but the one the host row's way
  names". Its "A host whose watcher does not wake the session" sentence stays.
- `references/topics/watcher-pull.md`: unchanged.
- `references/topics/batch-close-p1.md` (or the close card that lists what the steering session
  ends at a close): one host-agnostic sentence: delete the scheduled task the host row
  `run-watcher` armed, if any (`$CHANTIER host run-watcher`).
- `references/topics/host-heartbeat-t3code.md`: one sentence: the watcher's scheduled task
  (`run-watcher`) is another task; a pause deletes the heartbeat's only.
- `agents/` and `com.github.copilot/agents/`: unchanged (T3 Code has no agent files).

## 5. The README

`README.md`, "Install", after the T3 Code block, one short paragraph, in substance: chantier fits
Claude Code best, notably thanks to its `Monitor` tool, which keeps the watcher running and wakes
the session at each event, saving at least one tool call per event (the watcher's restart); when
nothing happens, `Monitor` costs one re-arm every 30 minutes. (The owner was offered the first
sentence alone and chose both.)

## Decisions (`02-answers.md`)

1. Items: this CR alone, with its two points (the watcher through `Monitor`; a scheduled task like
   `/loop`); `watcher-ends-after-2-h-with-no-event-don` is not part of it.
2. Batch: `batch-32`, running.
3. Q1 Expiry, A: arm `Monitor` again at each expiry while the batch runs or waits for the owner's
   merges; a quiet period costs one wake every 30 minutes (section 2, way 1).
4. Q2 Sessions, A: every session that runs a watcher (Chief of Staff, Foreman, direct mode) has the
   scheduled task (section 2).
5. Q3 Removal, A: the task stays during the pause in which merges are awaited and is deleted when
   the batch closes (sections 2 and 4).
6. Q4 Agents without `Monitor`, A with the owner's condition: the scheduled task for every agent on
   T3 Code; agents without `Monitor` keep the background command; `Monitor` where the agent has it;
   the way chosen by the tools the session has, each way a small entry a tester adds by a pull
   request with no refactor (sections 1 and 2).
7. Restatement points 6 and 7: an agent never tried follows the background command, marked
   untested; other harnesses do not change; `Monitor` on T3 Code is proved only after a real trial
   (sections 1, 2 and Out of scope).
8. Q5/Q6: the README sentence, with the 30-minute re-arm cost (section 5); grilled enough, for
   `batch-32`.

## Out of scope

- Claude Code's and Copilot's rows, cards and printed forms (Claude Code's row still says "with no
  timeout"; see question 3).
- `1-inbox/watcher-ends-after-2-h-with-no-event-don` and `1-inbox/a-batch-s-host-cannot-change-claude-desk`.
- Marking any T3 Code row or way `proved`; trying `Monitor`, `schedule_task` or an `IsDaemon`
  command for real.
- Ways for providers not seen (Codex, Cursor, Grok, OpenCode, ...): a tester adds them later.
- The CLI detecting the session's tools: the session picks its way by its own tool list.
- A Driver's CI wait (`topics/ci.md`), which stays a background shell.

## Evidence

- `just check` passes on Linux, macOS and Windows, with `just eval-dry-run` (a change under the
  CLI's `src/`).
- `scripts/cli/tests/test_host_rows.py`, reading the shipped `references/hosts/*.json` at the head
  under test: every way of every host has a non-empty `tool`, 1 to 4 means of at most 160
  characters with no history, a valid mark; `row_lines` prints a way's heading, its means and, when
  not proved, the indented sentence; a bad way is refused with the file, row and index named (a
  prepared file). The shipped `t3code.json`'s `run-watcher` row has ways `Monitor` then
  `a background command`, both `untested`, and its means name `schedule_task` and
  `delete_scheduled_task`. The rows still hold the same capabilities on every host.
- `scripts/cli/tests/test_watch_stream.py` (or `test_watcher_autostart.py`): with the host
  `t3code`, the `watch: not running` line is plain, and a watcher run with `--stream` prints
  `--stream` in its `still watching` line and its idle-end line; with the host `claude`, the lines
  are as before.
- `CHANTIER_HOST=t3code chantier host run-watcher` prints the row, its two ways and the untested
  sentences; `chantier brief chief-of-staff` and `brief foreman` on T3 Code carry them.
- `README.md` holds the paragraph of section 5; `topics/watcher.md`, the close card and
  `host-heartbeat-t3code.md` hold the sentences of section 4.
- `just scenario` stays green (the CLI changes).

## Questions for the Chief of Staff

1. The scheduled task's interval is not in the answers. Proposal: the T3 Code `steering_wake`
   (`15m` by default, `timing: T3 Code session:`), the heartbeat's; or a fixed 30 minutes, matching
   `Monitor`'s expiry. Which?
2. The Chief of Staff's watcher runs with no batch too. With no batch, the answers say neither
   whether the Chief of Staff arms the scheduled task nor whether it re-arms `Monitor` at its expiry
   (Q1 and Q3 speak of a batch running, paused for merges, or closing). Today a plain watcher with no
   batch in flight ends after 2 hours anyway. Proposal: with no batch, no scheduled task, and
   `Monitor` re-armed only on its `no event ... in 2 h` line as Claude Code's row does. Is that the
   owner's intent?
3. Claude Code's `run-watcher` row says `Monitor` "with no timeout", which the 30-minute cap
   contradicts, and section 5's README sentence speaks of a 30-minute re-arm on Claude Code too.
   Answer 7 keeps the other harnesses unchanged. Leave Claude Code's row as is in this CR and file
   the correction apart?
