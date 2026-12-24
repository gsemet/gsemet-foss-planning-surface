# CR-678: local long gate red at 42386ad
- `live --once` (ws and http), surface-board: the CR's. `STATE_W` 7 to 8 pads `working`; the scenario wants one space. Not in base. Not load. Fix `scenario/run_scenario.py:4816`.
- `gates` E2: in base too. A race: a gate records its event after it frees its slot. Load can only trigger it. Not the CR's.
- not proved, "gates E2": that the red run hit this race (its workspace is gone; same event shape reproduced with an injected delay).

## Reproduce
`<py>` is `<worktree>/.venv/Scripts/python.exe -B`; scripts in this folder; output in `evidence/long-gate-42386ad-repro.txt`.

    <py> live_state_column.py <worktree>
    <py> gate_order.py <worktree>                      # the one case: passes, about 2 min
    <py> gate_order.py <worktree> --delay-record 5     # fails like the gate

For the base: a `git archive` of the whole base branch into a fresh temporary folder, in place of `<worktree>` (removed after).

## `live --once`
- `clients/tui/boxes.py:21`: `STATE_W = 8` (base: 7). Width 8 is needed: a handed-over row's State word is `handover` (`boxes.py:106`; the second argument, `waits`, is only its colour). So keep the width.
- The row is now `working  CR-101` (two spaces). `run_scenario.py` `live_once` tests `c[-2].strip().startswith(f"working {working} ")`, unchanged by the CR.
- The screen in `surface-board-github.out` has the CR in Tasks and `working 1`: the product is right, the check is stale.
- Rendering the real `boxes.tasks`: width 8 fails the predicate, width 7 passes.

Fix: at line 4816, compare words, e.g. `c[-2].split()[:2] == ["working", working]` (not run); line 4815's comment shows one space. Then `just scenario --unit surface-board`.

## `gates` E2
- Failed order: CR-103, 105, 104, 102; expected 103, 104, 105, 102: only the two waiters swapped.
- `commands/gate.py` `gate`: the `with LongGateLock(...)` block ends (slot freed), then `_finish` runs `git rev-parse` and writes the `gate` event (`_log_results`). The next waiter takes the slot, runs a suite that ends at once (`hold=False`) and can record first.
- The check reads the event order as the slot order.
- With the first waiter's record delayed 5 s: slots taken in arrival order, events swapped, same red check, at the head and on the base. With no delay, at the head: 23/23.
- The CR's diff of `gate.py` only adds `handover.refuse` before the run; `gate_lock.py` and `gate_parallel` are unchanged.

Fix (outside this CR's scope, the steering session's call): in `gate_parallel`, hold `a3` and `a4` too and release them in turn, waiting for `a3`'s process to end before releasing `a4`. E5 just above has the same shape (`hold=False` waiters, event order) and can flake the same way (not reproduced).

## Over budget
`stack` 877/750 s and `surface-board` 812/780 s are `WARN` lines, not failures. Machine load was not measured.
