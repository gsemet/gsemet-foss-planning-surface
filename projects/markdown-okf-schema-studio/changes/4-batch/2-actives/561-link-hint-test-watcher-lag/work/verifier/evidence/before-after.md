# CR-561 before and after

No visual change (only a test file changes): the pairs are run logs, not screenshots.

- Before: base `a6209bf6e2146d45b8daed26e8e675bc4f69f1c7` (origin/main).
- After: head `2b2fa2a167138882a42a11453e2c9b91c5615d2b`.
- Machine: Windows 11, Node v24.22.2, one detached worktree (removed after the runs), `just dev` first.
- Each run: `just compile`, then `STUDIO_REAL_INPUT_SCENARIO=qa210-replays npm run test:integration -- --trusted-only`,
  one app window at a time. Logs have the user name replaced by `<user>`.

## The patch

`../../coder/proof.patch`: a 3 s `setTimeout` on the stem watcher's invalidation
(`src/session/hostEvents.ts`) and a priming block before the target is written (wait 5 s, open the
preview, wait for the `related` row, close). At the base it applies as is. At the head,
`git apply --3way` conflicts with the new comment above the write: both sides kept, the temporary
block above the comment.

## Pairs

| Log | Tree | Patch | Result | Shows |
| --- | --- | --- | --- | --- |
| `a-base-delay-priming.log` | base | delay + priming | failed, exit 1 | before: the replay times out on "the table to resolve the related target" |
| `b-head-delay-priming.log` | head | delay + priming | passed, exit 0 (81523 ms) | after: the same lag no longer fails it |
| `b2-head-delay-priming-traced.log`, `b2-refresh-trace.log` | head | delay + priming + temporary trace in the wait | passed, exit 0 | the link was unresolved, 3 refreshes, resolved at 3384 ms |
| `c-head-no-patch.log` | head | none | passed, exit 0 | the replay passes unpatched |
| `d-base-priming-no-delay.log` | base | priming only | passed, exit 0 | control: the delay alone causes run a's failure |
| `e-base-delay-simple-priming.log` | base | delay + open, first render, close | passed, exit 0 | the simpler priming does not reproduce the failure |

`requirements-update-head.log`: `just requirements-update` at the head, no file changed.
