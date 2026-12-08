# CR-563 restack onto CR-562

Old head f2884bf1 on 0577cefc (origin/main); new base dc5db8ee (CR-562 branch); new head
250aae9d60fb4bc4ba01a037979eec66deecabf7. Not pushed.

Commits: 3a507724 -> e4d3acd9 (one conflict), f2884bf1 -> 250aae9d (no conflict, `range-diff` "=").

## Hunks

`test/integration/realInput/qa210Replays.ts`, commit 3a507724, one conflicted hunk: end of the inner
block of `scenarioToolbarExpandKeepsFirstLinesClear` (c7-1).

- Base side (CR-562): replaces the `assert.ok(... besideToolbar)` check with a comment and a `waitFor`
  on `firstLineBeside` or `floatNarrows`, and still closes the block with `} finally {`.
- Commit side (CR-563): keeps the old `assert.ok(... besideToolbar)` and closes the block with
  `}, async () => {` (the cleanup argument of `withCleanup`).
- Choice: CR-562's comment and `waitFor`, followed by CR-563's `}, async () => {`. The old assertion
  is not restored: CR-563 never changed it, and `besideToolbar` no longer exists on the base.

The file's other changes of both sides merged without conflict (CR-562's measured `floor` sits inside
CR-563's inner `withCleanup` body). The file starts without a BOM, as before.

## Fast gate

Command: `just --justfile <worktree>/justfile --working-directory <worktree> check`, at 250aae9d.
Result: `check: passed`, all 15 steps passed (total 408.1 s); the worktree was clean afterwards.

Not run: the real VS Code window tests (c7-1 runs only there) and `just preflight`.
