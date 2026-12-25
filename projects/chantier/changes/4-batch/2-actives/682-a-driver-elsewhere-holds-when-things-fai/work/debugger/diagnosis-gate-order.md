# CR-682: long gate red at 90b9cb4, check E2 of the gates unit (slot arrival order)
Cause: a timing race in the scenario, present on the base 819fd0a; CR-682 does not cause it.
The check reads the order of the `gate` events, not of the slots. A gate records after it has freed
its slot, outside the lock: the next waiter, whose suite ends at once, can record first.
Fix place: `scenario/run_scenario.py`, `gate_parallel`, the E2 block (~7421-7455).
Not proved: "The failed run itself".

## Reproduction (about 35 s each, no worktree file changed)
`uv run --no-sync --project <head worktree> python <this folder>/repro_gate_order.py <checkout> [--delay] [--fixed]`
It runs only the E2 block. `--delay` holds the earlier waiter 6 s between freeing its slot and
recording. Output: `evidence/debugger-gate-order-race.txt`.

| checkout | options | slot order | event order (expected 102, 103, 104, 101) |
| --- | --- | --- | --- |
| base 819fd0a | `--delay` | 103, 104 | 102, 104, 103, 101: FAIL, the failed run's shape |
| head 90b9cb4 | `--delay` | 103, 104 | 102, 104, 103, 101: FAIL |
| base 819fd0a | none | 103, 104 | as expected; the two records 10 ms from inverting |
| head 90b9cb4 | none | 103, 104 | as expected |
| head 90b9cb4 | `--delay --fixed` | 103, 104 | as expected |

## Evidence in the code (diff against the base)
- `commands/gate.py` `gate`: `log_results` runs in `_finish`, after `with LongGateLock` has exited.
  Same on the base. Between the two: `git rev-parse HEAD`, a log line, the batch lock.
- `commands/gate_lock.py`: a waiter looks once a second; the diff adds a `waiting()` callback (a no-op
  here) before that sleep and `parents=True` on the queue's `mkdir`. Order of taking: unchanged.
- `gate_queue.py` (the queue's order), `procs.py`, `core/batch.py`, `lifecycle/`: no diff.
- `gate_slots.py`: types only (`Gates`, `Folder`). `gate_run.run_commands`: the base's loop, moved.
- `log_results` now calls `was_recorded` inside the batch lock: it cannot let a later gate pass.
- C1 holds for this check: the slots are taken in the same order.

## The failed run itself
Its scratch world is removed, so its slot order was not seen; only the event order is (`CR-103,
CR-105, CR-104, CR-102`). CR-104's log shows one waiting line and no `queued ahead:`, which fits
CR-104 taking the slot first and recording late. That it was so is inferred, not observed. Machine
load as the reason for the slowness is not measured.

## Proposed fix (not applied; tried through the repro's `--fixed`)
In the E2 block, hold the two waiters' suites (`hold=True` for `a3` and `a4`) and release them one
by one: after `release("a2")`, wait for `suite_pid("a3")`, check that `par_a4.pid` does not exist
(this is the slot's arrival order, add it to the check), `release("a3")`, `wait3.communicate()`,
`release("a4")`, `wait4.communicate()`, then `a1` as now.

The same shape (two waiters that end at once, compared by event order) is at E5 (~7421,
`order == [one, three, two]`) and in the queue case (~7259, `order == [one, two, one]`): exposed the
same way by reading the code, not reproduced.
