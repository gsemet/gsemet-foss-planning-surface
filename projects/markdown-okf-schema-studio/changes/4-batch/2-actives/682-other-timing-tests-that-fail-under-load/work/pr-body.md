## Summary

On a busy machine, `just check` still failed on tests that pass alone, so a sound change looked broken. This makes those tests wait for the result they check, or measure the work itself. It follows the first list of such fixes and covers the other timing failures seen since.

## Deliverables

Where a failure could be reproduced, its cause is fixed. Where it could not, the table says so, and the test now tells more when it fails.

```mermaid
flowchart LR
  A[limit on elapsed time] --> B[limit on the thread's processor time]
  C[fixed sleep or turn count] --> D[wait for the state]
  E[setup inside a test's time limit] --> F[before hook or one shared browser]
  G[timeout with no detail] --> H[timeout that reports the page or the step]
```

| Failing test | Cause | Fix and proof |
| --- | --- | --- |
| 100,000 characters of unclosed tags | limit on elapsed time, which counts the wait for a processor | processor time; a pause with no work fails the old test only, slow code fails the new one |
| Two linear scan tests (tag starts, comment thread) | same | same |
| Long hostile PlantUML line | same | same |
| Tens of thousands of sibling elements | same | same |
| Two PlantUML JAR processes at once | a 50 ms sleep, while file data are read before a process starts | waits for the processes; a 300 ms delay on that read fails the old test only |
| Deferred render once the inline editor closes | a fixed number of event loop turns | waits for the render, then the message; a 600 ms delay fails the old test only |
| CFM examples shown in the Cream theme | highlights read once, before the threads are placed | waits for highlights, target and frames; threads delivered 3 s late fail the old check only |
| Standalone page tests (three files) | the asset build ran inside the first test's 180 s | built in a `before` hook; the build alone took 124 to 455 s on a loaded machine |
| Saving and replying to comments on a large document | **not reproduced**; a page without a byte order mark can be read in the wrong character set, shown on a made page | page written with the mark; a timeout reports what the page held |
| Drawio, image retarget and Excalidraw figures | **not reproduced** | same mark; a timeout reports errors, console, load state and each figure |
| Selection around an autolink | closing four browsers in one test took 28 s of 43 s | one browser per file; 43.2 s before, 6.7 s after |
| Edit equality: math, included files, diagnostics | **not reproduced** (see Known gaps) | a failure names the step it was in |
| A test file over its time limit is stopped | **not reproduced** past 120 s; slow process commands on a loaded machine | the runner prints how long its two process commands took |

## Changes

- `test/shared/hostileInputs.ts`: limits apply to the processor time of the test's thread; the message gives both times. The limits keep their values.
- Tests that proved "it did not wait for the timeout" by a stopwatch now use a mocked clock or a state.
- Host tests that expect a message wait for it; tests that expect nothing keep their settling time.
- `test/site/cfmCapture.ts` waits for the highlights; the site build uses the same function.
- `test/shared/testSteps.ts` (new) names the step a long test was in.
- `scripts/node-test.mjs`: one log line with the time of its process commands.
- Two requirements (`SwRS-MDOKFSTUDIO-GFM-013`, `SwRS-MDOKFSTUDIO-REVIEW-021`) now say their limits are processor time.

## Impacts

No visual change: tests, one test runner log line and requirement wording only.

The CFM display test takes about 90 s longer: its three cases that must fail each wait 30 s before they do.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1. No product code changes; the risk is a test that now lets a slow or missing result through.

## Autonomous decisions

- Three more pages that are written the same way also get the byte order mark (code block breakout, SVG breakout, direction requirements), since they share the cause.
- Two other requirements that say "well under a second" keep their wording; only the two with a limit in seconds changed.

## Known gaps

- The edit equality tests once stopped three cases in a row at exactly 180 s, after cases of 8 to 20 s. That stall was not identified and this change does not claim to fix it.
- The original cause of the other rows marked **not reproduced** is unproven.
- Processor time still grows somewhat on a loaded machine; the smallest margin measured under load is 8 times the time used.
- No timing was measured on an idle machine.
- Seen and left unchanged: with a slow render, closing the cell editor can show the held older render before the newest one. The newest always arrives.

## Human decisions

- The limits apply to processor time and keep their values.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated, `just requirements-update`
- [ ] Changelog: No user-facing change
- [ ] Local gates
- [ ] Review
- [ ] Verified
- [ ] CI green

## Internal references

Change request 682, other timing tests that fail under load.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
