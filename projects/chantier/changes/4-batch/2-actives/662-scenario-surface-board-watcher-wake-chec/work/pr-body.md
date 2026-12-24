## Summary

On a loaded machine the `surface-board` unit of `just scenario` fails checks on what a watcher prints when it wakes, with nothing wrong in the change under test. Each failure costs a long rerun. A slow `gh` process makes the forge reader's last read look stale, so the watcher's net asks for another read and prints extra lines between the expected ones. These checks now wait for the event they need instead of depending on how fast the machine is.

## Deliverables

- The test-only variable `CHANTIER_FORGE_TEST_TIMES` takes an optional fourth field: the age past which a forge read is stale. Without it nothing changes.
- The watchers of the `surface-board` unit run with a 600 s stale bound, so a slow read brings no extra net line.
- The two-merges step uses the shipped 20 s quiet and waits for each merge's journal line.
- The end of a watcher is read to the end of its output, and waits for things that must happen are bounded at 120 s.
- No `check(...)` label or expected value changed.

## Blast radius

The change is in the scenario, its tests and a test-only variable of the forge reader; a user's watcher behaves as before. A plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- The CLI's test-only variable is extended, rather than dropping the extra lines before the comparison: a longer wait alone does not remove them, and filtering them would weaken the checks.

## Known gaps

- **UNVERIFIED:** the slow-forge run, before and after the change.
- **UNVERIFIED:** the whole `just scenario` on Windows with `surface-board` green. The local run at `7beae20` failed on a machine at 99% CPU: seven of its nine units, `surface-board` included, were stopped at their time limit with no check reported. The `surface-board` unit alone passed 413 of 413 checks on the change before its rebase.
- A process that exits without printing a line is now waited for 120 s instead of 20 s, for example a board whose port is taken before the scenario retries.

<details>
<summary>Details</summary>

## Changes

- `forge/times.py` holds the stale bound in one function, used by both `forge/lines.py` and `forge/watch_net.py`.
- `scenario/run_scenario.py`: the stale bound, the two-merges step, one shared end-of-watcher helper, longer event waits.
- `tests/test_watch_foreman.py`: cases for the fourth field in the net's parametrized test.
- `scenario/README.md`: one line on the long stale bound.

## Impacts

The `surface-board` unit takes a few seconds more because the two-merges step waits longer. Users see no difference.

## Test plan

- [x] New or changed tests (they fail on the previous code): four cases of the watcher net test fail with the previous forge sources and pass with the change
- [ ] Local gates: `just check-changed origin/main` passed (3703 passed, 21 skipped) before the commit; at `7beae20` the local `just scenario` failed (see Known gaps)
- [ ] Evidence: before and after
- [x] Review: approved at `7beae20` (carried from `1c95153`)
- [ ] Verified
- [ ] CI green

</details>

## Internal references

CR-662 of batch-37.
