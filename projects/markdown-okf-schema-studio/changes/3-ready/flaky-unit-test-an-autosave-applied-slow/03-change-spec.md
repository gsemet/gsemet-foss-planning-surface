# Make the slow-autosave save test deterministic

## Goal

`just check` must not fail by chance. On 2026-12-01, on a Windows machine running several worktrees,
the unit test "CR 312: an autosave applied slowly is in the document when the save runs, and the
editor stays open" (`test/session/saveCommand.test.ts`, compiled to
`out/test/session/saveCommand.test.js`) failed with `the edit is not applied yet: no save`
(`1 !== 0`), during a change that touched no TypeScript. An immediate re-run at the same commit
passed (`intake/request.md`). The owner asks for the test to be made deterministic: its result must
not depend on how fast the machine runs.

This is a test-only change: the save behaviour (`SwRS-MDOKFSTUDIO-LIFE-173`) is unchanged.

## Grill

The CR folder holds no `01-intent.md` and no `02-answers.md`: there are no grill answers. The
specification follows `intake/request.md` alone ("make it deterministic"); what the request leaves
open is in "Open questions for the Chief of Staff", each with the default this specification uses.

## Cause, found by reading the code at main 8d44f0bf

The test (lines 118-129) races two real clocks:

- The fixture's `store.applyEdits` waits `delay(options.editDelayMs)`, a real `setTimeout` of 60 ms,
  before applying the typed text.
- The test then calls `settle()` (20 rounds of `setImmediate`) and asserts that nothing is saved
  yet. `settle()` takes no fixed time: when the process is stalled (garbage collection, a CPU shared
  with other worktrees' builds and tests) for more than 60 ms during those rounds, the timer phase
  of the event loop runs between two `setImmediate` rounds: the 60 ms delay ends, the edit is
  applied, the 5 ms poll of `waitForSettled` (`src/core/preview/flushWait.ts`) sees it, and
  `BlockEditFeature.saveDocument` (`src/session/features/blockEdits.ts`) saves the document, all
  before the assertion. Hence `saves.length` 1 instead of 0.
- A second, rarer race: `saveDocument` waits through `waitForSettled`, bounded by `FLUSH_WAIT_MS`
  (1500 ms) measured with `Date.now()`. A stall longer than that makes the bounded wait end and the
  save run before the edit, which fails the later checks (`the saved text holds the typed text`).

The sibling test "CR 312: a frontmatter save still being applied is in the document when the save
runs" (lines 144-156) has the same shape: a real `delay(60)` before its tracked save, then
`settle()` and the assertion `the tracked save is not applied yet: no save`. It has not been seen
failing; whether it is in scope is question 1.

## What changes

### `test/session/saveCommand.test.ts`, the named test

- The slow edit is held by a gate the test opens, not by a time: the fixture gains an option (for
  example `editGate?: Promise<void>`) that `store.applyEdits` awaits before calling the original
  `applyEdits`; the test creates the gate (a promise and its `resolve`), sends the typed text and
  the save request, and asserts `saves.length === 0` while the gate is closed. Then it opens the
  gate and awaits the request, and keeps its current checks unchanged: one save, the saved text
  holds `Second paragraph, typed.`, the document is not dirty, `preview.edits.active` is still set.
- The bounded wait no longer reads the wall clock in this test: the test enables Node's mock
  timers for `setTimeout` and `Date` (`t.mock.timers.enable({ apis: ["setTimeout", "Date"] })`, as
  `test/host/hostHarness.ts` does for `setTimeout`), and advances them with `t.mock.timers.tick`
  where `waitForSettled`'s poll must run (its period is 5 ms, `POLL_MS` in
  `src/core/preview/flushWait.ts`). `setImmediate` is not mocked, so `settle()` still drains the
  promise queue. While the gate is closed, the test ticks some poll periods, well under
  `FLUSH_WAIT_MS`, and asserts again that nothing is saved: the save waits for the edit, not for a
  time.
- The `editDelayMs` option stays for the test "an autosave that arrives while another is applied is
  saved too" unless question 1 widens the scope; it is removed if no test uses it any more.
- The test name, its `@tests_req SwRS-MDOKFSTUDIO-LIFE-173#S1` and `#S2` markers and its position in
  the file do not change.

### Nothing else

- No change in `src/`: the cause is in the test, not in `saveDocument` or `waitForSettled`.
- No new helper module: the gate is a few lines in the file's `fixture`.

## Requirements (okfreq)

No SwRS or StRS changes: the scenarios `SwRS-MDOKFSTUDIO-LIFE-173#S1` and `#S2` keep the same test
and the same markers. `just requirements-update` reports no change; no entry in
`requirements/tiers/log.md` (not a substantive change of the requirements).

## Commit and pull request

- Commit type `test` (no scope: scopes are only for `fix` and `feat`,
  `.agents/guidelines/git-commit-allowed-scopes.md`).
- No `CHANGELOG.md` line; the PR ticks "No user-facing change"
  (`.agents/guidelines/release-process.guidelines.md`, step 2).

## Out of scope

- The other tests of `saveCommand.test.ts` that wait on real timers, unless question 1 or 2 brings
  them in: "an autosave that arrives while another is applied is saved too" (real 40 ms delay, no
  intermediate assertion), "a save that never reaches the document ends the wait" (real
  `FLUSH_WAIT_MS` wait and a `Date.now()` lower bound), "a page that never answers" and "an answer
  in time cancels the fallback" (real `delay(FLUSH_WAIT_MS + 100)`).
- Other flaky tests elsewhere in the suite; a general change of `settle()` or of the unit test
  runner (`scripts/node-test.mjs`).
- Any change of `FLUSH_WAIT_MS`, `waitForSettled` or the save command's behaviour.

## Evidence

- The race reproduced before the change, and gone after it, locally, without committing the probe:
  a temporary blocking busy-wait of 100 ms (a `while (Date.now() < end)` loop) placed in the test
  just before its first `settle()`. At main 8d44f0bf the test then fails with `the edit is not
  applied yet: no save`; with the change and the same probe it passes. The probe is removed before
  the commit; the PR's test plan gives both outputs.
- Repeated runs: the compiled test file run 50 times in a row with `node --test
  out/test/session/saveCommand.test.js` while another `just check` runs in a second worktree on the
  same machine: 50 passes. The PR's test plan gives the count.
- The named test still checks what it checked: with the gate never opened (a local probe, not
  committed), the test fails on its first assertion after `request`, not before; this shows the
  "no save" assertion now depends on the gate only.
- `just check` (formatting, TypeScript, unused exports, unit tests: the file runs in
  `npm run test:unit`), on Windows and in CI's `static` and `static-windows` jobs.
- `just requirements-lint` and `just check-markers` (markers unchanged).
- `just preflight` (on Windows the static and security stages only; CI runs the others).

No host or default matrix: nothing in this CR depends on the agent host or on a shipped default
versus a configured setting.

## Open questions for the Chief of Staff

1. Scope: the sibling test "a frontmatter save still being applied is in the document when the save
   runs" has the same race (a real `delay(60)` then an assertion after `settle()`). Make it
   deterministic in the same way (its tracked save waits on a gate, mock timers for `setTimeout`
   and `Date`) in this CR? This specification leaves it out; the recommendation is to include it,
   since the cause and the fix are the same.
2. Scope: the four other tests of the file that use real timers (listed in "Out of scope") are
   slow (about 1.5 s each) and two of them assert on `Date.now()`. Move them to mock timers in this
   CR too, or leave them? This specification leaves them out, as the request names one test and
   none of them has been seen failing.
