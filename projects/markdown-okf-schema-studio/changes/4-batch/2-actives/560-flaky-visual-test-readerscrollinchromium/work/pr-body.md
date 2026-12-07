## Summary

A browser test of the preview failed once on `main` on a slow CI machine (job `visual`, run 46893033237) although the page behaved correctly, and passed on a rerun. The test checks that a PageDown pressed just after the page's height changes is kept and reported. Its proof that the key hit that narrow window was tied to an artificial 400 ms pause of the page, which started too late on that machine. The proof now reads the order of the events instead, and a run that misses the window is repeated inside the test.

## Deliverables

| One run of the test | Before | After |
| --- | --- | --- |
| Height change, key, key's scroll while the page's settling pass (its re-apply of the reading position, one frame later) is still pending, then the pass; the pause starts afterwards (the failed CI run) | fails | counts, behaviour is checked |
| The pass runs before the key's scroll | fails | repeated, up to 3 attempts |
| All 3 attempts miss the window | not possible | fails, with the 3 event traces |
| The page takes the reader's scroll back (the bug this test guards) | fails | fails on the first attempt that hits the window, never retried |

```ts
for (let attempt = 1; attempt <= ATTEMPTS && !hit; attempt += 1) {
  const run = await keyAfterHeightChange(browser, pagePath); // new tab
  const scrolled = hitWindow(run.seen); // order of events only
  if (scrolled) hit = { ...run, scrolled, ... };
  else { missed.push(where); await run.page.close(); }
}
// behaviour assertions: once, after the loop
```

## Changes

- `test/page/readerScrollInChromium.test.ts`: `hitWindow` decides from the event order whether a run counts; up to 3 attempts, each on a new tab; every failure message carries the attempt number and its trace, and missed attempts are logged as test diagnostics.
- A new test case without a browser feeds `hitWindow` the event trace of the failed CI run (counts) and three missed orders.
- Verification notes of two requirements and the requirements log describe the new proof. No approved requirement text changes.

## Impacts

No visual change: only a test and requirement notes change, no product code. Contributors see in the `visual` job log when an attempt missed the window.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1

## Test plan

- [x] New or changed tests (they fail on the previous code): with the product sources from before the guarded fix, 10 of 10 runs fail on the first attempt, at "the page rests at the browser's position"
- [x] Requirements: SwRS verification notes updated, markers unchanged, `just requirements-update`
- [x] Changelog: No user-facing change
- [x] Local gates: `just preflight` passes (Windows: static and security stages; CI runs the others), with `just requirements-lint` and `just requirements-update`; 20 of 20 runs of the browser test pass, and 20 of 20 under CPU load
- [x] Review: independent review approved, committed as 309a5e0
- [ ] CI green

## Known gaps

- The unit case guards the order of the events, but not the two checks that a settling pass is still pending (at the height change and at the key's scroll): it still passes with either one removed.
- None of the 40 unchanged-test runs, loaded or not, missed the window, and in none of them did the key come before the 400 ms pause started (the failed CI situation): the case of the failed CI run is proven only by the unit case with its recorded trace, and the repeat path only by forcing misses in a copy of the compiled test.
- Under CPU load, one run took 158 s of the test's 180 s timeout with a single attempt (the next slowest took 58 s). On a machine that slow, a repeated attempt could hit the timeout.

## Autonomous decisions

- A run where a settling pass ran between the height change and the key's scroll counts as missed, even if another pass was pending at that scroll. This can only turn a counted run into a repeat.
- Both remedies were kept: the proof from the order of the events and the repeat inside the test.
- 3 attempts; missed attempts are only logged and do not fail CI.
- Starting the pause earlier (inside the height-change observer itself, instead of a timer just after it) was not tried, to keep the change small.

## Internal references

CR-560

🤖 Generated with [Claude Code](https://claude.com/claude-code)
