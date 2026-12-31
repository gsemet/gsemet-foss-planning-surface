# CR-709 long gate red at a890604: diagnosis
Cause: a flake under load. A's watcher gave up on the board it had just started (no `welcome` within the fixed 20 s, `forge/watch.py:84` `SILENT_S`) and ended; the 3 FAILs follow. Not CR-709, not dfb40f9f's change, not time of day.
Proof: section 16d alone at a890604 passes 72/72; holding that one `welcome` gives the same 3 FAILs (69/72).
Not proved: "Why the answer took over 20 s" (not measured); "Load then" (not sampled).
Fix in CR-709: none. Run the long gate again on a quieter machine.

## Reproduction
`uv run --no-sync python -B <work>/debugger/probe.py <worktree> <out dir> [25 [2]]`, from the worktree.
It runs `forge_hub` only (section 16d) and logs each watcher's link time (`shim/sitecustomize.py`).

| run | injected | result | files |
| --- | --- | --- | --- |
| base | none | 72/72 | `run-base/` |
| delay | first `welcome` held 25 s, limit 20 s | 71/72: the `forge saw merged` FAIL, same message | `run-delay/` |
| early | the same, limit 2 s, so it ends before `status` | 69/72: exactly the gate's 3 FAILs | `run-early/` |

Console output: `../gates/debugger-forge-hub-{base,delay,early}.txt`.

## Cause and evidence
- Red transcript (`surface-board-github.md:661`): A's watcher printed `a chantier board 0.20.0 (PID 36600) holds this surface ... and does not answer`. That is its silent end (`forge/watch.py:275-293`).
- The other two follow. It had ended before the `status` of lines 639-657 (it ends with `watch: not running`, no `pull path` line). `merged(910)` was then set and `ended()` returned at once, so the journal was read before the forge reader's next cycle: empty.
- The board was alive: the same PID 36600 served `status` then and after. B's watcher and all later checks of 16d passed: only the first link to the cold board failed.
- Link times in the base run, another batch's pytest running (CPU 82 % sampled before it): 4.8 s for the cold board's first link, about 1.1 s for the 12 others.
- The limit is on `time.monotonic()`: no date or hour enters it.

## Not this CR, not main's last change
- `git diff dfb40f9f a8906046` is one file, `tests/test_open_empty_batch.py`, which the scenario does not import.
- From the last green CI of main (78bc0764) to dfb40f9f, `board/`, `forge/`, `clients/tui/` and `scenario/` change in `board/crs.py` (one row field) and `board/key.py` (`st_ino` in the reread mark). A refused key prints another line.
- `just scenario (ubuntu-latest)` passed on main at dfb40f9f (CI run 52952270733). That run's red job is `just check (ubuntu-latest)`.

## Why the answer took over 20 s
Not measured: the red run's workspace is removed and its transcript has no times. It may be the WebSocket missing its 5 s and the HTTP long-poll (30 s timeout, above the watcher's 20 s) not answering in time.

## Load then
The red run: 7 of 10 units over budget, stack 1724 s for 750 s, release 1413 s for 585 s, surface-board 1483 s for 780 s. CPU was not sampled. The full `surface-board` unit was not rerun alone.

## Beyond this CR (follow-up, not a CR-709 change)
The same family as CR-695's diagnosis (board start, 20 s, `forge/watch_seat.py:33` `START_S`): under load a watcher ends although its board is alive.
Place to fix: `SILENT_S` in `forge/watch.py:84` (and `START_S`), or a test override for the scenario's watchers beside `CHANTIER_FORGE_TEST_TIMES`.
