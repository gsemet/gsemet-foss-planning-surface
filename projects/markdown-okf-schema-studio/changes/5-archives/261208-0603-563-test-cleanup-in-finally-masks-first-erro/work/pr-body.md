## Summary

Some tests that drive a real VS Code window clean up after themselves by clicking and waiting on
the preview (put edit mode back, close an editor). After a failed test, that cleanup could time out
on the broken state, and its timeout replaced the real failure in the report. The test's own error
is now the one reported.

## Deliverables

A small helper, `withCleanup`, replaces `try`/`finally` where the cleanup can fail:

```ts
await withCleanup(
  async () => { /* the test body */ },
  async () => { await setWidthMode(page, "margin"); },
  "set the width mode back to Margin",
);
```

| Body | Cleanup | Reported |
|---|---|---|
| passes | passes | nothing, the body's value is returned |
| passes | fails | the cleanup's error, so the test fails |
| fails | passes | the body's error, unchanged |
| fails | fails | the body's error, unchanged; the cleanup's error on one log line |

## Changes

- `test/shared/finallyCleanup.ts`: the helper, with its unit test
  `test/build/finallyCleanup.test.ts`.
- Real-window tests rewritten through it: the radio choice test, the wide table Tab scenario and
  the toolbar unroll replay.
- The restricted-workspace acceptance test and the manual performance probe ignored a failed
  cleanup at the end of a scenario, even after a passing one. These cleanups now use the helper, so
  such a failure fails the run.
- `CONTRIBUTING.md`: new and changed real-window tests use this form.

## Impacts

No visual change: only tests and the contributor documentation change, nothing under `src/`.

Developers will notice two things: a failing test reports its own assertion, and a cleanup that
fails after a passing test now fails the restricted-workspace test and the manual probe.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1

## Known gaps

- Other `finally` blocks of the real-window tests are not rewritten yet, including some that click
  or wait on the preview. In the radio choice test, the `finally` that closes the preview and the
  editor stays too: its commands can still replace the first error.
- No real-window test was made to fail on purpose: the unit test shows the behaviour, including a
  plain `try`/`finally` that hides the first error.
- The performance probe runs only by hand, so CI does not exercise its rewritten cleanup.

## Autonomous decisions

- The cleanup runs after a failure too (rather than being skipped), so saved preferences are still
  put back.
- A cleanup that fails after a passing test fails the test.
- The unit test is taken as enough proof of the behaviour; no real-window run with a deliberately
  failing assertion was made.
- This change covers the places known to hide an error and the two that ignored one; the other
  `finally` blocks are left for a later change.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test/build/finallyCleanup.test.ts`
      imports the new helper
- [x] Requirements: No behaviour change
- [x] Changelog: No user-facing change
This change was then stacked on another test change that edits the same toolbar replay. One
conflict was resolved there, so the head is now 250aae9.

- [x] Local gates: `just check` passed at 250aae9 on Windows, all 15 steps
- [x] Review: the conflict resolution approved at 250aae9
- [x] Pull request checks green at 250aae9, after one re-run of a failure this change did not
      cause (a page load timeout in the viewer graph tests)
- [x] Toolbar replay, the one file the conflict touched: passed in a real VS Code window at
      250aae9 on Windows
- [x] Full run with the real VS Code window jobs: passed before the stacking (at f2884bf), not
      repeated at 250aae9; the other files of this change are unchanged since. It passed after one
      re-run of failures this change did not cause: the same viewer graph timeout, and a
      restricted-workspace acceptance step that can read the file before the save has finished (it
      already failed the same way without this change)
- [ ] `just preflight` was not run locally at 250aae9; its static and security stages passed in the
      pull request checks

🤖 Generated with [Claude Code](https://claude.com/claude-code)
