# CR-702 investigation
Smallest change: one pure builder in `board/start_lines.py` plus a "read the live record" helper; call it from `board/command.py`, `commands/webui.py`, `forge/feed.py` + `forge/watch.py`, `commands/opening.py`, `commands/seat.py`; add `board`, `web` to `FULL_OUTPUT`; 3 doc edits; no Board or web code change.
Questions for the user: open: none.
Risks:
- R1 the ten-line cut on `board`/`web` already running
- R2 the watcher must build from its own entry, only when it started the Board
- R3 `board`/`web` with no chosen project
- R4 line order in `open`, `seat take`, `foreman transcript`
- R5 T3 Code watcher with no `Monitor` reads the line late
- R6 C14 needs a real T3 Code thread running the worktree's code

## Files and entry points
Paths under `skills/chantier/scripts/cli/src/chantier/`.

- `board/start_lines.py` (71 lines):
  - `progress_lines(host, port, read_key, project) -> list[str]`, next to `read_only_lines`. Returns `[]` with no read key, no project, `os.environ.get(VIA_SERVER)` (`core/remote_wire.py`), or a host that is not `t3code` (`plugin_files.detect_host()`, its `ChantierError` caught; this also covers an unknown `CHANTIER_HOST`).
  - Address: `links.url(host, port, read_key) + "&p=" + quote(project, safe="") + "#t3progress"`.
  - `recorded_progress_lines(repo)`: `state.live_entry(repo.git_dir, state.BOARD)` (dead PID gives None), `public_key(repo)`, `project_name(repo)`.
- `board/command.py`:
  - `_start` -> `_announce` (l. 270-288): the two lines after the `read_only_lines` loop.
  - `_joined` (l. 311-329) -> `start_lines.running_lines`: add a trailing `project=""`, `extend` right after `read_only_lines`. `test_board_idle.py:264` calls it positionally, so a default keeps it.
  - Project: `projects.home_id if projects.chosen else ""`. Covers `--restart`, `--new-key`, `--seat`, another port.
- `commands/webui.py`: running path (l. 46-49) passes the project to `_running_lines`; started path (l. 62-68) adds the lines after `read_only_lines`. The profile path (l. 35-37) returns earlier: nothing to do.
- `forge/watch.py` `Watch.start` (l. 205-221) and `forge/feed.py` `passed_on` (l. 198): pass `started=pid is not None`. `forge/watch_seatless.py` goes through `super().start()`, so `--no-seat` gets it too (D8). A Board started later by `_link` -> `connect` prints nothing (spec, Known limits).
- `commands/opening.py` `open_batch` (l. 341-357): right after the `next:` line and before `warned`, both with CRs and in the empty case (`_empty_lines(...) + link + warned`). No batch check needed.
- `commands/seat.py`: `_take` (l. 234; `_own_watch_line` at l. 258) and `_transcript` (l. 105; its `not_running_line` at l. 134), guarded by `autostart.open_record(repo) is not None`, before the watch line. In `_transcript` the direct-steering branch appends `not_running_line` inside an `if`: the link goes before that, in every branch. `_claim` (`foreman set`), `_get`, `_leave` stay untouched.
- `cli.py` `FULL_OUTPUT` (l. 64-99): see R1.
- Docs: `CONSTITUTION.md` "## The Chantier Board" (l. 211); `docs/chantier-web.md` "The link" bullet under "Starting the Chantier Board" (l. 229-248); `docs/server-api.md` "## The key" (l. 15). No card, topic or host row (C11).
- Board (section 4): `board/guard.py` `exchange` keeps every parameter but `k` and sends a relative `Location` with no fragment; `clients/web/js/core/router.js` rewrites in place with `location.hash` kept (l. 234, 247). By reading, the final address is `?p=<id>&v=home#t3progress`: C7 holds with no change.
- Tests to extend (`tests/`): `test_board_read_key.py` (C1, C2, C6, C8), `test_board_web_commands.py` (`web`; its `FakeBoard` writes no `board.json`, so `web` must build from the entry it got), `test_watcher_autostart.py` / `test_watch_board.py` with `watch_fakes.FakeBoard` (same remark), `test_open_empty_batch.py`, `batch_helpers.open_batch`. The `repo` fixture already clears the host variables; set `T3CODE_THREAD_ID` or `CHANTIER_HOST=t3code` per case.

## Risks
### R1 the ten-line cut on `board`/`web` already running
`cli.cut` (`MAX_LINES = 10`) applies to `web` and to a `board` that returns lines. `running_lines` holds up to 10 lines today; with 2 more, T3 Code would lose its last lines (`STOPS_IDLE`, `FORGE_WHEN_OBSERVED`, the foreign-build clause). The link itself stays (lines 5-6 at most). Adding `board` and `web` to `FULL_OUTPUT` avoids it and leaves other hosts byte for byte (their maximum is 10). Values measured from the line count: `tests/test_cli_runs.py` and `tests/test_allow_rules.py` (`MAX_OUTPUT_LINES = 10`), `tests/test_watcher_autostart.py` (`cli.MAX_LINES`); all run off T3 Code. `scenario/run_scenario.py` pops `T3CODE_THREAD_ID` and sets `CHANTIER_HOST=claude` (l. 394-401), so its `read-only:` readers do not see the new lines.

### R2 the watcher
`passed_on` runs on both a join and a start: gate on `pid`, which is None on a join or when another start won. Build from `self.entry`'s host and port, not from `board.json`.

### R3 no chosen project
`Projects.chosen` is False when a surface of several projects is opened with no `--project`; `home` is then only the first project. Pass no project in that case. The Board `web` or a watcher starts detached prints to nowhere, so no double line.

### R4 line order
`open` is cut at ten lines: the pair must sit before `warned` and the CR list. `_tail` and `with_notes` keep `watch: not running:` last only if the pair comes before it.

### R5 watcher without Monitor
`references/hosts/t3code.json`, `run-watcher`, way "a background command": the output is read when the command ends, so a declaration printed at the start reaches the thread late. `Monitor` (proved) is not affected. Not in the spec; no change proposed.

### R6 C14
The plugin is read from the main checkout, so the thread must run `uv run --project <worktree> chantier` on a throwaway copy of the demo, never the batch's own surface or Board.

## Evidence plan
Kind: CLI text output on one host; the Board's pages do not change. No PR screenshot: no coloured output, no page, no diagram.
- Before/after: on a copy of `docs/demo/` outside any repository, the outputs of `open`, `board` (started, then already running) and `seat take` with `CHANTIER_HOST=t3code`, at the base and at the head, keys replaced by `<read key>` and paths made up; one `CHANTIER_HOST=claude` pair, identical.
- C1-C6, C8-C10: in-process tests. C11, C12: read at the head.
- C7: Playwright Chromium on the demo, from the exact printed address; record the final address (no `k` in it) and the read-only mark, as text.
- C13: `just check-changed chantier/batch-38/cr-699-workers-wait-for-a-long-command-in-slice`, then the PR's CI and the local `scenario` gate.
- C14: a real T3 Code thread, both cases, the watcher started through `Monitor`.
- Cannot be shown: G3code finding the line and reading the percentage (out of scope). C14 cannot be shown by an agent that has no way to start or drive a separate T3 Code thread; it then says so.

Nothing was run for this map: it comes from reading the worktree at 7d614f28.
