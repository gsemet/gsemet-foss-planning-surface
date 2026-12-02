# The board and hub survive the watcher's Monitor expiry on T3 Code

## Goal

On T3 Code, the web board and the forge hub (one process, `chantier serve`) must stay up when the watcher's `Monitor` ends. Today they go down at each 30-minute expiry. In eval run 6 the run saw six board PIDs, one per Monitor. At each expiry `status` said `forge hub: none running` while `foreman watch: running`, so no forge event (merge, red CI, conflict, wait cleared) reached the Foreman until the operator re-armed the watcher.

After this CR, on Windows, a board that a watcher (or `chantier webui`) starts is not part of the watcher's job, so the end of the watcher's `Monitor` does not take it down. The board still stops by its own rules. The `run-watcher` host row tells the session that the board outlives the expiry and that a watcher re-armed at the expiry links to it from the cursor in its printed command.

The cause is probable, not proved: `spawn()` in `skills/chantier/scripts/cli/src/chantier/hub/feed.py` starts the board with `CREATE_NEW_PROCESS_GROUP | CREATE_NO_WINDOW` and no breakaway from the job the host's `Monitor` puts the watcher in. That the host's end of the `Monitor` stops the board is seen (`docs/proofs/t3code.md`); whether it does so by the job or by a kill of the process tree by parent PID is not known. Proving the mechanism is the first step of the work (decision Q1); the tests of Part 5 and the `AGENTS.md` clause of Part 4 are written, or kept, only after Part 1 names it. A tree kill is "another cause" of Q1: the CR then fixes that proved cause and says so.

## What changes

### 1. Prove the cause, on Windows, with T3 Code's `Monitor` (first, before any code change)

- A small test of the spawn: under `Monitor`, a process starts a child with `feed.spawn`'s current flags and a child with the breakaway added (a throwaway child that only writes its PID to a file and sleeps). The `Monitor` is left to expire. After the expiry, the two children are checked by PID: which one is gone and which one lives.
- Then the board through the same `feed.spawn` under `Monitor`: the Driver runs `chantier webui` under `Monitor` with its longest timeout (30 minutes), the board's PID recorded in `server.json`; at the expiry, whether that PID lives, and what `status` says. A Driver does not hold the seat, so the watcher's own start of the board (`hub/watch_seat.py`) and its re-link are not exercised by the Driver: the proof of the real watcher across an expiry is the next eval's report (decision Q9), and the CR claims no more.
- Record the results (commands, PIDs, what was seen, the date, the head) in the CR's notes, and in the `run-watcher` section of `docs/proofs/t3code.md` as what was seen, marked untested as the file does today.
- If the proof shows a cause other than the job's breakaway, the CR fixes the proved cause and says so in its notes (decision Q1). Parts 2 and 4 below then name that cause instead; the rest stands.
- The throwaway children are the test's own: it stops them by the PID it recorded, never by name or pattern (floor 10).

### 2. The start of the board, `hub/feed.py`

- `spawn(argv, cwd)` on Windows adds the breakaway from the parent's job (`subprocess.CREATE_BREAKAWAY_FROM_JOB`) to its flags: `CREATE_NEW_PROCESS_GROUP | CREATE_NO_WINDOW | CREATE_BREAKAWAY_FROM_JOB`. `DETACHED_PROCESS` stays out (its reason is in the docstring: Windows ignores `CREATE_NO_WINDOW` under it and each child opens a console). Its docstring says why the breakaway is there: a host's job (T3 Code's `Monitor`) ends the processes it holds.
- On macOS and Linux the spawn is unchanged: `start_new_session=True`, no other flag (decision Q2).
- `spawn` is the one start of the board: `Board.spawn` in `hub/feed.py` is used by the watcher (`hub/watch.py`, `self.board.spawn(serve_argv(...))`) and by `chantier webui` (`commands/webui.py`). Both get the breakaway; no second spawn is written.
- The board and the hub are one process. It still stops by its own rules, unchanged (decision Q3): when its seat leaves, and 30 minutes after its last subscribed client (`--stop-idle`); the hub started by `webui` stops 30 minutes after its last client. Only the end of the watcher's `Monitor` no longer takes it down. No new rule, flag or setting.
- What the watcher does when it finds the board running (it links to it from its cursor, `watch_confirm.started_by`) is unchanged: a watcher re-armed after an expiry finds the surviving board and links again.

### 3. The `run-watcher` host row, `skills/chantier/references/hosts/t3code.json`

- The `Monitor` way keeps its line "At its expiry, while a batch runs or is paused, run again the command the last `still watching` line printed" and says, in the line that follows it or in place of one, that the board outlives the expiry and the re-armed watcher links to it from the cursor in that command. No re-arm before the expiry (decision Q8): the watcher's lock (`hub/watch.py` calls `self.own.acquire()` and ignores a `False`, `hub/lock.py`) is advisory, not a refusal, so a second watcher of the same session would start beside the first and could print duplicate blocks. The way keeps its present lines on "no batch running or paused: do not arm it again at its expiry".
- The row and the way stay `untested` (decision Q4): they turn `proved` only by a later eval's report that shows the board up across an expiry, never by this CR. The row's `means` say only what the board does; no word of the proof's state goes in a `means` line (`test_means_carry_no_history` refuses `proved` and `untested` there): the mark and the printed sentence carry it.
- The row's limits (`skills/chantier/scripts/cli/tests/test_host_rows.py`): 2 to 4 `means` per row and per way, 160 characters at most per line; the row already has 4. The new text fits the way's lines or replaces lines, and never adds a fifth.
- `docs/proofs/t3code.md`, `## run-watcher`: adds what was seen at the proof (part 1) and the line that the row turns `proved` only by an eval's report. The `## run-watcher` heading stays (a test checks every capability is a heading there).
- The other host rows and files (`claude-code.json`, `copilot.json`) are not changed by this CR.

### 4. `AGENTS.md`

- The server/hub paragraph (the surface server's start by a session's watcher or by `chantier webui`) names the breakaway: on Windows the board is started outside the watcher's job (a new process group, no console window, a breakaway from the job), so that a watcher's end, a host's `Monitor` expiry included, does not stop it; on macOS and Linux it is a new session. One clause; the rest of the paragraph is unchanged.

### 5. Tests

- `skills/chantier/scripts/cli/tests/test_watch_board.py`, `test_the_start_is_detached_on_each_system`: on Windows the asserted flags become `CREATE_NEW_PROCESS_GROUP | CREATE_NO_WINDOW | CREATE_BREAKAWAY_FROM_JOB`, still without `DETACHED_PROCESS` and without `start_new_session`; the macOS and Linux branch is unchanged. This one is the unit test with a faked `Popen`; it runs everywhere.
- A real spawn test on Windows (decision Q6), in the test suite `just check` runs, skipped where the system is not Windows: it creates a job object of its own (`ctypes`, kill-on-close, breakaway allowed), puts a launcher process in it, which calls `feed.spawn` for a child that sleeps and records its PID; it closes the job, so the launcher dies, and checks that the child is alive; then stops the child by the PID it recorded. The same test without the breakaway shows the child dead (the control, so the test proves something). It is fast (seconds) and stays within `just test`'s budget. A job that a CI runner already holds around the whole run must not make it fail for a reason of the runner: the test builds its own job and never depends on the runner's.
- `test_host_rows.py`: `test_the_t3code_watcher_row_names_its_task_and_its_ways` adds the checks of the new text (the board outlives the expiry and the re-armed watcher links from the cursor; the row and ways still `untested`).
- `test_brief_bytes.py` measures briefs against host rows; if the new row text moves a measured size, the test is updated with the measure, not loosened.
- `just check` passes on the three systems; the fix is tested on Windows (the real spawn test, and the proof of part 1 with T3 Code's `Monitor`).

## Decisions of the answers (`02-answers.md`)

- Q1 Scope: the three points of the request. The cause is proved first on Windows; if the proof shows another cause than the job's breakaway, the CR fixes the proved cause and says so in its notes. (Parts 1, 2.)
- Q2 On macOS and Linux the spawn is unchanged. (Part 2.)
- Q3 The board still stops by its own rules (seat left, 30 minutes with no client); only the Monitor's end no longer takes it down. (Part 2.)
- Q4 The `run-watcher` row turns `proved` only by a later eval's report (the next run), not by this CR; this CR leaves it `untested` with the new text. (Part 3.)
- Q5 `AGENTS.md`'s server/hub paragraph names the breakaway. (Part 4.)
- Q6 The Windows test is a real spawn test in `just check` where Windows runs it. (Part 5.)

## Out of scope

- Marking the `run-watcher` row or its ways `proved` (Q4); that is the next eval's report.
- A change to the watcher itself, its lock, its `--stream` form, its 2-hour end, its start line or its events.
- Another process's start: `chantier gate` (`commands/gate.py`), the board's Griller (`board/griller.py`), the launcher (`launcher.py`), the autosync tool.
- The `Monitor` tool, the `schedule_task` re-arm, the Foreman's heartbeat: no change of what they do; only the row's re-arm text.
- The other hosts' rows (Claude Code, Copilot) and macOS or Linux behaviour.
- Any change to the board's stop rules, the hub's reads or the `--stop-idle` delay.

## Evidence

- The notes of the proof (part 1): the throwaway children's PIDs and which lived after the `Monitor`'s expiry, and the real board's PID before and after a real 30-minute expiry, with `status` showing `forge hub: running` after it.
- The unit test of the flags and the real Windows spawn test (with its control) green in `just check` on Windows; `just check` green on Linux and macOS (CI).
- The `run-watcher` row's new text, readable with `$CHANTIER host run-watcher` on `t3code`, marked `untested`.
- `AGENTS.md` names the breakaway.
- The PR's Known gaps say the row is not proved: only an eval's report showing the board up across an expiry proves it.

## Further decisions (taken for the owner, `02-answers.md` Q7 to Q10)

- Q8 The row says to re-arm at the expiry, never before (the watcher's lock is advisory); the surviving board and the re-link from the cursor lose no event. (Part 3.)
- Q9 The Driver proves the spawn and `chantier webui` under `Monitor`; the real watcher across an expiry is proved by the next eval's report only. (Part 1.)
- Q7 If the job refuses a breakaway (`PermissionError`), the Driver stops, the CR says so with the proof, and no other mechanism (Task Scheduler, WMI, a launcher service) is built without the user's word. (Parts 1, 2.)
- Q10 The tests of Part 5 and the `AGENTS.md` clause of Part 4 are written after Part 1 names the mechanism (job or tree kill). (Parts 4, 5.)
