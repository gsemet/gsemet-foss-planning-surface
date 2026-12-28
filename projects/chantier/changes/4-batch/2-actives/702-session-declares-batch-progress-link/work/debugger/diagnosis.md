# CR-702: red `surface-board` check "the seatless watcher tells the take-over and links on"

Verdict: a timing flake that main has too. CR-702 neither causes it nor widens it in any measurable way.
Cause: the seatless watcher got no answered link for 20 s (`SILENT_S`, forge/watch.py) and ended,
before the scenario's `seat take`; the check only reads that end later, after the take-over.
Not proved: "Why the link was not answered" (no server log, the world is removed).
Not proved: "A red run on main itself" (same code path reproduced on the base, not the scenario).

## Evidence

1. The end came before the take-over, so the take-over did not fail. The printed line is
   `SEATLESS_LINK_ENDS["silent"]`. `SeatlessWatch._silent` (forge/watch_seatless.py) gives it only
   when no seat of the surface names a session; with one it gives `SEATLESS_NO_LINK`
   ("did not answer and a seat of the surface names a session"). `seat take sess-c` names one.
   The repro shows both lines.
2. The take-over itself worked: the two checks before it passed (the old server took
   `board.stop` and ended, a new PID serves), and so did the publication check after it. The old
   server had also synced the filed CR. So it was not hung for good.
3. Same behaviour on base and head: `repro_silent.py` prints the same lines on bfa4891 (= HEAD~1,
   the main checkout) and on 4603d77. Output: `evidence/debugger-surface-board-silent.txt`.
4. CR-702 changes none of watch_seatless.py, watch_confirm.py, watch_seat.py, watch_cmd.py,
   clients/tui/link.py or scenario/run_scenario.py. In watch.py it changes one line, in `start()`,
   after the link is opened: `passed_on(..., pid is not None)`.
5. What it adds on this path: one `board.json` read and an environment check in the watcher, and
   the same check once in the server's start. It returns [] here (the scenario drops
   `T3CODE_THREAD_ID`, run_scenario.py:401; no progress line in the output), 0.26 ms. `poll` also
   drains the link's queue before it looks at the 20 s, so a slow `start()` cannot end it.
6. The same unit passed 413/413 at 7cad382. The one red run was on a loaded machine (every unit
   far over its time budget, per the brief). A search of the local `scenario/results` folders
   found this red check in that run only.

## Reproduction

`uv run --no-sync --project <main checkout> python -B -I work/debugger/repro_silent.py <tree> <empty scratch folder>`

## Not proved

### Why the link was not answered
Load is the likely reason (WebSocket open and welcome have 5 s each, then the HTTP poll, all
within 20 s), but the run keeps no server or link log.

### A red run on main itself
No scenario unit was run (a gate was running in the worktree). The proof is the fake-board repro
on the base and the untouched code.

## Place to fix (not in this CR)

No change is needed in CR-702: let the running gate decide. If it recurs, file it on main:
`SILENT_S = 20.0` in forge/watch.py for a seatless watcher under load, or, in the scenario's
`seatless_griller`, a check that `mine` is still alive just before `seat take`, so the red names
the real moment.
