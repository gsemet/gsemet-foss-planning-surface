# CR-703 investigation: a batch follows the host of its Foreman claim
Smallest change: a small module (`movable`, `apply_host`) used by `_claim`, `brief foreman` and `host start-foreman`; `ClaimRecord.host`; `_transcript` records the own T3 thread id; `cost_rows` reads each steering transcript by its claim's host; docs. No new command, option, card or schema.
Questions for the user: none.
Risks:
- R1 `close` would list the replaced T3 Foreman's thread ids, for `mcp:launch:` ids with the full home path
- R2 cost: the T3 walk over every recorded agent gives false unknown rows
- R3 cost: a Claude transcript named by two stints can be priced twice
- R4 existing tests and fixtures now move a batch or mis-host a claim
- R5 after t3code -> claude, a held T3 Driver still reads as live in the ready line
- R6 two docs the spec does not name also say a running batch keeps its agents

Base read: 27bee4cc (worktree HEAD = origin/main; CR-702 is in it, so C12 can be tested). Read only; no test run.
Paths below are under `skills/chantier/scripts/cli/src/chantier/` unless said otherwise.

## Files and entry points

**Shared piece (new, e.g. `commands/host_move.py`)**
- `movable(batch_host, session_host)`: only claude <-> t3code, host known, not `CHANTIER_VIA_SERVER`.
- `apply_host(repo, record, host) -> problems`: sets `host`; `playbook` and `timing` from `read_playbook` / `read_timing` in the form of `commands/opening.py` `_freeze_rules` (l.304-312; move it or expose it). On an invalid config, unset both: `plugin_files.recorded_timing` (l.363) then gives the new host's shipped timing.
- Three callers: `_claim` mutates `b.record`; `brief foreman` and `host start-foreman` work on a deep copy and write nothing.

**Part 1: `commands/seat.py`**
- `_claim` (l.56-78): after the epoch check. It has no `repo` argument today.
- On a move: give every earlier claim with no host the OLD host, then `apply_host`, `b.log("host", None, host=..., old=..., epoch=...)`, the `host:` line, the warnings, the longer `next:`. `EventRecord` is free-form (`core/records.py` l.247), so no schema.
- Chief of Staff: `own_transcript(host) in chief_sessions(d)` (`core/records.py` l.360).
- Do NOT exclude `steering == direct` here: a direct -> Foreman handover claims while the record still says direct (it flips in `_transcript`).
- Warning (a): no role in `playbook.read_starts(repo, new_host)[0].models` carries `layer` (`playbook/lists.py` l.88-113 sets it only for a user's `model`).

**Parts 2: `commands/brief.py`, `brief_start.py`, `host.py`**
- `brief.py` `_facts` (l.255-300) picks the host for `foreman`; hand the would-be record on to `brief()` (l.303-341) and to `brief_start.start_block` (l.111-134), which reads the batch again itself (`read_batch`) and needs an override.
- `brief_foreman.py` reads timing, team and review steps from the record it is given, so the copy covers them.
- `host.py` `_batch_host`: caller's host, labelled `this session`, for `start-foreman` only.
- Both exclude a direct batch, the recorded Foreman (`forge/autostart.records_foreman`, l.107-114), Copilot, a Board, no known host.
- `_cr_roles`, `_stack_driver`, `_qa_driver` stay on `d.host` (Driver briefs keep the batch's host).

**Part 3: `commands/seat.py` `_transcript` (l.106-138)**
- `value = args.value if claimed == args.value else _whole_id(_claimed(args.value), claimed)`.
- Print the recorded line only when `_claimed(args.value) != args.value` (a Claude partial id expanded by `_whole_id` stays silent), right after `transcript <id>`, before the `steering direct:` line, `_batch_link` and `watch:`.

**Part 4: claim host and cost**
- `core/records.py` `ClaimRecord` (l.198-202): `host: str | None = None`. Filled where `_transcript` appends the claim (session host; batch's if unknown or Board). A claim is appended only when the transcript differs from the last one.
- `commands/cost/sessions.py` `cost_rows` (l.117-142): drop the `host` parameter; per uuid, the claim's host else `d.host`. Claude uuids go to the Claude reader, T3 uuids to `_t3_rows`; open the store only if there are T3 uuids.
- `_t3_rows` refuses "no calls and causes" (l.102-114): judge that over the whole batch's rows, single-host text unchanged.
- Five callers: `board/costs.py`, `commands/batch_status.py`, `commands/close_archive.py`, `commands/closing.py` (`record_pause` l.46), `commands/cost/command.py` (`batch_rows` l.146-160).
- `command.py` `_explain_notes` (l.131-143): `T3_NOTE` when any stint ran on t3code; same for `orchestration_share`.
- `price_table(repo, d.host)` can stay (claude and t3code share prices). `steering_windows` unchanged.
- `cost/shares.py`, `receipt.py`, `breakdown.py`, `sent_rows.py`: no change.

**Part 6:** `docs/hosts.md`, `docs/agents-and-models.md` (about l.115, l.144, l.203-204), `CONSTITUTION.md` `host` section (about l.736) and `brief` section (about l.659).

## Risks

**R1.** `rails_idle.running` (l.38-72) passes every earlier `foreman_transcripts` entry to `costs/endings.transcript_endings`. After t3code -> claude the old T3 thread ids have no Claude file, so `closing._apart_lines` (l.177-186) lists them "cannot be read". For `mcp:launch:<hex>` the cause is an `OSError` text holding the full path, so the user name (checked by probing the path on Windows; `mcp:<uuid>` gives only "the file is missing"). Fix: in `running`, leave out sessions whose claim host is t3code (about one line), and assert it in the C11 test. The other Claude readers (`agent_records`, `agent_context`, `agents_stopped`, `agent_handed_back`) tolerate thread ids (read, not run).

**R2.** `cost/t3rows.TaskWalk.read` (l.205-224) looks up every agent of `tied` in the T3 store and writes an unknown row for each one missing: a Claude-stint Driver would break C4. Walk only agents whose `agent` event falls in a T3 stint, but keep the full `tied` set for the untied/children exclusion. Simplest stint rule: walk the events in log order; the initial host is the first `host` event's `old`, else `d.host`; flip at each `host` event. This also keeps today's fixtures (no `host` event) working.

**R3.** Put the Claude-stint transcript paths into the same `shared` map as `steering_reads` (`t3rows.py` l.136-162), union the windows, and skip them in the Claude loop (C6). `allow_empty=len(uuids) > 1` stays counted over the whole batch.

**R4.** Under `skills/chantier/scripts/cli/tests/`:
- `test_watcher_line_seat.py`: CLAIMS (l.133-181) T3 rows with an unrelated or partial id now record the own id; SETS (l.184-224) T3 rows claim a claude batch, so `out[len(said)+1].startswith("next: ")` breaks except under a Board.
- `t3_world.py` (l.86-100), `test_driver_elsewhere_cost.py` (l.45-50): claim on claude then rewrite `host` to t3code; set the claim's host too.
- `test_cost_copilot.py` (l.104), `test_close_stopped_unreadable.py` (l.376): the same towards copilot, where they price.
- `evals/kit/dry_run.py`: the T3 batch is opened on t3code and `T3CODE_THREAD_ID` is popped (l.232-233), so no move and typed ids are kept; its "two steering ids" case (l.2194-2197) holds. `scenario/run_scenario.py`: no claim from a T3 session found. No change expected in either.

**R5.** `status/ready_line._driver_live` (l.34-39) says live for a claude batch unless the agent reads stopped or ended; a held T3 id reads neither, so the long gate is worded as owed by "its Driver". Within "readers follow the host with no change"; the new Foreman restarts the Driver (`agents set`). No change proposed.

**R6.** `docs/tutorial-claude-code.md` l.232 and `docs/use-cases.md` l.199. Add "until it moves to another host" there too if the Inspector should not find them stale.

**Values derived from `batch.host`** (the value frozen at open): recorded timing and team (re-read at the move); price table (same for both); context limits recorded per CR at `take` (a CR taken before keeps its own); `board/state.py` `steering_wake_min`; rules output; host rows; activity, context and stopped readers; the idle check's path (R1); cost reader choice (part 4). The other readers (`driver.py`, `facts.py`, `take_stack.py`, `orders.py`, `orders_handover.py`, `next_lines.py`, `rules.py`, `context_size.py`) follow with no change.

**Accepted or minor, no action:** the Chief of Staff's own cost is read by the batch's host after a move (`cost/chief.chief_read`, a cause does not refuse `close`; known limit); Drivers started by `delegate_task` during a pre-change stint recorded by Claude id stay unpriced, as today; `records_foreman` is false between `foreman set` and `foreman transcript`; the eval kit's audit of a moved batch is out of scope.

## Questions for the user

none.

## Evidence plan

- Kind: CLI behaviour (printed lines, `batch.json`, events, cost figures) and documentation.
- Tests (the proof): in-process under `skills/chantier/scripts/cli/tests/`, made-up transcripts and T3 store (`cost_world.py`, `t3_world.py`), `batch_helpers.host()` to set the session's host. One parametrized test over the host pairs (claude -> t3code, t3code -> claude, same, claude -> copilot, copilot -> t3code) carries C1-C4; C5-C12 extend existing tests; C13 is read at head.
- Before and after: on a claude batch claimed from a T3 session, base prints no `host:` line, leaves `batch.json`'s host and records the typed id; head prints the move, rewrites the record and records the thread id. Kept as text in `evidence/`, on made-up paths.
- No screenshot: the lines are plain uncoloured text (project screenshot guideline, "When a PR carries screenshots").
- Gates: `just check-changed origin/main` (the base of the brief), then the long gate `scenario` at the PR's head (C9).
- Cannot be shown: a real batch moved from Claude Desktop to T3 Code. The PR says so.
