# CR-681 diagnosis: static-windows-unit at 0e201c1 (run 51815456782, job 160189968900)
cause: the `node --test` run was cut off about 9 s into `unit`, with exit 1, no error text and a header-only JUnit file.
This matches a process ended from outside. No evidence points at scripts/node-test-spec.mjs: same signature with the old reporters.
next: re-run the failed job once (the run has finished; all its other checks pass, static-unit included). No code change.
open:
- "Who ended the process": not found.
- "Flake or deterministic on CI": not proven until the re-run.
- "Ended from outside": inferred from the signature, not observed on the CI host.

## What CI shows
- `check/unit.log`: 8 passing lines, identical in name to the first 8 of main's green run, then nothing: no stack, no totals.
- `unit/tests-unit.xml`: 52 bytes, `<?xml ...?>` and `<testsuites>` only. The junit reporter never reached its end.
- No MaxListeners warning: the change did its job there.
- unit FAILED after 10.6 s; on main ab2b3c5 (run 51792722651) it passed in 273.4 s, same image 20261213.340.1, same Node 24.24.0.
- Copies: `evidence/debugger-ci-51815456782/`.

## Reproduction of the signature (not of the trigger)
Scratch copy of the runner, Node 24.24.0: `a.test.mjs` passes, `b.test.mjs` waits 1.5 s then
`process.kill(process.ppid, "SIGKILL")`; `node scripts/node-test.mjs unit "*.test.mjs"`.
Files: `work/scratch/debugger/kill/{new,old}/`.
Both HEAD and HEAD~1 runners give: the first file's line, exit 1, no error, no totals, the same 52-byte XML.

## Ruled out, or not reproduced
- Reporter that throws (`work/scratch/debugger/throw/`): Node 24.24.0 prints the stack and exits 7. CI shows neither.
  This probe used a minimal reporter, not node-test-spec.mjs.
- Signal lines of the new reporter (`report.push`): run only on a signal, which Windows test failures do not carry.
- Node 24.24.0 by itself: whole `unit` here ran to its totals in 863 s (8483 tests, 1 failure:
  a drawioPage 60 s timeout).
- The first 18 build files without checkMarkers and checkUseCaseDiagrams, 8 runs on 24.24.0: 87/87 each.
- Linux CI (`static-unit`) passes with the new reporter and the new case.
- Earlier failed Windows static jobs (about 37 looked at, among the last 150 failed runs): none shows this silent stop.

## Who ended the process
Not found. By main's durations on 3 workers, the files running when it stopped are about checkMarkers,
checkUseCaseDiagrams and test/build files up to hangWatchdog. The new case (testFileLimit) starts far later.
test/build/hangWatchdog.test.ts is the only one of those that ends processes; its targets are its own children,
with a start-time guard (test/shared/hangDump.ts `processTree`). Reading found no path to the runner.

## Flake or deterministic on CI
One sample. Re-run: `gh run rerun --job 160189968900 --repo gsemet/markdown-okf-schema-studio`.
- Green: a one-off; record it on the PR.
- Same silent stop: test the premise on the CI host. On a throwaway branch, make `scripts/node-test.mjs` print the
  runner's `status` and `signal` in its `exit` handler, and log `process.kill` calls through a `NODE_OPTIONS` preload.

## Place to fix
None in CR-681's diff on this evidence. Separate, outside this CR: `scripts/node-test.mjs` (`runner.on("exit")`) says
nothing when `node --test` ends without a report, which is why this log gives no clue.
