# The board's process ends within a bounded time after `server.stop`

Short name: `server-stop`. Destination: the running batch, batch-35 (server-stop-Q1).

## Goal, in the user's terms

After `server.stop` (sent by `chantier serve --restart`, by a take-over of a seatless watcher's
board, or by any private-key client), the board's process ends within a bounded time, even when
web pages were connected before or are still connected, and only after its writer's last cycle.
So `serve --restart` never gives up on an old board that answered the stop but stayed alive and
kept the surface's lock (`chantier/hub.lock`).

## What was seen (the starting point)

CR-620's Verifier, on Windows with CPython 3.15.2, opened and closed 4 board pages, then sent
`server.stop`: the board answered and its port closed, but the process was still running 30 s
later in 3 of 5 runs at head 20e09d6 and 4 of 5 at base 2b2a9bc
(`4-batch/3-done/620-notifications-live-recent-activity/work/verifier/server-stop-hang.md`, its
probe `stop_check.py` beside it). The stack (`python -m asyncio pstree`) stood in uvicorn's
`Server.shutdown` -> `_wait_tasks_to_complete` -> `asyncio.base_events.Server.wait_closed`.

In uvicorn 0.54.0 (pinned in `uv.lock`), `Server.shutdown` bounds `_wait_tasks_to_complete` only
by `config.timeout_graceful_shutdown`, which is `None` by default: the wait for open connections
and for `asyncio.Server.wait_closed()` (which, since Python 3.12, waits for every connection the
listening server accepted to be released) is unbounded. The board builds its `uvicorn.Config` in
`make_server` (`skills/chantier/scripts/cli/src/chantier/board/app.py`) with no such timeout.

## What changes

### 1. Reproduce the hang first

Before any fix, the Driver reproduces the hang at the CR's base and keeps the evidence in the CR's
`work/` folder: CR-620's probe (`stop_check.py`, with `probe_lib.py`, run with `uv run --script`
against the checkout under test, a scratch surface, 5 turns, 4 pages opened and closed, then
`server.stop`, 30 s wait) or an equivalent, with the count of runs whose process stayed, and the
stack of one that stayed. Any board the probe leaves is the probe's own, ended by its own PID
tree (floor 10: never by name or pattern). If the hang does not reproduce, the Driver says so,
keeps the runs' counts in `work/`, and the CR still ships the bound (2) and its tests (evidence 3
and 4) on CR-620's Verifier evidence (see Decisions).

The same probe is run again at the CR's head: 0 of 5 left (part of the evidence).

### 2. Bound the server's shutdown

In `make_server` (`board/app.py`), the `uvicorn.Config` gets `timeout_graceful_shutdown` set to a
new constant of the API's times, `STOP_GRACE_S` in `board/api/times.py` (5 s is the expected
value; a long-poll held at `HOLD_S` is cut at the bound, which is the point of a stop). Past the
bound, uvicorn cancels the tasks still running and `shutdown` returns, so `Server.run` returns to
`_run` (`board/command.py`) and its `finally` runs as today: the board Griller's turns stopped,
the idle thread, **the writer's last cycle (`WriterThread.stop`, at most `writer.times.FINAL_S`)**,
the file watch, the push loop, the forge hub, the socket, then the `server` entry of
`server.json` removed. The order of that `finally` does not change.

If the reproduction shows that, with the bound, the process still stays after `_run` returns
(another wait: the event loop's teardown, a worker thread, a held connection's transport), the
Driver finds that wait from the stack and bounds it at its own place, with the same goal and no
kill of the process from outside: the process ends by itself. The overridden `shutdown` in
`make_server` (the Griller's turns stopped, then every WebSocket closed with 1001) keeps its
behaviour; the bound must also cover a WebSocket whose `close` never completes.

### 3. The time `serve --restart` waits

`restart.WAIT_S` (120 s) already covers the bound plus the writer's last cycle (`FINAL_S`, 30 s);
it does not change. `docs/server-api.md`'s `server.stop` row says the board ends within the
bound after its writer's last cycle, even with clients connected.

## Decisions (from `02-answers.md`)

- server-stop-Q1: done now, in the running batch (batch-35). How the process is ended in time is
  left to this specification: a bounded graceful shutdown inside the process (above), never an
  outside kill.
- Spec critic: none (the user's call: small and local).
- Settled by the Chief of Staff: if the hang does not reproduce at the base (the Chief of Staff
  did not see it either), the CR still ships the bound (2) and its tests (evidence 3 and 4), on
  CR-620's Verifier evidence; evidence 1 is then the record of the runs that did not reproduce it,
  and evidence 2 still requires 0 of 5 at the head.

## Out of scope

- Any change to what `server.stop` refuses (a client's command running) or to `serve --restart`'s
  asks, refusals and their texts.
- The board's other ends (`--stop-idle`, the seat leaving, Ctrl-C) beyond what the same bound
  gives them for free.
- The web client: no file under `clients/web/` changes.
- Killing a board from outside, or any new stop command.

## Evidence that proves it

1. The reproduction at the base (section 1): the count of runs left and one stack, in `work/`
   (or, if none stayed, the counts of the runs that did not reproduce it).
2. The same probe at the head: 0 of 5 runs left 30 s after `server.stop`, on Windows.
3. A test in `skills/chantier/scripts/cli/tests/` (beside `test_server_api_ws.py`'s `served`
   fixture, which runs the real `make_server` in a thread): a real board with a client connection
   that keeps the shutdown waiting (one that reproduces the wait in-process, for instance a
   WebSocket that never answers the close, or a held long-poll), then `should_exit`; the server's
   thread ends within `STOP_GRACE_S` plus a margin. The test is shown red at the base (or, if no
   in-process client reproduces the wait, the Driver says so and the probe of point 2 stands
   alone). The test patches `STOP_GRACE_S` short so `just test` stays within its time budget.
4. A test that reads `make_server`'s config at the head under test and finds
   `timeout_graceful_shutdown` set (not `None`).
5. `just check-changed` green for the Coder's rounds; the PR's `check` jobs on the three systems;
   the long gate `scenario` (the change touches the CLI).

## Questions for the Chief of Staff

1. If the hang does not reproduce at the base on this machine (the Chief of Staff did not see it
   either), does the CR still ship the bound (2) and its test (3, 4) on the strength of CR-620's
   Verifier evidence alone? The specification assumes yes.
