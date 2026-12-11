# Seen once while probing: a scratch board that did not exit after server.stop

Head 20e09d6, probe board on 127.0.0.1, port 55102 (PID 47888, launcher 41176), my own process.

- `POST /api/v1/call/server.stop` answered, the port closed, the process stayed (more than 3 min).
- `python -m asyncio pstree 47888`: `Server.serve` -> `uvicorn Server.shutdown` ->
  `_wait_tasks_to_complete` -> `asyncio.base_events.Server.wait_closed` (no graceful timeout).
- It happened after the probe's browser had been closed by an exception of the probe itself.
- The CR changes no server file (`git diff --stat 2b2a9bc..HEAD -- .../board .../hub` is empty), so
  this is not the CR's change. Not reproduced on base: not a judged claim.
- Ended with `taskkill /PID 41176 /T /F` (by PID, my own probe board).
