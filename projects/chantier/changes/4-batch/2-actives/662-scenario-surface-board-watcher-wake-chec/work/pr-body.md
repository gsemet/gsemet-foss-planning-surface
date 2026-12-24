## Summary

On a loaded machine the `surface-board` unit of `just scenario` fails checks on what a watcher prints when it wakes, with nothing wrong in the change under test. Each failure costs a long rerun. A slow `gh` process makes the forge reader's last read look stale, so the watcher's fallback check asks for another read and prints extra lines between the expected ones. These checks now wait for the event they need instead of depending on how fast the machine is.

## Deliverables

- The test-only variable `CHANTIER_FORGE_TEST_TIMES` takes an optional fourth field: the age past which a forge read is stale. Without it nothing changes.
- The watchers of the `surface-board` unit run with a 600 s stale bound, so a slow read brings no extra `watch: forge check` line.
- The two-merges step uses the shipped 20 s quiet and waits for each merge's journal line.
- The end of a watcher is read to the end of its output, and a watcher's start line, journal lines and end are waited for up to 120 s.
- No `check(...)` label or expected value changed.

## Blast radius

The change is in the scenario, its tests and a test-only variable of the forge reader; a user's watcher behaves as before. A plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- The watcher-wake checks wait on the event with a long timeout, and no check is weakened or removed: taken as the default, since the change was not discussed beforehand.
- The CLI's test-only variable is extended, rather than dropping the extra lines before the comparison: a longer wait alone does not remove them, and filtering them would weaken the checks.

## Known gaps

- The failure of the paused-batch check ("A's watcher, its batch paused, ends on the board's line, with the restart of its batch") was not reproduced: under a slow forge it passed without the change too. Its cause stays probable, not proved.
- **UNVERIFIED:** the whole `just scenario` on Windows with `surface-board` green. The local run at `7beae20` failed on a machine at 99% CPU: seven of its nine units, `surface-board` included, were stopped at their time limit with no check reported. The `surface-board` unit alone passed 413 of 413 checks at `7beae20` with a slowed forge.
- A process that exits without printing a line is now waited for 120 s instead of 20 s, for example a board whose port is taken before the scenario retries.

<details>
<summary>Details</summary>

## Changes

- `forge/times.py` holds the stale bound in one function, used by both `forge/lines.py` and `forge/watch_net.py`.
- `scenario/run_scenario.py`: the stale bound, the two-merges step, one shared end-of-watcher helper, longer event waits.
- `tests/test_watch_foreman.py`: cases for the fourth field in the net's parametrized test.
- `scenario/README.md`: one line on the long stale bound.

## Evidence

On Windows, with a 5 s delay added to the fake forge's answer, `just scenario --unit surface-board` passed 399 of 413 checks without the change (`312e962`) and 413 of 413 with it (`7beae20`). Without it, the two-merges check and the wake on the board's line fail with `watch: forge check` lines.

## Impacts

The `surface-board` unit takes about 16 s more because the two-merges step waits longer. Users see no difference.

## Test plan

- [x] New or changed tests (they fail on the previous code): four cases of the watcher net test fail with the previous forge sources and pass with the change
- [ ] Local gates: `just check-changed origin/main` passed (3703 passed, 21 skipped) on the change before its commit, on base `1c95153`; at `7beae20` the local `just scenario` failed (see Known gaps)
- [x] Evidence: before at `312e962`, after at `7beae20`
- [x] Review: approved at `7beae20` (carried from `1c95153`)
- [x] Verified at `7beae20`
- [x] CI green at `7beae20`

</details>

## Internal references

CR-662 of batch-37.

## After the stack restack

Head `1d1443c`: the stack was rebased on CR-673 (#720) without conflicts, so the review and Verifier verdicts carry to this head. The SHAs above are older ones.
