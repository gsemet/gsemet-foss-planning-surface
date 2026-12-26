# CR-695 long gate red at cecd606: diagnosis
Cause: two fixed waits passed on a loaded machine (20 s board start, 30 s batch lock). Not CR-695.
Proof: both units green alone at the same head (179/179, 413/413); no diff in the failing paths.
Not proved: "origin/main" (not run there); "Lock holder" (why it held over 30 s); "Load then" (not sampled).
Fix in CR-695: none. Run the long gate again on a quieter machine.

## Reproduction
`just scenario --unit gates --unit surface-board` in the worktree, exit 0 at cecd606.
Log: `head-units.log`. Red run: `red-run/` and `../gates/20261226-185110.log`.
Proof to publish: `../../evidence/long-gate-reds-rerun.md`.
The red did not reproduce; it needs the load.

## surface-board: 7 checks, one root
Root: `watch: a chantier board 0.19.0 (PID 58116) holds this surface at ... and does not answer`.

- The watcher spawns a board and gives it 20 s (`forge/watch_seat.py:33` `START_S`,
  `forge/watch_confirm.py:39-53`). It says "does not answer" only when `board.json` already names
  a live board that fails the probe at the deadline.
- The board writes that entry (`board/command.py:369`) before it serves: it then starts the forge
  reader and the planning sync (`command.py:188-208`), and only then runs the server.
- The same PID 58116 served later in the same unit (`status`: `server: running, PID 58116`).
  So it was slow to start, not dead.
- The other 6 follow: the watcher ended, so there is no PID (`board_pid` None, `argv` []), no
  `forge saw merged` line, an empty journal (`scenario/run_scenario.py:2752-2804`).

## gates: 1 check
`out` is empty, `err` is `error: batch batch-03 is locked for over 30 s`
(`core/files.py:27`, `core/batch.py:108-113`). `cancel` succeeded (`stopped 1: pg6932`).

- `cancel` holds the changes lock and the batch lock while it stops processes and saves
  (`commands/release.py:159-184`). The killed gate then needs the batch lock to record its end
  (`commands/gate.py:126` or `:171`) and gives up after 30 s.

### Lock holder
What `cancel` spent over 30 s on is not measured. Its process scan (`procs.find`) took 0.1 s when
timed now, so it is not slow by itself.

## origin/main
Not run there. `git diff --quiet origin/main HEAD` exits 0 over `scenario/` and the CLI's
`commands/`, `core/`, `board/`, `forge/`, `procs.py`: the failing code is origin/main's.
No earlier gate log under the planning folder's `changes/` holds either FAIL line.

## Load then
The red run: 9 of 10 units over budget, gates 2.6 times its time alone. CPU was not sampled then.
At 19:30, after it: CPU 100 %, 1.8 GB free of 31 GB, pytest runs of two other projects.
The rerun's surface-board still ran over budget (1168 s for 780 s) (one sample during it: 63 % CPU): a warning only.

## Beyond this CR (follow-up, not a CR-695 change)
Under load these waits are real behaviour, not only test noise: a watcher ends although its board
comes up, and a stopped gate records nothing.
