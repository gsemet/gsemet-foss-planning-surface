# CR-681 evidence, round 1

Windows 11, Node 24.22.2, 2026-12-25, uncommitted tree on top of `ab2b3c5a`. Raw logs: `work/scratch/`.

## C1: the new case, red then green

Case: "the runner reports a passing and a failing test, on screen and in the JUnit file, with no
warning of too many listeners" (`test/build/testFileLimit.test.ts`).

- On the previous `scripts/node-test.mjs`: fails on `doesNotMatch(/MaxListenersExceededWarning/)`,
  the output starting with `MaxListenersExceededWarning: Possible EventEmitter memory leak
  detected. 11 end listeners added to [TestsStream]. MaxListeners is 10.`
- With the change: passes.

## C2: two suites, stdout and stderr in one file

| Command | Exit | Tests | Pass | Fail | Skipped | Todo | `MaxListenersExceededWarning` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `just unit` (28 min) | 0 | 8483 | 8408 | 0 | 74 | 1 | 0 |
| `npm run test:clip-kit` | 0 | 70 | 70 | 0 | 0 | 0 | 0 |

## C3: same files, runner before (`HEAD`) and after

Script `work/scratch/c3/compare.mjs`, four files: passing (with a nested suite and lines on both
streams), failing, skipped and to do, diagnostic.

| Run | Exit before / after | Warning before / after | Console, warning and times aside | JUnit, times and timestamps aside |
| --- | --- | --- | --- | --- |
| no colour | 1 / 1 | yes / no | identical | identical |
| `FORCE_COLOR=1` | 1 / 1 | yes / no | identical | identical |

The console output goes from 43 to 41 lines: the two lines of the warning.

A `test:fail` event made by hand with `signal: "SIGKILL"`, given to `scripts/node-test-spec.mjs`,
printed `node-test: killed.test.mjs was ended by the signal SIGKILL`, then the report and its list
of failing tests. The real line of a killed file is proved on Linux only, by CI job `static-unit`.

## C4: the existing cases

The six cases of `test/build/testFileLimit.test.ts` pass (five existing, one new). No existing
assertion changed: `runSuite` also returns its temporary folder, for the JUnit file.

## C5: nothing raises the limit or hides warnings

The diff has no `setMaxListeners`, `defaultMaxListeners`, `--no-warnings` or `--disable-warning`.
Its one `NODE_NO_WARNINGS` is in the new case, which sets it and `NODE_OPTIONS` to `undefined` so
that neither reaches the runner.

## C6: `just check`

Not run in this round: it is the run before the push.
