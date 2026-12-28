# The long gate's two red units, run again at the same head

Head `cecd6062dcad228b5d7c7c091e7f59c6658d66ab`, Windows, 2026-12-26.

Command: `just scenario --unit gates --unit surface-board` (exit 0).

| unit | red gate run (10 units) | rerun (these 2 units) | budget |
| --- | --- | --- | --- |
| gates | 178/179, 1466.5 s | 179/179, 565.9 s | 610 s |
| surface-board | 406/413, 1707.7 s | 413/413, 1168.0 s | 780 s |

Red in the gate run, green in the rerun:

- `gates`: "a cancel stops the suite and moves the CR while its gate runs", with
  `error: batch batch-03 is locked for over 30 s`.
- `surface-board`: "with no board, A's watcher ... starts one", with "a chantier board (PID ...)
  holds this surface ... and does not answer", then six checks that depend on it.

`git diff origin/main HEAD` is empty for `scenario/` and for the CLI's `commands/`, `core/`,
`board/`, `forge/` and `procs.py`: the CR changes the web client, its tests and one doc only.
