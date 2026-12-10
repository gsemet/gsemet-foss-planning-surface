# CR-611: red long gate at 8aab445, `gates (github)` E2 (176/177)

## Verdict

A timing race in the scenario's check, older than this stack. Not caused by CR-611, nor by the
branches below it. Load only makes it more likely. The long gate's slot order was not shown to be
wrong.

## Cause

- `scenario/run_scenario.py:6998-7004` takes "the waiters took a slot in arrival order" from the
  order of the `gate` events: `order == [two, three, four, one]`.
- A gate records its `gate` event after it has released its slot: `commands/gate.py:339-348`
  leaves `LongGateLock`, then `_finish` runs `git rev-parse`, writes the log and `_log_results`
  takes the batch's write lock.
- The third gate's suite ends at once. The fourth polls the slot every 1 s (`gate_lock.py:140`).
  When its poll falls just after the third's release, it takes the slot, runs and records before
  the third has recorded. Events: `[two, four, three, one]`.
- The red run shows exactly that: `['CR-103', 'CR-105', 'CR-104', 'CR-102']` (two, four, three,
  one), and the third's log has no `queued ahead`, so the third was ahead in the queue.
- Not this stack: `git diff main..8aab445` touches no `gate.py`, `gate_lock.py`, `gate_queue.py`,
  `gate_slots.py`, `gate_run.py`, and nothing in `gate_parallel`. The check dates from 6102fb8d
  (2026-11-14).

## Reproduction

`probe_e2.py` (beside this file) runs `gate_parallel` alone. Its argument delays only the third
gate between releasing its slot and recording its event.

    uv run --no-sync --project <worktree> python <this folder>/probe_e2.py <worktree> 0
    uv run --no-sync --project <worktree> python <this folder>/probe_e2.py <worktree> 3

- delay 0: 23/23 pass; the fourth's suite started 0.21 s after the third's.
- delay 3: 22/23, the same E2 check fails with two, four, three, one, while the suite start times
  still show the third took the slot first (+0.30 s). Excerpt: `evidence/e2-gate-order-race.txt`.

The natural margin is therefore a few tenths of a second. How often it flips unaided was not
measured. The whole scenario, the `gates` unit and the fast gate were not run.

## Place to fix (`scenario/run_scenario.py` only)

- Have `slow_par.py` (line 6887) append its name to a starts file when it starts: it then holds
  its slot. Judge the waiters' order from that file (`a3` before `a4`).
- From the events, keep only what is certain: `order[-1] == one` (released after the others ended)
  and the four CRs present. `two` first is open to the same race.
- E5 (line 6967, `order == [one, three, two]`) has the same pattern; read, not reproduced.

A rerun of the long gate at 8aab445 can pass with no change.
