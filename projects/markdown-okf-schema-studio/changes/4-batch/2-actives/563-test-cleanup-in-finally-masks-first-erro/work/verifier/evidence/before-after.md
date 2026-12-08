# CR-563 before and after

No visual change (tests and CONTRIBUTING.md only), so no screenshot.

| Pair | Before (base 0577cefc) | After (head f2884bf1) | Reproduce |
|---|---|---|---|
| A scenario that fails on purpose, with a cleanup that times out | the plain `try`/`finally` shape of the base sites: the report names the cleanup's timeout | `withCleanup` as shipped: the report names the body's assertion, the timeout is one log line | `STUDIO_ROOT=<worktree> node --test ../failing-scenario.test.js` after `npm run compile` |

Output of both, in one run: `failing-scenario.txt`. The "before" is the base's `try`/`finally` shape written in
the probe, not a run of the base's files (they need a real VS Code window).

`mutant-plain-finally.txt`: the head's compiled unit test against a helper replaced by a plain
`try`/`finally` (3 of 7 tests fail), so the test does detect masking.
