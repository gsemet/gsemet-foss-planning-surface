# On T3 Code, the watcher streams through Monitor and a task keeps it

## Goal

On T3 Code, a steering session (the Chief of Staff, the Foreman, the Chief of Staff in direct mode)
whose agent has the `Monitor` tool runs the watcher through it: the watcher keeps running after each
event and wakes the session at each one, instead of ending and being started again at every event.
When `Monitor` expires (30 minutes at most), the session arms it again while a batch runs or is
paused; with none, it lets it stop and starts it again at the owner's next message. An agent without
`Monitor` keeps today's background command, which ends at each event.

While a batch runs or is paused, every such session has one scheduled task, every 30 minutes, that
checks its watcher and starts it again, so that a watcher the host stopped does not stay dead. A
session never has two tasks of its own at once: while its heartbeat (itself a scheduled task) is
armed, the heartbeat's wake restarts the watcher and the watcher's task is not there; the watcher's
task serves the pauses. The Foreman deletes its own at its `final`, the Chief of Staff its own when
the batch closes; with no batch running or paused there is none.

The way is chosen by the tools the session really has, not by the provider's or the host's name.
Each way is one small entry of the host's data (the tool it needs, what to do, tried or not), so
that a future tester adds the way of their own agent by a pull request, with no refactor and no
local setting.

Claude Code's `run-watcher` row, which says `Monitor` runs "with no timeout", is corrected: the tool
caps at 30 minutes, as seen on T3 Code; at its expiry the session arms it again only while a batch
runs or is paused, the rule of T3 Code. The README says chantier fits Claude Code best, notably
thanks to `Monitor`.

## Today

Paths are relative to `skills/chantier/` unless they say otherwise; the CLI's code is under
`scripts/cli/src/chantier/`, its tests under `scripts/cli/tests/`.

- `references/hosts/t3code.json`, row `run-watcher` (untested): the printed `watch --after ...`
  command "verbatim in a background shell (no `--stream`: it exits after each event block so
  completion wakes the session)", and `watch --once` at each user message "until reactive wake is
  confirmed on the active provider".
- `references/hosts/claude-code.json`, row `run-watcher` (untested): "`Monitor`, with no timeout,
  running the command the `watch: not running` or `still running` line prints, as is (it ends with
  `--stream`)."; its third line restarts at once on the `no event for <name> in 2 h` line;
  `docs/proofs/claude-code.md`, `## run-watcher`, says "(`Monitor`, no timeout, ...)" of the
  Foreman's watcher, and the same restart at once.
- `hub/autostart.py`: `STREAM_HOSTS = frozenset({"claude"})`; `watch_command(repo, n)` adds
  `--stream` only on Claude Code. Every restart command the watcher prints goes through it:
  `not_running_line`, and in `hub/watch.py` `Watch.tell` (`STREAM_TOLD`) and `Watch.lines`
  (`EVENTS_END`, `IDLE_END`, `FOREMAN_EVENTS_END`, `FOREMAN_IDLE_END`, `hub/watch_lines.py`).
  `not_running_line` is printed by `status` (`commands/batch_status_since.py`) in the Chief of
  Staff's and in the Foreman's session, so the heartbeat's `status --refresh` shows a stopped
  watcher.
- `host_rows.py`: a row is `capability`, `name`, `roles`, `means`, `mark`; `row_lines` prints it for
  `chantier host` (`commands/host.py`) and for the briefs (`commands/brief.py`, `_rows`). A row has
  no way to hold several alternatives. The bounds of a row's means (2 to 4 lines, 160 characters at
  most, no history by the `HISTORY` pattern) are checked by `tests/test_host_rows.py`.
- `references/topics/host-heartbeat-t3code.md`: the steering session's heartbeat is a scheduled
  task (`schedule_task`), deleted at every pause. Nothing keeps the Chief of Staff's watcher, and
  nothing keeps a watcher across a pause.
- `references/topics/watcher-lines-p2.md`: "`watch: no event for <name> in 2 h; ended ...` with no
  batch in flight: start it again at once, say nothing." (every host).
- Observed on T3 Code (`intake/request.md`, `intake/trial-result.md`): on the Claude provider the
  Claude Code harness offers `Monitor` (each output line wakes the thread; its description caps it
  at 30 minutes, 5 by default) and a background shell is stopped after at most 2 hours, which killed
  the Chief of Staff's watcher in a quiet period; on the Antigravity provider (Gemini) there is no
  `Monitor`, the end of a background command wakes the agent and a printed line does not, and T3
  Code's `schedule_task` tools are declared to it, not run.
- `schedule_task` run on the Claude provider (`intake/trial-result.md`, its last section): the Chief
  of Staff's thread called it with `bindToCurrentThread: true` and an interval schedule
  (`{"type":"interval","everyMs":3300000}`); the result held `scheduledTaskId`, `boundThreadId` and
  `nextRunAt`. The task fired during a turn; its prompt arrived once that turn had ended, headed as
  sent by the scheduled task; it found the watcher stopped and started it again;
  `list_scheduled_tasks` then showed `lastRunStatus: succeeded`. The Foreman's heartbeat task woke
  its thread several times. `delete_scheduled_task` was not run; nothing was run on another
  provider.
- `Monitor`'s expiry tried with a probe (`intake/trial-result.md`, "What `Monitor`'s expiry does to
  the process"; Claude provider, Windows, 2026-12-01): a `Monitor` armed with `timeout_ms: 15000`
  on `uv run --no-sync --project <checkout> python -u <probe>`; its first line woke the thread; at
  the expiry the thread got "Monitor expired after 15s with 1 event delivered. Re-arm it if you
  still need the watch."; the probe's beats stopped at the fifteenth and its PID was gone a few
  seconds later: the expiry stopped the Python child that `uv run` had started. Not seen: the
  watcher itself, macOS, Linux, Claude Code outside T3 Code.
- The CLI's 2-hour end line, `IDLE_END` (`hub/watch_lines.py`), the Chief of Staff's, says "for
  the Chief of Staff, start again in the background now: {watch}", whatever the host and whether a
  batch runs.

## 1. A host row can hold ways

`host_rows.py`:

- A row may carry an optional `ways` list, in the JSON of any host. Each way is an object with
  `tool` (the name of the tool the session must have, as the session sees it in its own tool list,
  or a plain description for the way any agent has, such as `a background command`), `means` (1 to
  4 lines, 160 characters at most each, no history: the same `HISTORY` pattern as a row's means;
  a way's minimum is one line, a row's stays two) and `mark` (`proved` or `untested`). A new frozen
  dataclass `HostWay` holds it; `HostRow` gains `ways: tuple[HostWay, ...]`, empty when the key is
  absent. A way that is not readable or has a bad mark is the same precondition failure as a bad
  row, naming the file, the row and the way's index.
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

- Its means, four lines (the scheduled task over lines 2 to 4), then its two ways, in substance (one
  line each, each at most 160 characters as measured here: 91, 155, 154, 153; 150, 141, 119; 115,
  125, 124; the coder may reword within that bound and the substance):

  ```text
  means:
  Use the first way below whose tool is in this session's own tool list; with none, the last.
  While a batch runs or is paused and your heartbeat is not armed, keep one 30-minute `schedule_task` (`bindToCurrentThread: true`) and its `scheduledTaskId`.
  Its prompt runs `$CHANTIER status`, starts the watcher by this row on its `watch: not running` line, and deletes the task when no batch runs or is paused.
  Delete it with `delete_scheduled_task` when you arm your heartbeat, at your `final` (Foreman) and at the batch's close: never two tasks of yours at once.
  way 1, tool "Monitor", untested:
  Run the printed command with ` --stream` added, through `Monitor`, with its longest timeout (30 minutes); each block (`... still watching`) wakes you.
  At its expiry, while a batch runs or is paused, run again the command the last `still watching` line printed, else the one it was armed with.
  With no batch running or paused, do not arm it again at its expiry: start the watcher again at the user's next message.
  way 2, tool "a background command", untested:
  Run the printed command as is in a background shell: it ends after each event block, and its end wakes the session.
  At each user message, run the printed `watch --once` until a wake at the command's end is confirmed for this session's agent.
  On `no event for <name> in 2 h` with no batch running or paused, do not start it again: start it at the user's next message.
  ```

- The interval is 30 minutes (`{"type":"interval","everyMs":1800000}`), matching `Monitor`'s
  expiry.
- One scheduled task at a time per session (answer 12). In a session that has a heartbeat (the
  Foreman, and the Chief of Staff in direct mode, alike): while the heartbeat is armed there is no
  watcher's task, and the heartbeat's wake, whose `status --refresh` prints `watch: not running`
  for a stopped watcher, restarts it by this row; at a pause, the heartbeat is deleted and, in the
  same turn, the watcher's task is armed, unless the pause is the Foreman's `final`; when the
  heartbeat is armed again (a resume), the watcher's task is deleted in that turn. The Chief of
  Staff in Foreman mode has no heartbeat: its watcher's task stays while the batch runs or is
  paused. The Chief of Staff (either mode) deletes its own when the batch closes, so its task covers
  the pause in which the owner's merges are awaited; the Foreman's job ends at its `final`, where it
  has no watcher's task left to keep (section 4).
- With no batch running or paused (answer 13): no scheduled task and no re-arm of `Monitor`. The
  task's own prompt deletes the task when it finds none (so a task left by a close at a pause that
  was not the Foreman's `final` goes at its next run); way 1's watcher stops at `Monitor`'s expiry
  and is started again at the owner's next message. What the owner does on the board in between
  reaches the session only then; the owner was told so with the question.
- Way 1's restart at `Monitor`'s expiry: the command the last `still watching` line printed (it
  carries `--stream`, section 3); else, when `Monitor` expired before any event block, the command
  it was armed with (already with `--stream`).
- Way 2 is today's means, unchanged in substance, and a third line (answer 16): with no batch
  running or paused, the `no event for <name> in 2 h` line does not start the watcher again; it
  starts at the owner's next message, as with `Monitor`. Under way 1 that line never comes (the
  30-minute expiry comes first).
- `docs/proofs/t3code.md`, `## run-watcher`: "Untested in a live T3 Code session." gives way to:
  - `Monitor`: offered by the Claude Code harness on the Claude provider, not by the `t3-code`
    server; capped at 30 minutes (5 by default) by its description there. Its expiry tried with a
    probe, not with the watcher (Claude provider, Windows, 2026-12-01): the probe's first line woke
    the thread; at the expiry the thread got "Monitor expired after 15s with 1 event delivered.
    Re-arm it if you still need the watch."; the process `uv run` had started (a Python child)
    stopped at the expiry. Not seen: the watcher itself under `Monitor`, a 30-minute expiry, macOS,
    Linux, Claude Code outside T3 Code. Hence way 1 runs the command again at the expiry rather
    than counting on a watcher still running.
  - The background command: its end seen waking the Antigravity agent (`gemini-4-neon`) and the
    Claude provider's thread; a printed line not waking the Antigravity agent; the 2-hour stop of a
    background shell seen on the Claude provider.
  - The scheduled task, where its names were seen and what was and was not observed:
    `schedule_task`, `delete_scheduled_task`, `list_scheduled_tasks` and `run_scheduled_task_now`
    are T3 Code's tools, declared to the agent on the Claude and the Antigravity providers;
    `bindToCurrentThread` (a parameter), the interval schedule and `scheduledTaskId` (in the result,
    beside `boundThreadId` and `nextRunAt`) were seen in the Chief of Staff's own T3 Code thread on
    the Claude provider, 2026-12-01, when it ran `schedule_task` (every 55 minutes then; the row
    says 30). Observed: the task fired during a turn and its prompt arrived once the turn had ended,
    headed as sent by the scheduled task; it found the watcher stopped and started it again;
    `list_scheduled_tasks` showed `lastRunStatus: succeeded` and the next run. Not observed:
    `delete_scheduled_task` was not run; nothing was run on another provider.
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
  and `Watch.lines` pass it. So the `still watching` line that `Monitor` last showed gives a command
  the session runs as is to arm `Monitor` again; the idle-end lines take the same form. On Claude
  Code nothing changes (its form is already `--stream`). A plain watcher's lines stay plain.
- The scheduled task's and the heartbeat's `status` print the plain `watch: not running` line; a
  session on way 1 adds `--stream` to it, as way 1's means say.

## 4. The cards

- `references/topics/watcher.md`, "Start it by the host row, the printed command as is, no flag
  added": becomes "the printed command as is, with no flag added but the one the host row's way
  names". Its "A host whose watcher does not wake the session" sentence stays.
- `references/topics/watcher-lines-p2.md`, the `no event for <name> in 2 h` item: "with no batch
  in flight: start it again at once, say nothing" gains, host-agnostic, one sentence that settles
  which order holds: the line itself says "start again in the background now" (the CLI's
  `IDLE_END`, `hub/watch_lines.py`, which this change leaves as it is); when the host row
  `run-watcher` says, with no batch running or paused, to start it at the user's next message
  (T3 Code's way 2, answer 16), the host row wins and the line's "start again" is not followed. So
  a session never reads two contrary orders without knowing which one holds. Copilot, whose row
  says nothing of it, keeps the restart at once; Claude Code's `Monitor` never reaches that line
  (section 5). `IDLE_END`'s text and `FOREMAN_IDLE_END` are unchanged (the Foreman's watcher ends
  on that line only while its batch records it, where the restart stands).
- `references/topics/watcher-pull.md`: unchanged.
- `references/topics/host-heartbeat-t3code.md`, one paragraph: the watcher's scheduled task (host
  row `run-watcher`) is another task, never armed beside the heartbeat. When you delete the
  heartbeat at a pause, arm the watcher's task in the same turn (not at the Foreman's `final`); when
  you arm the heartbeat again, delete the watcher's task in the same turn. Meanwhile the heartbeat's
  wake restarts the watcher on its `watch: not running` line.
- The Chief of Staff's own task, at the close: `references/topics/batch-close-p1.md`, the card the
  Chief of Staff reads when it runs `close --yes` (topics `batch-close` and `batch-end`). In its
  "`close --yes` only on the user's yes" item, after the worktree and branch removals of that
  turn, one host-agnostic sentence: then delete your own scheduled task that the host row
  `run-watcher` armed, if any (`$CHANTIER host run-watcher`). It covers direct mode too, where the
  Chief of Staff is the steering session.
- The Foreman at its `final`: `references/topics/retro.md`, the card the Foreman reads at the pause
  (topic `retro`, roles `foreman` and `chief-of-staff`). In its first paragraph, "In the same turn
  cancel the armed wake (as the host's reference says)" gains, host-agnostic: and, as the Foreman,
  delete your own scheduled task that the host row `run-watcher` armed, if any, before you send
  `final`. In direct mode the Chief of Staff arms its own at that pause, as the host row says, and
  keeps it until the close.
- `agents/` and `com.github.copilot/agents/`: unchanged (T3 Code has no agent files).

## 5. Claude Code's `run-watcher` row (the timeout and the expiry)

Answers 14 and 15 narrow answer 10, point 7, for these two lines only; nothing else changes on
Claude Code.

- `references/hosts/claude-code.json`, row `run-watcher`, first means line, in substance (159
  characters as measured here): "`Monitor`, with its longest timeout (30 minutes), running the
  command the `watch: not running` or `still running` line prints, as is (it ends with
  `--stream`)."
- Its third line, "On the `no event for <name> in 2 h` line, start again at once as printed,
  nothing told.", gives way to the expiry (answer 15, the rule of T3 Code's way 1), in substance
  (156 characters as measured here): "At the monitor's end, arm it again with the last `still
  watching` command (else the first) while a batch runs or is paused, else at the user's next
  message." The 2-hour line leaves the row: a `Monitor` that ends at 30 minutes never reaches a
  watcher's 2-hour end. The row stays at four lines.
- Its second and fourth lines, the mark (`untested`) and the roles stay.
- `docs/proofs/claude-code.md`, `## run-watcher`: "(`Monitor`, no timeout, ..." becomes
  "(`Monitor`, 30 minutes at most, ...", and one sentence says where the limit was seen: the
  `Monitor` tool's description caps it at 30 minutes, 5 by default, as seen in a T3 Code thread on
  the Claude provider (the Claude Code harness there), 2026-12-01; not seen on Claude Code outside
  T3 Code. A second sentence says what its expiry did there, tried with a probe (Windows): the
  process `uv run` had started stopped at the expiry; not seen with the watcher itself, on macOS,
  on Linux, or on Claude Code outside T3 Code. Its sentence "The `no event for <name> in 2 h` line: start again at once as printed,
  nothing told." becomes the expiry rule of the row's third line, untried like the row.
- No card says "no timeout" (`grep` over `references/`, `agents/`, `com.github.copilot/agents/`);
  none changes for this.

## 6. The README

`README.md`, "Install", after the T3 Code block, one short paragraph, in substance: chantier fits
Claude Code best, notably thanks to its `Monitor` tool, which keeps the watcher running and wakes
the session at each event, saving at least one tool call per event (the watcher's restart); while a
batch runs or waits for the owner's merges, `Monitor` costs one re-arm every 30 minutes when nothing
happens. (The owner was offered the first sentence alone and chose both.)

## Decisions (`02-answers.md`)

1. Items: this CR alone, with its two points (the watcher through `Monitor`; a scheduled task like
   `/loop`); `watcher-ends-after-2-h-with-no-event-don` is not part of it.
2. Batch: `batch-32`, running.
3. Q1 Expiry, A: arm `Monitor` again at each expiry while the batch runs or waits for the owner's
   merges; a quiet period costs one wake every 30 minutes (section 2, way 1; section 6).
4. Q2 Sessions, A: every session that runs a watcher (Chief of Staff, Foreman, direct mode) has the
   scheduled task (section 2), read with Q8 (decision 10) and Q9 (decision 11).
5. Q3 Removal, A: the task stays during the pause in which merges are awaited and is deleted when
   the batch closes (sections 2 and 4). Read with the Chief of Staff's fix to the first draft: the
   Chief of Staff's task is the one that covers that pause and goes at the close; the Foreman's job
   ends at its `final`, where it deletes its own if any.
6. Q4 Agents without `Monitor`, A with the owner's condition: the scheduled task for every agent on
   T3 Code; agents without `Monitor` keep the background command; `Monitor` where the agent has it;
   the way chosen by the tools the session has, each way a small entry a tester adds by a pull
   request with no refactor (sections 1 and 2).
7. Restatement points 6 and 7: an agent never tried follows the background command, marked
   untested; other harnesses do not change, but for Claude Code's row (decisions 12 and 13);
   `Monitor` on T3 Code is proved only after a real trial (sections 1, 2 and Out of scope).
8. Q5/Q6: the README sentence, with the 30-minute re-arm cost (section 6); grilled enough, for
   `batch-32`.
9. Q7 Interval, B: the scheduled task runs every 30 minutes (section 2).
10. Q8 The Foreman's second task, A « Une seule »: one scheduled task at a time; while the heartbeat
    is armed, its wake restarts the watcher; the watcher's task serves a pause only. It holds for
    every session with a heartbeat, the Foreman's and the Chief of Staff's in direct mode alike
    (sections 2 and 4).
11. Q9 No batch running or paused, A « Rien »: no scheduled task and no re-arm; the watcher stops at
    `Monitor`'s expiry and starts again at the owner's next message; the owner was told that what
    they do on the board meanwhile reaches the session only then (section 2).
12. Q10 Claude Code's row, B « Corriger ici »: this CR corrects that row's "with no timeout", with
    the proof file and a test, and says where the limit was seen (section 5).
13. Q15 Claude Code at `Monitor`'s expiry, A « Relancer si batch »: the session arms it again only
    while a batch runs or is paused, the rule of T3 Code; with none, the watcher starts at the
    owner's next message (section 5). Nothing else on Claude Code.
14. Q16 T3 Code, an agent without `Monitor`, no batch, the 2-hour end, A « Non »: the watcher is not
    started again on that line; it starts at the owner's next message, as with `Monitor` (section 2,
    way 2's third line; section 4, `watcher-lines-p2.md`).

## Out of scope

- Claude Code's rows, cards and printed forms beyond section 5's two lines; Copilot's rows, cards
  and printed forms (Copilot keeps the restart at once on the 2-hour line).
- The CLI's own end of a watcher (the 2-hour rule `AGENTS.md` names) and the text of its end lines
  (`IDLE_END`, `FOREMAN_IDLE_END`): unchanged; this change says only what a session does when its
  host's tool or its watcher stops, and the card says the host row wins over `IDLE_END`'s
  "start again" where they differ (section 4).
- The order with the `3-ready` stack: this change request lands first, in `batch-32`. The stack
  that edits the same lines and pages (`516-cards-delete-pages-chief`,
  `517-cards-delete-pages-crew`, `518-cards-delete-aggregate-topics`, `519-cards-one-page-per-theme`,
  `520-brief-host-row-names`, `521-help-lists-role-commands`) rebases onto the sentences reworded
  here (sections 4 and 5, among them `watcher.md`, `watcher-lines-p2.md`,
  `host-heartbeat-t3code.md`, `batch-close-p1.md`, `retro.md`) and keeps them when it merges,
  moves or renames those pages; this change edits none of those change requests.
- `1-inbox/watcher-ends-after-2-h-with-no-event-don` and `1-inbox/a-batch-s-host-cannot-change-claude-desk`.
- Marking any T3 Code row or way `proved`, or Claude Code's `run-watcher` row; trying `Monitor` or
  an `IsDaemon` command for real; running `delete_scheduled_task`, or `schedule_task` on a provider
  other than Claude.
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
  the 160 characters are the same. The shipped `t3code.json`'s `run-watcher` row has ways `Monitor`
  then `a background command`, both `untested`; its four means name `schedule_task`,
  `bindToCurrentThread`, `scheduledTaskId`, `delete_scheduled_task` and 30 minutes, and way 1's
  means name the expiry with no batch running or paused, and way 2's means name the `2 h` line with
  no batch running or paused. The shipped `claude-code.json`'s `run-watcher` means no longer say
  "no timeout" nor "start again at once", name 30 minutes and the re-arm while a batch runs or is
  paused. The rows still hold the same
  capabilities on every host.
- `scripts/cli/tests/test_watch_stream.py` (or `test_watcher_autostart.py`): with the host
  `t3code`, the `watch: not running` line is plain, and a watcher run with `--stream` prints
  `--stream` in its `still watching` line and its idle-end line; with the host `claude`, the lines
  are as before.
- `CHANTIER_HOST=t3code chantier host run-watcher` prints the row, its two ways and the untested
  sentences, and `CHANTIER_HOST=claude chantier host run-watcher` prints the corrected first and
  third lines: this is the check of record, since `host <cap>` keeps its output when
  `3-ready/520-brief-host-row-names` lands. No worker-kind brief carries `run-watcher` (its roles
  are `foreman` and `chief-of-staff`), so no worker brief is checked. The steering briefs
  (`brief chief-of-staff`, `brief foreman` on T3 Code) show the ways only until that change lands,
  after which they name the row and point at `$CHANTIER host run-watcher`; a check of the briefs, if
  any, says no more than that.
- `README.md` holds the paragraph of section 6; `topics/watcher.md`, `host-heartbeat-t3code.md`,
  `batch-close-p1.md`, `retro.md` and `watcher-lines-p2.md` hold the sentences of section 4
  (`watcher-lines-p2.md` says the host row `run-watcher` wins over the 2-hour line's "start
  again"), while `hub/watch_lines.py`'s `IDLE_END` is unchanged; `docs/proofs/t3code.md` and
  `docs/proofs/claude-code.md` hold sections 2 and 5's sentences, each saying of `Monitor`'s expiry
  what the probe showed and what was not seen (the watcher itself, macOS, Linux, Claude Code outside
  T3 Code), and no shipped file under `references/` or `docs/proofs/` says "no timeout" of
  `Monitor`.
- `just scenario` stays green (the CLI changes).

## Questions for the Chief of Staff

None. The six questions of the earlier drafts are answered (entries 11 to 16 of `02-answers.md`).
