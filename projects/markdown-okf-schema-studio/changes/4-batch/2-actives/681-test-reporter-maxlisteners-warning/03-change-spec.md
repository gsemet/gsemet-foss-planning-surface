# Test suites run without the MaxListenersExceededWarning

## Goal

A maintainer who runs any test suite (`just unit`, `npm run test:contracts`, ...) no longer sees
`MaxListenersExceededWarning` at the top of the output. Everything else the run says stays the same:
the spec report, the JUnit file, and the name of a test file that a signal ended.

## Cause (measured 2026-12-25, Node 24.22.2, Windows)

`scripts/node-test.mjs` starts `node --test` with three reporters: `spec`, `junit` and
`scripts/node-test-signals.mjs`. Node connects each reporter to its one event stream (`TestsStream`)
with its own pipeline, and each pipeline puts 4 `end` listeners on that stream:

| Reporters connected | `end` listeners |
| --- | --- |
| `spec` | 4 |
| `spec`, `junit` | 8 |
| `spec`, `junit`, signals | 12, over the limit of 10: the warning |

- It is not a leak: the count is the same with 1 and with 3 test files, and does not grow during the run.
- It does not come from the two reporters that share stdout: the warning stays when the third one
  writes to stderr or to a file.
- The code of `node-test-signals.mjs` adds no listener. Being a third reporter is enough.

## What changes

### The runner uses two reporters

- New file `scripts/node-test-spec.mjs`: a reporter that gives Node's `spec` report (`spec` of
  `node:test/reporters`) and, in the same output, the lines of `scripts/node-test-signals.mjs`. It
  passes each event to both, and ends the `spec` report when the events end, so that the final list
  of failing tests and the totals are still printed.
- `scripts/node-test.mjs`: this reporter replaces both `spec` and `node-test-signals.mjs`. The
  runner keeps two reporters: `node-test-spec.mjs` to stdout and `junit` to
  `out/reports/<suite>/tests-<suite>.xml`. Its header comment says why there are two and not three.
- `scripts/node-test-signals.mjs` keeps its behaviour and its default export, so its existing test
  stays as it is. Its header comment names the reporter that now calls it.

A prototype of this reporter, with `junit` beside it, printed no warning, and its output was
identical to that of `spec` with `junit`, times aside, on passing, failing, skipped and diagnostic
tests. Given an event of a file ended by `SIGKILL`, it printed the signal line.

### The test

`test/build/testFileLimit.test.ts` gets a case that runs the real `scripts/node-test.mjs` through
`runSuite`, on one file that passes and one that fails, and checks that:

- the output (stdout and stderr) has no `MaxListenersExceededWarning`;
- the passing test, the failing test and the final list of failing tests are in the output;
- the JUnit file exists and names both tests.

The case removes `NODE_NO_WARNINGS` and `NODE_OPTIONS` from the runner's environment, so that a
machine that hides warnings cannot make it pass.

### The requirement

`requirements/tiers/swrs/delivery/SwRS-MDOKFSTUDIO-DELIV-048.md`: the verification note on the
signal says that `scripts/node-test-spec.mjs` prints the line with the spec report, and that the
runner has two reporters because a third makes Node print the warning. The normative text and the
scenarios do not change. Then `just requirements-update`.

## Decisions

- Done in batch-16, as the owner asked (2026-12-25).
- The cause is found and the warning removed. The listener limit is neither raised nor disabled, and
  the warning is not hidden (`--no-warnings`, `--disable-warning`, `NODE_NO_WARNINGS`). The
  listeners are legitimate, which would have allowed a higher limit, but two reporters need none.
- Test tooling only: nothing in `src/` or in the packaged extension changes.
- No spec critic for this change.

## Out of scope

- The time limit per test file and the stop of overdue files.
- The content of the JUnit report.
- `scripts/mutation/node-test-runner.mjs`, which uses one reporter.
- Any other warning a suite may print.

## Evidence

- **C1**: the new case of `test/build/testFileLimit.test.ts` fails on the previous
  `scripts/node-test.mjs` because of the warning, and passes with the change.
- **C2**: `just unit`, and `npm run test:clip-kit` as a second suite, print no
  `MaxListenersExceededWarning`, stdout and stderr read together.
- **C3**: on the same small set of files (passing, failing, skipped, diagnostic), the output of the
  runner before and after the change differs only by the warning and the times.
- **C4**: the existing cases of `test/build/testFileLimit.test.ts` pass with no assertion changed.
- **C5**: the diff has no `setMaxListeners`, `defaultMaxListeners` or option that hides warnings.
- **C6**: `just check` passes, requirement checks included.

By host:

| Host | Warning gone (C1) | File ended by a signal is named (C4) |
| --- | --- | --- |
| Windows | local run, and CI job `static-windows-unit` | not applicable: Windows has no signals; the case that drives the signal reporter alone runs |
| Linux | CI job `static-unit` | CI job `static-unit`, the only proof of the real line through the new reporter |

## Questions for the Chief of Staff

None.
