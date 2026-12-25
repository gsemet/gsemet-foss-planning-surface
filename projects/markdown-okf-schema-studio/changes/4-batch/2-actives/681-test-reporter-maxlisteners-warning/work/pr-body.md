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

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: No user-facing change
- [ ] Local gates:
- [ ] Review
- [ ] CI green

## Internal references

CR-681.
