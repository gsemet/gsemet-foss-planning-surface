# A scratch board that does not exit after server.stop (pre-existing, not the CR's)

- `POST /api/v1/call/server.stop` answers and the port closes, but the process stays.
- `python -m asyncio pstree <pid>` (first sighting, head 20e09d6): `uvicorn Server.shutdown` ->
  `_wait_tasks_to_complete` -> `asyncio.base_events.Server.wait_closed`, with no graceful timeout.
- `stop_check.py <checkout>` (5 turns, 4 pages opened and closed, then server.stop, 30 s):
  base 2b2a9bc: 4 of 5 still running; head 20e09d6: 3 of 5 still running. Seen at base, so not
  the CR's. The CR changes no server file. Windows, CPython 3.15.2.
- Every board left was my own probe's, ended with `taskkill /PID <launcher> /T /F`.
