# The local long gate's red at a890604

`just scenario` failed 3 of 413 `surface-board (github)` checks. Cause: a flake under load, not this change.

- One root: the first watcher gave up on the board it had just started, which did not answer its link within the fixed 20 s. The board was alive. The 3 failed checks follow from that watcher's end.
- This change is one test file under the CLI's `tests/`, which the scenario does not run. The code the scenario runs is main's (dfb40f9f), where `just scenario (ubuntu-latest)` passed.
- The same section run alone at a890604: 72/72.
- The same section with that one answer held back: the same 3 checks fail (69/72).
- Not measured: why the answer took over 20 s. The gate's run was slow: 7 of 10 units over budget.
