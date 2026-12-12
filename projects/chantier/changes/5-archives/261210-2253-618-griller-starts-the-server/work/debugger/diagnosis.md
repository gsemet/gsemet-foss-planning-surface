# CR-618: the two FAILs of the long gate at 322f6b5 (Windows)

| FAIL | whose | kind |
| --- | --- | --- |
| `seatless_griller ran to the end` | the change's | certain, every run |
| `A's watcher, its batch paused, ends on the board's line, ...` | the base's | timing race of the check |

Excerpts: `../../evidence/long-gate-322f6b5.txt`.

## Reproduction

`<py>` is `<worktree>/.venv/Scripts/python.exe -B`, `<probe>` is `work/debugger/probe.py`.

    <py> <probe> <worktree> cases                                       # instant
    <py> <probe> <worktree> unit <out> seatless_griller                 # 0.5 s, the gate's line
    <py> <probe> <worktree> unit <out> --register restart_board seatless_griller one_board   # 62 s, 20/20
    <py> <probe> <worktree> net                                         # instant; same on the base worktree

## 1. `seatless_griller`: not registered (the change's)

Cause: `scenario/run_scenario.py` defines `seatless_griller` (line 3267) and lists it in
`UNITS["surface-board"]` (line 131), but `CASES` (line 13491 on) has no entry for it. `run_unit`
does `CASES[name](w)`: `KeyError: 'seatless_griller'` (0.0 s, 0 commands in the gate's timing table).

It does not fail only inside the unit: the case has never run through the harness. The "8 checks
pass alone" of `work/coder/r1.md` and `r2.md` was the function called directly ("inline on its own
`World`"), which bypasses `CASES`. `--unit surface-board` fails the same way every time.

Place to fix: add `"seatless_griller": seatless_griller,` to `CASES`, after `"restart_board"`
(line 13532). With that entry added in the probe's memory only, `restart_board`,
`seatless_griller`, `one_board` pass 20/20. Not run after `remote_board` and `forge_hub`; the case
builds its own `SurfaceWorld`. The unit is already over its budget (896 s > 780 s, a warning only)
and the case adds about a minute.

## 2. "A's watcher, its batch paused, ends on the board's line" (on the base too)

Cause: the watcher's net (`hub/watch_net.py`). The watcher starts (line 2843), then the scenario
records CR-102, CR-103, CR-105 with three CLI processes (lines 2845-2846). At a wake at least 3 s
after the watcher's start, with the hub's last read stale (3 cycles of 1 s), `Net.ask` holds one
`watch: forge check:` line per PR merged and not yet recorded; `Net.take` does not check the record
again, so they are told with the end block, after the board write. The check wants exactly 2 lines
(2859-2860) and got 5: the 2 expected and 3 forge checks. Here the check fell before the first
`order merged`. The hub's read time at that moment is not logged (inferred from `Net.due`).

Not the change's:
- `watch_net.py`, `hub/lines.py`, `hub/times.py` and this check are unchanged from the base
  (08eb53e4, CR-610). The change refactors `watch.py`, but `poll`'s order of looks is the same.
- `<probe> net` tells the same 3 lines with the base's code as with the head's.
- CR-604's gate at 055f277, whose diff is one pytest file, failed this label the same way (2 forge
  check lines): `3-done/604-.../evidence/long-gate-flakes.txt`. CR-608's gate passed it.

The probe shows what happens inside the window, not the load that opens it. A rerun can pass.
Place to fix (not this CR's need): drop the `watch: forge check:` lines in the check before the
count, or have `Net.take` drop lines of CRs the record now holds ended. No item is filed for it that
a search of 1-inbox, 2-backlog and 3-ready found.
