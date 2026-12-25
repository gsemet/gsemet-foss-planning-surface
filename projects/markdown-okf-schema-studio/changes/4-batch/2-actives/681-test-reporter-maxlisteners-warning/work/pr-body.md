## Summary

Every test suite started through `scripts/node-test.mjs` began its output with `MaxListenersExceededWarning`, which looks like a leak and hides the start of the run. There is no leak: Node puts 4 `end` listeners on its event stream for each test reporter, and the runner had three reporters, which passes the limit of 10. The runner now has two.

## Deliverables

```mermaid
flowchart LR
  subgraph Before
    A[node --test] --> B[spec]
    A --> C[junit]
    A --> D[signal reporter]
  end
  subgraph After
    E[node --test] --> F[spec and signal lines]
    E --> G[junit]
  end
  Before ~~~ After
```

The report on screen, the JUnit file and the line that names a test file ended by a signal are what they were; the warning is gone. The listener limit is neither raised nor disabled, and no warning is hidden.

## Changes

- New `scripts/node-test-spec.mjs`: one reporter that gives Node's `spec` report and, in the same output, the lines of `scripts/node-test-signals.mjs`.
- `scripts/node-test.mjs` uses it in place of both.
- A new test runs the real runner on a passing and a failing file and checks the output, the JUnit file and the absence of the warning.
- The verification notes of one requirement say which script prints the signal line and why there are two reporters.

## Impacts

No visual change: test tooling only, nothing in the extension or its package changes.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1. Only the output of the test runner could change.

## Known gaps

- A pull request that changes only the new reporter does not start the visual jobs. `scripts/node-test-spec.mjs` is not in `scripts/visual-scope-paths.txt`; the unit jobs run it on every pull request.

## Test plan

- [x] New or changed tests (they fail on the previous code): a new case in `test/build/testFileLimit.test.ts`, red on the previous runner because of the warning, at `0e201c1`
- [x] Requirements: `SwRS-MDOKFSTUDIO-DELIV-048`, verification notes only (statement and scenarios unchanged), `just requirements-update` on the working tree over `ab2b3c5`. Source files `scripts/node-test.mjs`, `scripts/node-test-spec.mjs`, `scripts/node-test-signals.mjs`; test file `test/build/testFileLimit.test.ts`
- [x] Changelog: No user-facing change
- [x] Local gates on Windows at `0e201c1`: `just check` failed on 5 tests of `unit` and 1 of `release-tests` while all its steps ran in parallel, and every other step passed. The files of those 6 tests pass when run alone (one of them needed a second run; it then passed 3 times). A solo `just unit` on the working tree over `ab2b3c5`, before the commit, had 0 failures. Neither `just unit` nor `npm run test:clip-kit` printed the warning
- [x] Review: approved at `ab2b3c5` plus the working tree then committed as `0e201c1`
- [x] Verified at `0e201c1`
- [x] CI green at `0e201c1`. `static-windows-unit` failed on its first attempt: the unit run stopped after about 10 seconds with no error and no totals. It passed on one re-run. The cause is not proven, and nothing traced it to this change

## Autonomous decisions

- The listener limit was not raised, although these listeners are legitimate: with two reporters there is no need to.

## Internal references

CR-681.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
