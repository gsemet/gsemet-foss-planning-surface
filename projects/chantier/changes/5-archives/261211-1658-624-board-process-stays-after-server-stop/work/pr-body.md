## Summary

After `server.stop`, the board answered and closed its port, but its process could stay alive and keep the surface's lock, so `chantier serve --restart` gave up on it. The server's shutdown now has a bound, so the process ends by itself, even with web pages connected before or still connected, after the writer's last cycle.

## Deliverables

- The board's process ends within a bounded time after `server.stop`.
- A probe on Windows (5 runs, each with 4 pages opened and closed, then `server.stop`, 30 s wait): before the fix (at `d7c924c`), 1 of 5 processes was still running, stuck in uvicorn's wait for open connections; with the fix (at `0c14dc5`), 0 of 5.

## Blast radius

The change touches only how the board's server stops.

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- A held long-poll is answered at once when the server stops, with the events it has, rather than cut at the bound: cancelling its task does not end the worker thread that holds it, and that thread would keep the process.
- The process is ended from inside, by a bounded shutdown, never by killing it from outside.
- The wait for the WebSocket closes has its own bound, since a client that reads nothing never takes its close frame.

## Known gaps

- A request still running when the stop arrives is waited for until it ends. The bound does not cut a call that a worker thread is already running.
- A stop can wait on clients twice, so up to about 10 s before the writer's last cycle. This is still far under the 120 s that `serve --restart` waits.
- Past the bound, uvicorn may print on the board's error output that it cancelled running tasks, with their tracebacks. It is left as it is.
- No test fails on Windows if only the bound on the WebSocket closes is removed: the test queues too little to block a close there. The bound was checked by hand with more queued.

<details>
<summary>Details</summary>

## Changes

- `board/api/times.py`: new `STOP_GRACE_S` (5 s).
- `board/app.py`: uvicorn's `timeout_graceful_shutdown` is set to it, and the closing of the WebSockets is bounded by it.
- `board/api/push.py`: `PushLoop.release()` answers every held long-poll and holds none after.
- `docs/server-api.md`: the `server.stop` row says the board ends within a bounded time.

## Impacts

- `server.stop` and `serve --restart` end the old board even with clients connected. What they refuse is unchanged.

## Test plan

- [x] New or changed tests: pass at `0c14dc5`, fail on the previous code (`6a0e121`)
- [x] Local gates at `0c14dc5`: `just scenario` passed (Windows); some units ran over their time budget, which only warns
- [x] Evidence: 5-run probe on Windows at `0c14dc5`, 0 of 5 still running
- [x] Review: approved at `0c14dc5` (carried from `a04ad58`: rebase, same patch)
- [x] Verified at `0c14dc5`
- [x] CI green at `0c14dc5`

</details>

## Internal references

- CR-624, `server-stop`.
