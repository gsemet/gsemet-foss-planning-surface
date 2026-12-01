# On T3 Code, the watcher streams through Monitor and a task keeps it

## Goal

On T3 Code, a steering session (the Chief of Staff, the Foreman, the Chief of Staff in direct mode)
whose agent has the `Monitor` tool runs the watcher through it: the watcher keeps running after each
event and wakes the session at each one, instead of ending and being started again at every event.
When `Monitor` expires (30 minutes at most), the session arms it again. An agent without `Monitor`
keeps today's background command, which ends at each event. Every such session also has one
scheduled task that checks its watcher and starts it again, so that a watcher the host stopped does
not stay dead; the Foreman deletes its own at its `final`, the Chief of Staff its own when the batch
closes.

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
  tools are declared to it, not run.
- `schedule_task` run on the Claude provider (`intake/trial-result.md`, its last section): the Chief
  of Staff's thread called it with `bindToCurrentThread: true` and an interval schedule
  (`{"type":"interval","everyMs":3300000}`); the result held `scheduledTaskId`, `boundThreadId` and
  `nextRunAt`. The task fired during a turn; its prompt arrived once that turn had ended, headed as
  sent by the scheduled task; it found the watcher stopped and started it again;
  `list_scheduled_tasks` then showed `lastRunStatus: succeeded`. The Foreman's heartbeat task woke
  its thread several times. `delete_scheduled_task` was not run; nothing was run on another
  provider.

## 1. A host row can hold ways

`host_rows.py`:

- A row may carry an optional `ways` list, in the JSON of any host. Each way is an object with
  `tool` (the name of the tool the session must have, as the session sees it in its own tool list,
  or a plain description for the way any agent has, such as `a background command`), `means` (1 to
  4 lines, 160 characters at most each, no history: the same `HISTORY` check as a row's means;
  a way's minimum is one line, a row's stays two) and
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
  2); no code changes. `docs/proofs/t3code.md` says so in one short "Adding a way" paragraph under
  `## run-watcher` (a `###` heading, so the proof-heading test still matches).
- No other host's row gains ways in this change.

## 2. T3 Code's `run-watcher` row

`references/hosts/t3code.json`, row `run-watcher` (roles `foreman`, `chief-of-staff`, mark
`untested`):

- Its means, four lines (the scheduled task's content spread over lines 2 to 4; its interval is
  question 1), then its two ways, in substance (one line each, each at most 160 characters as
  measured here: 91, 151, 143, 127; 148, 154; 115, 125; the coder may reword within that bound
  and the substance):

  ```text
  means:
  Use the first way below whose tool is in this session's own tool list; with none, the last.
  Also arm one recurring `schedule_task` bound to this thread (`bindToCurrentThread: true`, an interval schedule); keep the `scheduledTaskId` it returns.
  Its prompt runs `$CHANTIER status` and, on its `watch: not running` line, starts the watcher again by this row; it is not the heartbeat's task.
  Delete it with `delete_scheduled_task`: the Foreman at its `final`, the Chief of Staff when the batch closes; never at a pause.
  way 1, tool "Monitor", untested:
  Run the printed command with ` --stream` added, through `Monitor`, with the longest timeout it accepts; each block (`... still watching`) wakes you.
  At its expiry, while the batch runs or is paused for merges, run again the command the last `still watching` line printed, else the one it was armed with.
  way 2, tool "a background command", untested:
  Run the printed command as is in a background shell: it ends after each event block, and its end wakes the session.
  At each user message, run the printed `watch --once` until a wake at the command's end is confirmed for this session's agent.
  ```

- Way 1's restart at `Monitor`'s expiry: the command the last `still watching` line printed (it
  carries `--stream`, section 3); else, when `Monitor` expired before any event block, the command
  it was armed with (already with `--stream`).
- Way 2 is today's means, unchanged in substance.
- The scheduled task is for every session that runs a watcher on T3 Code, whatever its way: the
  Chief of Staff (in Foreman mode or in direct mode) and the Foreman, each in its own thread. No
  pause deletes it. The Foreman deletes its own at its `final`, where its job ends; the Chief of
  Staff deletes its own when the batch closes, so its task covers the pause in which the owner's
  merges are awaited (section 4 names the cards).
- `docs/proofs/t3code.md`, `## run-watcher`: "Untested in a live T3 Code session." gives way to:
  - `Monitor`: offered by the Claude Code harness on the Claude provider, not by the `t3-code`
    server; capped at 30 minutes by its description; not tried.
  - The background command: its end seen waking the Antigravity agent (`gemini-4-neon`) and the
    Claude provider's thread; a printed line not waking the Antigravity agent; the 2-hour stop of a
    background shell seen on the Claude provider.
  - The scheduled task, where its names were seen and what was and was not observed:
    `schedule_task`, `delete_scheduled_task`, `list_scheduled_tasks` and `run_scheduled_task_now`
    are T3 Code's tools, declared to the agent on the Claude and the Antigravity providers;
    `bindToCurrentThread` (a parameter), the interval schedule and `scheduledTaskId` (in the result,
    beside `boundThreadId` and `nextRunAt`) were seen in the Chief of Staff's own T3 Code thread on
    the Claude provider, 2026-12-01, when it ran `schedule_task`. Observed: the task fired during a
    turn and its prompt arrived once the turn had ended, headed as sent by the scheduled task; it
    found the watcher stopped and started it again; `list_scheduled_tasks` showed
    `lastRunStatus: succeeded` and the next run. Not observed: `delete_scheduled_task` was not run;
    nothing was run on another provider.
  - The "Adding a way" paragraph (section 1).
- Marks stay as the answers say: the row and both ways stay `untested`; `Monitor` on T3 Code is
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
- The Chief of Staff's own task, at the close: `references/topics/batch-close-p1.md`, the card the
  Chief of Staff reads when it runs `close --yes` (topics `batch-close` and `batch-end`). In its
  "`close --yes` only on the user's yes" item, after the worktree and branch removals of that
  turn, one host-agnostic sentence: then delete your own scheduled task that the host row
  `run-watcher` armed, if any (`$CHANTIER host run-watcher`). It covers direct mode too, where the
  Chief of Staff is the steering session.
- The Foreman's own task, at its `final`: `references/topics/retro.md`, the card the Foreman reads
  at the pause (topic `retro`, roles `foreman` and `chief-of-staff`). In its first paragraph, "In
  the same turn cancel the armed wake (as the host's reference says)" gains, host-agnostic: and,
  as the Foreman, delete your own scheduled task that the host row `run-watcher` armed, if any,
  before you send `final`. In direct mode the Chief of Staff keeps its own until the close.
- `references/topics/host-heartbeat-t3code.md`: one sentence: the watcher's scheduled task
  (`run-watcher`) is another task; a pause deletes the heartbeat's only (the Foreman deletes its
  watcher's task at its `final`, the Chief of Staff its own at the close).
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
   the batch closes (sections 2 and 4). Read with the Chief of Staff's fix to the first draft: the
   Chief of Staff's task is the one that covers that pause and goes at the close; the Foreman's,
   whose job ends at its `final`, goes there; no pause deletes either.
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
- Marking any T3 Code row or way `proved`; trying `Monitor` or an `IsDaemon` command for real;
  running `delete_scheduled_task`, or `schedule_task` on a provider other than Claude.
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
  prepared file). Ways have their own minimum, one means line, apart from a row's two
  (`MIN_MEANS` stays 2 for rows, a new `MIN_WAY_MEANS = 1` for ways); the maximum (4 lines) and
  the 160 characters are the same. The shipped `t3code.json`'s `run-watcher` row has ways `Monitor` then
  `a background command`, both `untested`, and its four means name `schedule_task`,
  `bindToCurrentThread`, `scheduledTaskId` and `delete_scheduled_task`. The rows still hold the same capabilities on every host.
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
   `Monitor`'s expiry. (The trial on the Claude provider used 55 minutes, `everyMs: 3300000`.)
   Which?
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
4. While a batch runs, the Foreman's thread already has the heartbeat, a scheduled task whose
   `status` shows a stopped watcher (`watch: not running`). Should the watcher's own task exist
   then too (two wakes per interval), only from the pause on, or should the heartbeat's wake
   restart the watcher and the watcher's task serve the pause only? This specification writes the
   first (both tasks while the batch runs), pending the answer.
