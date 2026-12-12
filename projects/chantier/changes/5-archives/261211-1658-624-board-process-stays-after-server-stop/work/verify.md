# CR-624 verification

Head: 0c14dc5b34ba55471efb06fda8bf250f66f47edd

PR: https://github.com/gsemet/chantier/pull/649 (base main 6a0e121). No earlier judgment. Windows 11, CPython 3.15, uvicorn 0.54.0.
`<head>` is the CR's worktree, `<base>` a detached worktree of 6a0e121 under `work/scratch/` (removed at the end), `<work>` this folder. Scripts and logs are in `verifier/`.

## Specification evidence 1: the hang at the base

- Judged: d7c924c7 (the Driver's run, cited as the record the specification asks for): `repro-base.log` ends `1 of 5 still running`; `stack-batch-35-CR-624-turn3.txt` shows `Server.shutdown` -> `_wait_tasks_to_complete` -> `wait_closed`.
- Judged: 6a0e121 (mine): see "The real flow with clients connected", base rows: the process stays.

## Specification evidence 2: the probe at the head

- SHA 0c14dc5. `uv run --script <work>/probe/stop_check.py <head>` (5 turns, 4 pages opened and closed, `server.stop`, 30 s wait).
- Output: `turn 0: exited 0` ... `turn 4: exited 0`, `0 of 5 still running`.

## The real flow with clients connected (real `chantier serve`, scratch surface)

`uv run --script <work>/verifier/real_stop.py <head> <tree> stop|restart`: 2 pages left open, 15 long-poll clients that poll again, a WebSocket that reads nothing with 600 answers queued, two more WebSockets (one with no hello), a POST whose body never ends, a half request line, a silent connection, a client that asks 200 pages and reads none. One new backlog item is written just before the stop.

- SHA 0c14dc5, `server.stop` (`real-head-stop.log`): `server.stop: 200`, `old board process exited 0 11.00 s after the stop was asked`, `port silent: True`, the `server` entry gone from `server.json`, a new board then starts over the same surface.
- SHA 0c14dc5, only after the writer's last cycle (same log): `origin/main holds the new item before the stop: False`, after the exit `origin/main moved: True; holds the new item: True`, `last commit on origin made 10 s after the stop was asked`.
- SHA 0c14dc5, `serve --restart` (`real-head-restart.log`): `serve --restart: the new board announced after 18.55 s`, `board stopped: chantier 0.17.0 (PID 29428, ...)`, `old board process exited 0`, the new item on origin, `server.json names the new board: True`.
- SHA 6a0e121, `server.stop` (`real-base-stop.log`): `old board process STILL RUNNING 45 s after the stop was asked`, port silent, `server`, `writer` and `hub` entries left in `server.json`.
- SHA 6a0e121, `serve --restart` (`real-base-restart.log`): `error: board not restarted: chantier serve 0.17.0 (PID 20108) is still stopping after 120 s`.
- The two base boards that stayed were ended by their own PID tree (the probe's own children).

## One client kind at a time

- SHA 0c14dc5. `uv run --script <work>/verifier/real_cases.py <head> <head>` (`real-head-cases.log`):
  - `no client: ... exit 0 after 0.61 s`
  - `5 idle WebSockets: ... 0.55 s`; `a WebSocket with no hello: ... 0.54 s`
  - `16 held long-polls: ... exit 0 after 0.60 s; 16 long-polls answered ['200 events=0'] within 0.12 s`
  - `a deaf WebSocket, 600 answers queued: ... 10.64 s; Cancel 0 running task(s), timeout graceful shutdown exceeded`
  - `a POST whose body never ends: ... 5.64 s; Cancel 1 running task(s), ...`

## A WebSocket `close` that never completes (specification, section 2)

- SHA 0c14dc5 sources, run in `<base>`. `pytest test_closes_probe.py -s` (`verifier/test_closes_probe.py`: 8 frames of 8 MiB queued on a client that reads nothing, `STOP_GRACE_S` 2).
- With the head's code: `writable set: False buffered: 8388642`, `server thread alive: False after 4.18 s; ['close ended by CancelledError after 2.02 s']`.
- With `await closes` in place of the bounded wait: `server thread alive: True after 30.03 s; []`. The bound on the closes is needed and works.

## Specification evidence 3 and 4: the tests

- SHA 0c14dc5: `pytest tests/test_server_stop.py tests/test_server_api_ws.py -q` -> `23 passed in 4.38s`.
- SHA 0c14dc5 tests on 6a0e121 sources (`STOP_GRACE_S` patched with `raising=False`, since the base has no such name): `3 failed`: `deaf_socket` and `held_poll` `assert not thread.is_alive()`, and `assert None is not None` for `timeout_graceful_shutdown`.
- SHA 0c14dc5, one part of the fix removed at a time (`verifier/mutate.py`): none removed `3 passed`; no `timeout_graceful_shutdown`: `deaf_socket` and the config test fail; no `push.release()`: `held_poll` fails; closes not bounded: `3 passed` (see Notes).

## `docs/server-api.md`, the `server.stop` row

- SHA 0c14dc5: "ends within a bounded time after that cycle, even with clients connected", "a held long-poll answers at once", "waited for at most 5 s a time": true by the runs above (0.12 s for the polls; 5 s for the closes, 5 s for the connections left). The writer's cycle is run after those waits, and the process exits right after it.

## What is unchanged

- SHA 0c14dc5: `git diff --stat 6a0e121 HEAD -- board/restart.py board/api/ops.py clients/web` prints nothing; `restart.py:25: WAIT_S = 120.0`; `board/command.py` (the `finally` order) is not in the diff. `server.stop` refusals are in `ops.py`, unchanged.
- SHA 0c14dc5: `pytest skills/chantier/scripts/cli/tests -k "restart or server_stop or server_api"` -> `78 passed, 4284 deselected`.

## Gates and CI

- Long gate `scenario`: `gates/20261211-151002.log`, first line `... head 0c14dc5b34ba55471efb06fda8bf250f66f47edd`, last `result: pass at 0c14dc5...` (some units over budget, `WARN`); `handoff CR-624` shows `[x] long gate passed`. Not run again.
- `gh pr checks 649` at head 0c14dc5: `just check` ubuntu, windows 1/2 and 2/2, macos 1/2 and 2/2 `pass`; `just eval-dry-run` ubuntu and windows `pass`; `just scenario (ubuntu-latest)` `pass`.

## The PR's description (as first judged)

- Renders; no image. "No screenshot" does not apply: nothing visible changes.
- Summary: the stay and `serve --restart` giving up (base rows above); the bound, pages connected, after the writer's last cycle (head rows).
- Deliverables: 1 of 5 before (`repro-base.log`, d7c924c7), 0 of 5 with the fix (my probe, 0c14dc5).
- Blast radius: one commit on 6a0e121 (`git log origin/main..HEAD`), only the stop path in the diff.
- Autonomous decisions: long-poll answered at once (cases above; `held_poll` fails without `release()`); no outside kill (the diff); the closes' own bound (closes probe).
- Known gaps, running request (SHA 0c14dc5, `verifier/real_running.py`, one op made to take 25 s, stop 3 s in): `server.stop 200; exit 0 after 22.25 s`. About 10 s: 10.64 s and 11.00 s above, under `WAIT_S` 120. uvicorn's line: seen, with `CancelledError` tracebacks.
- Test plan: tests (above); local gates (gate log); Review: Driver's notes `r1 approved at d7c924c7..., committed as a04ad58`, carried to 0c14dc5: `git range-diff` prints `a04ad582 = 0c14dc5b`, same `git patch-id` 6656084e.
- No `issue:` line in the CR's folder.

Wording: Deliverables: "before the fix, 1 of 5 processes was still running, stuck in uvicorn's wait for open connections; with the fix, 0 of 5." -> "before the fix (at `d7c924c`), 1 of 5 processes was still running, stuck in uvicorn's wait for open connections; with the fix (at `0c14dc5`), 0 of 5."
Wording: Test plan: "New or changed tests (they fail on the previous code)" -> "New or changed tests: pass at `0c14dc5`, fail on the previous code (`6a0e121`)"
Wording: Test plan: "Review: approved at `0c14dc5` (carried from `a04ad58`)" -> "Review: approved at `0c14dc5` (carried from `a04ad58`: rebase, same patch)"
Wording: Test plan: "- [ ] Evidence" -> "- [x] Evidence: 5-run probe on Windows at `0c14dc5`, 0 of 5 still running"
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green at `0c14dc5`"
Wording: Known gaps: "that it cancelled running tasks. It is left as it is." -> "that it cancelled running tasks, with their tracebacks. It is left as it is."

## Description pass (posted body only, no probe or test run again)

- SHA 0c14dc5: `gh pr view 649 --json headRefOid,body,title` gives head `0c14dc5b34ba55471efb06fda8bf250f66f47edd`, as `git rev-parse HEAD` does; no move since the judgment above.
- The six `Wording:` lines below are all applied in the posted body.
- Boxes now checked. Evidence: my probe, `0 of 5 still running`. Verified: `chantier log CR-624` has `verdict result=VERIFIED head=0c14dc5...`. CI green: `gh pr checks 649` shows 8 of 8 `pass`.
- New Known gaps bullet (no test fails on Windows without the bound on the WebSocket closes; checked by hand with more queued): proven by `mutate.py` (`3 passed`), the closes probe and the first Note below.
- The rest renders and matches the diff as judged above; no image.

## Notes (not a failed claim)

- No shipped test fails on Windows when the bound on the WebSocket closes is removed: `deaf_socket` queues 2 frames, which do not fill the send path there (the closes probe saw `writable set: True` before the stop). With 6 more frames the close blocks. Linux and macOS were not tried for this.
- `deaf_socket` still fails on the base, as evidence 3 asks.

## Left behind

- No process, board or worktree of mine is left; `work/scratch/` is empty.

VERIFIED
