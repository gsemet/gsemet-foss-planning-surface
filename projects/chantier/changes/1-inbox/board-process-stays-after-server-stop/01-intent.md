# The board's process must end after `server.stop`

Asked by the user on 2026-12-11 ("do the 2 CRs right away").

## What was seen

A Driver of batch-35 (CR-620, a Verifier probe, Windows, CPython 3.15.2) found that after
`server.stop` the board answers and its port closes, but the process stays: 3 of 5 and 4 of 5 runs
with 4 pages opened and closed first, on the base 2b2a9bc too. The stack showed uvicorn's shutdown
waiting in `asyncio` `Server.wait_closed` with no graceful timeout
(`4-batch/3-done/620-notifications-live-recent-activity/work/verifier/server-stop-hang.md`).
Not reproduced by the Chief of Staff; not known to have happened in real use.

## Why it matters

`chantier serve --restart` waits for the old process to end and gives up if it does not; the new
board cannot start while the old one holds the surface's lock.

## Goal

After `server.stop`, the board's process ends within a bounded time, even with pages that were or
are still connected, after its writer's last cycle. Reproduce the hang first.
