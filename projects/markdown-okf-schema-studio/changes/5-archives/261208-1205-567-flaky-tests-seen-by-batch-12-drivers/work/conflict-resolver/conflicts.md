# CR-567 rebase on origin/main (afff576)

Head before: 8c504afc. Head after: cd60faf41326be82415f828a3fdbc3766e0a2631 (one commit, message
unchanged). Worktree clean. Nothing pushed.

## Conflicted file

`test/integration/acceptance/trust-security.restricted.acceptance.ts`, in
`editsInAnUntrustedWorkspace`. The other four files of the commit merged on their own. No BOM
before or after.

Main (df47aece) replaced the `try`/`finally` of this path with `withCleanup(body, cleanup, label)`.
The CR added event recording, listener disposal and a failure message around the same block.

- Hunk 1 (opening of the block). HEAD: `await withCleanup(async () => {`. CR: `sequence`,
  `ofDocument`, `listeners`, then `try {`. Choice: the CR's declarations first, then main's
  `withCleanup`, then the CR's `try` as the first statement of the body.
- Between the hunks (CR's lines, no conflict): the body (save key, disk-aware wait, sequence
  entries) is unchanged apart from one more level of indentation.
- Hunk 2 (end of the block). HEAD: cleanup `setEditMode(page, false)`, label "leave edit mode".
  CR: `catch` that adds the recorded sequence to the error, `finally` that disposes the listeners
  and leaves edit mode, swallowing its error. Choice: the CR's `catch` stays inside the body, so
  `withCleanup` throws that error (sequence and `cause`) unchanged; the cleanup disposes the
  listeners, then calls `setEditMode(page, false)`; the CR's `finally` and its `.catch` are gone.

Behaviour that changes against the approved CR commit, and follows main's rule: when the path
passes and leaving edit mode fails, the test now fails (before: logged only). When the path fails,
its own error is still the one reported.

The brief places the cleanup rule in `.agents/guidelines/ci.guidelines.md`; the text of the rule
that main's commits show is in `CONTRIBUTING.md` (paragraph "In the real-window tests, a
cleanup ..."). The resolution follows that text.

## Not run

The resolved file is a real-window acceptance test: it was compiled by `just check`, not run in
VS Code. The heavy run 47971195581 and the preflight, review and verdict recorded at 8c504af do not
cover this head. `work/pr-body.md` still names 8c504af (CI section); not edited here.

## Fast gate

`just --justfile <worktree>/justfile --working-directory <worktree> check` at cd60faf4: FAILED
(exit 1), step `unit` only (6055 tests, 6049 pass, 3 fail, 3 skipped); log
`out/reports/check/unit.log` in the worktree. Failing lines:

```
✖ CR-550: a launch whose root process is gone on two polls is lost at once and names its last step (20061.1104ms)
  AssertionError: The input did not match /LAUNCH LOST: reload-suite: the VS Code process 4242 exited/u. Input: ''
✖ CR-550: a root process missing on one poll only is not lost, and a deadline names the step (20487.045ms)
  AssertionError: The input did not match /LAUNCH TIMEOUT: reload-suite.*last campaign step: reloading the window/u. Input: ''
✖ an abort stops the render at once, and the next render gets a fresh worker (2863.7286ms)
  AssertionError: the aborted render settled after 52.84929999999986 ms
error: recipe `unit` failed on line 167 with exit code 1
```

Then, the two files of those tests alone,
`fnm exec -- node scripts/node-test.mjs unit out/test/build/integrationRunEnd.test.js out/test/node-services/renderWorker.test.js`:
18 tests, 18 pass, 0 fail. The CR changes neither file nor what they test; load from the parallel
steps is the likely cause (inference, not shown). The whole `just check` was not run a second time.
