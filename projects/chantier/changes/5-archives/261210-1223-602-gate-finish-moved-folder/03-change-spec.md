# gate ends cleanly when a cancel moves the CR folder under its last note

Short name: gate-finish.

## Goal

A `cancel` that moves a CR's folder (to `6-trash/`) while that CR's long gate is running must
never make `chantier gate` crash. The gate ends with its usual lines and exit code, and the
moved log just lacks the lines the gate could not write. The request as filed, with no change
of scope (gate-finish-Q1, "Oui, batch-35").

## What happened

In CR-554 (batch-33), the local Windows long gate went red once, at 175/176. The failing check
was `scenario/run_scenario.py`, section 18 `cancel_during_gate`: "a cancel stops the suite and
moves the CR while its gate runs; the gate ends cleanly". The trace was a `FileNotFoundError` in
`commands/gate.py:_finish`. A rerun at the same head passed, and CI's ubuntu scenario was green.
The CR's `STATUS.json` and `pr-body.md` in its archive record this.

The cause is a check-then-act race in
`skills/chantier/scripts/cli/src/chantier/commands/gate.py`:

- `_finish` checks `g.log.exists()` and then calls `g.note(...)` (`open(self.log, "a")`). The
  `cancel` stops the suite, so `p.wait()` returns, and the cancel then moves the folder. If that
  move lands between the check and the `open`, the `open` raises `FileNotFoundError` because the
  log's parent folder is gone.
- The same `_finish` checks `g.log.exists()` again and then calls `g.log.read_text(...)` for the
  last 8 lines of a failed or moved run. That read is open to the same race. On the cancel path
  the run is a failure, so this read always happens.
- `_finish_stopped` has the same `if g.log.exists(): g.note(...)` pattern.

## What changes

All in `skills/chantier/scripts/cli/src/chantier/commands/gate.py`:

1. **`_Gate.note`** treats a log that is gone as a write that cannot be made. It opens the log
   and writes as it does now, and it catches `FileNotFoundError` only, which means the CR's
   folder was moved, and then writes nothing. No other error is swallowed: a
   `PermissionError` or any other `OSError` still raises as it does today.
2. **`_finish`** and **`_finish_stopped`** call `g.note(...)` directly, with no `g.log.exists()`
   check first. Their comment about `cancel` moving the CR's folder stays, moved onto `note`.
3. **The log tail in `_finish`** (the last 8 lines printed after a failed or moved run) is read
   in a `try` that turns a `FileNotFoundError` into an empty tail. The `if g.log.exists()` check
   goes. The read still uses `encoding="utf-8", errors="replace"`.
4. Nothing else changes. Each of these keeps its current text and order: the result lines
   (`pass …`, `FAIL … (exit n) at …`, `head moved …`, `STOPPED …`), the `log <path>` line (still
   the path where the run started), the `off chain:` lines, the exit codes (`0`, and
   `EXIT_EXTERNAL` for a failed, moved or stopped run), and the `gate` events that
   `_log_results` and `_finish_stopped` record in the batch.

The other writes to the log are out of scope: the first note at `gate` start, the `off chain:`
notes, `_spawn`'s `$ <cmd>` line, and `LongGateLock._wait_note`. The first two run before any
command starts. `_spawn` runs only after the previous command exited 0, and a `cancel` kills
the suite, so its command ends non-zero and no further command starts. The request names
`_finish` only. Item 1 makes the off-chain notes tolerant anyway, because they go through
`note`.

## Out of scope

- Telling where the log moved to (the `log` line keeps the path where the run started).
- `_spawn`'s and `LongGateLock`'s own `open(..., "a")` of the log.
- Any change to `cancel`, to how it stops the suite, or to the order in which it moves the
  folder.
- Any change to the scenario's section 18, which already checks this behaviour end to end.

## Evidence

1. **A deterministic unit test** in `skills/chantier/scripts/cli/tests/`, added to
   `test_gate_refusals.py` or a new `test_gate_moved_folder.py`. It uses the `gated` fixture
   pattern of `test_gate_refusals.py`, which runs `gate` in-process with a named long gate from
   `chantier.yaml`. The gate's command renames the log's folder (the CR's `work/gates/`) and
   exits non-zero. From the gate's side this is the same as a cancel moving the whole CR folder:
   the log's parent is gone. The batch record stays readable, so the events can still be
   checked. The test monkeypatches `Path.exists` to return `True`
   for the log path so the move falls exactly between the old check and the write, which is
   the race CR-554 hit. It then asserts:
   - `chantier("gate", <cr>, <name>)` returns `EXIT_EXTERNAL` with no exception, and its output
     starts with `FAIL` and holds a `log ` line;
   - the batch's events hold the run's `gate` event with `result: fail`.

   The same test, or a parametrized case, runs the stopped path (`_finish_stopped`) and expects
   the `STOPPED` line. The test fails on `main` today (the `FileNotFoundError` raises out of
   `gate`) and passes with the change. It keeps `just test` within its time budget, with no
   sleep and no subprocess beyond the gate's own command.
2. **The scenario's section 18** (`cancel_during_gate`, "the gate ends cleanly") stays green on
   the long gate, the pipeline's `just scenario (ubuntu-latest)` and the local Windows
   `chantier gate <cr> scenario` that AGENTS.md requires before the PR is called ready to merge.
3. `just check-changed <base>` (worker) and the PR's `check` jobs on the three systems.

## Decisions from the grill

- gate-finish-Q1: grilled enough, "Oui, batch-35". This is the request as filed, with no
  choice left to the user: `_finish` tolerates the moved folder. No spec critic (a small defect
  fix that tests prove). Destination: the running batch, batch-35.

## Questions for the Chief of Staff

None.
