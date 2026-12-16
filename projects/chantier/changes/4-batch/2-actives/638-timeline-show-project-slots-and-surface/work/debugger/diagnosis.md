# Diagnosis: tests/test_surface_slots.py red on PR 674 (and not CR-638's)

Reproduce (worktree, fails now, 1 of the tests stops at once with -x):
  uv run --no-sync python -m pytest skills/chantier/scripts/cli/tests/test_surface_slots.py -q -p no:cacheprovider -l
Failing: `file` refuses `the planning sync is not running`, so `out` is empty and `out[0]` raises IndexError.

Cause: a wall-clock date in CR-642's test, not CR-638's diff.
- test_surface_slots.py has `NOW = "2026-12-16T10:00:00Z"` and an autouse `_clock` fixture that fixes the clock to it.
- conftest `live_writer` (used by the `surface` fixture) records the test process as plansync with `started: clock.now()` = NOW.
- `state.live_entry` -> `procs.alive_since(pid, started)` needs process create_time <= started + margin.
- A test process started after 10:00Z on 2026-12-16 is "created after the file": not the recorded process, so no live plansync, the write is refused.
- Evidence/debugger-alive-since.txt: process created 10:36Z, fixed NOW 10:00Z -> alive_since False.
- Timing fits: CR-642's PR 667 CI ran 08:58Z (green); PR 674's CI ran from 10:11Z (red); my local run at 10:36Z is red too.
- CR-638's diff touches only web client, web tests and docs (13 files, none in the CLI, conftest or this test); the earlier "reproduced on CR-642's head" was right: it is time-dependent, so CR-642's head fails any run after 10:00Z today.

Place to fix (CR-642's file, tests/test_surface_slots.py): make NOW a time before any real process start, e.g. a fixed past date ("2026-12-16T00:00:00Z" is still fragile once... no: any past date is later than real now? No: alive_since needs create_time <= NOW, so NOW must be >= the real process start).
Correct fix: do not fix the clock earlier than the test process; either set NOW far in the future (e.g. 2030-01-01T10:00:00Z) so create_time <= NOW always holds, or build the live_writer record with the real time (call live_writer before clock.fix, or fixture order). Check the reservations' `until` values still sit after NOW.
Not fixable in CR-638: the file belongs to CR-642; the proof above is the "say so with the proof" the Driver asked for.
