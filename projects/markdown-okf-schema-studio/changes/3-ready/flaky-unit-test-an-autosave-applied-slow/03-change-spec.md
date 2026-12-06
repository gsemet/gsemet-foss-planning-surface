# Make the slow-autosave save tests deterministic

## Goal

`just check` must not fail by chance. On 2026-12-01, on a Windows machine running several worktrees,
the unit test "CR 312: an autosave applied slowly is in the document when the save runs, and the
editor stays open" (`test/session/saveCommand.test.ts`, compiled to
`out/test/session/saveCommand.test.js`) failed with `the edit is not applied yet: no save`
(`1 !== 0`), during a change that touched no TypeScript. An immediate re-run at the same commit
passed (`intake/request.md`). The owner asks for the test to be made deterministic: its result must
not depend on how fast the machine runs. Its sibling, "CR 312: a frontmatter save still being
applied is in the document when the save runs", has the same race and is fixed the same way
(`02-answers.md`, answer 1).

This is a test-only change: the save behaviour (`SwRS-MDOKFSTUDIO-LIFE-173`) is unchanged.

## Decisions (`02-answers.md`, Chief of Staff, 2026-12-06)

1. The sibling test "a frontmatter save still being applied is in the document when the save runs"
   (lines 144-156) is fixed the same way, in this CR.
2. The four other real-timer tests of the file stay out: none was seen failing. They are listed
   under "Out of scope" as a known remainder only.

## Cause, found by reading the code at main 8d44f0bf

The named test (lines 118-129) races two real clocks:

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

The sibling test (lines 144-156) has the same shape: a real `delay(60)` before the tracked save
applies `title: Typed\n`, then `settle()` and the assertion `the tracked save is not applied yet:
no save`, under the same `waitForSettled` bound.

## What changes

All changes are in `test/session/saveCommand.test.ts`.

### The fixture

- `fixture` gains an option `editGate?: Promise<void>`: when set, `store.applyEdits` awaits it
  before calling the original `applyEdits`. The existing `editDelayMs` option stays, since the
  out-of-scope test "an autosave that arrives while another is applied is saved too" still uses it.
- A small local helper in the file, for example `gate()`, returns `{ promise, open }` (a promise
  and its `resolve`). No new helper module.

### The named test ("an autosave applied slowly ...")

- The slow edit is held by a gate the test opens, not by a time: `fixture({ editGate })`; the test
  sends the typed text and the save request, and asserts `saves.length === 0` while the gate is
  closed. Then it opens the gate, awaits the request, and keeps its current checks unchanged: one
  save, the saved text holds `Second paragraph, typed.`, the document is not dirty,
  `preview.edits.active` is still set.
- The bounded wait no longer reads the wall clock in this test: the test enables Node's mock timers
  for `setTimeout` and `Date` (`t.mock.timers.enable({ apis: ["setTimeout", "Date"] })`, as
  `test/host/hostHarness.ts` does for `setTimeout`), and advances them with `t.mock.timers.tick`
  where `waitForSettled`'s poll must run (its period is 5 ms, `POLL_MS` in
  `src/core/preview/flushWait.ts`). `setImmediate` is not mocked, so `settle()` still drains the
  promise queue. While the gate is closed, the test ticks some poll periods, well under
  `FLUSH_WAIT_MS`, and asserts again that nothing is saved: the save waits for the edit, not for a
  time. After opening the gate, it ticks again so the poll sees the applied edit and the save runs.

### The sibling test ("a frontmatter save still being applied ...")

- The tracked save waits on a gate instead of `delay(60)`: `pending = gate.promise.then(async () =>
  { await f.store.applyEdits(...) })`, then `trackPendingSave(f.preview, pending)` as today.
- Same mock timers (`setTimeout` and `Date`) and ticks as the named test: the assertion `the tracked
  save is not applied yet: no save` holds after `settle()` and after some ticked poll periods while
  the gate is closed; then the test opens the gate, ticks, awaits the request and keeps its checks:
  one save, the saved text starts with `title: Typed\n`.

### Unchanged

- Both tests keep their names, their `@tests_req SwRS-MDOKFSTUDIO-LIFE-173#S1` and `#S2` markers and
  their positions in the file.
- No change in `src/`: the cause is in the tests, not in `saveDocument` or `waitForSettled`.

## Requirements (okfreq)

No SwRS or StRS changes: the scenarios `SwRS-MDOKFSTUDIO-LIFE-173#S1` and `#S2` keep the same tests
and the same markers. `just requirements-update` reports no change; no entry in
`requirements/tiers/log.md` (not a substantive change of the requirements).

## Commit and pull request

- Commit type `test` (no scope: scopes are only for `fix` and `feat`,
  `.agents/guidelines/git-commit-allowed-scopes.md`).
- No `CHANGELOG.md` line; the PR ticks "No user-facing change"
  (`.agents/guidelines/release-process.guidelines.md`, step 2).

## Out of scope

- Known remainder (decision 2): the four other tests of `saveCommand.test.ts` that wait on real
  timers stay as they are, none having been seen failing:
  - "an autosave that arrives while another is applied is saved too" (real 40 ms delay through
    `editDelayMs`, no intermediate assertion);
  - "a save that never reaches the document ends the wait, and the document is saved" (real
    `FLUSH_WAIT_MS` wait and a `Date.now()` lower bound);
  - "a page that never answers: the host saves after the bounded wait" (real
    `delay(FLUSH_WAIT_MS + 100)`);
  - "an answer in time cancels the fallback: one save only" (real wait on the fallback).
- Other flaky tests elsewhere in the suite; a general change of `settle()` or of the unit test
  runner (`scripts/node-test.mjs`).
- Any change of `FLUSH_WAIT_MS`, `waitForSettled` or the save command's behaviour.

## Evidence

- The race reproduced before the change, and gone after it, locally, without committing the probe:
  a temporary blocking busy-wait of 100 ms (a `while (Date.now() < end)` loop) placed in each of the
  two tests just before its first `settle()`. At main 8d44f0bf each test then fails on its "no save"
  assertion (`the edit is not applied yet: no save`, `the tracked save is not applied yet: no
  save`); with the change and the same probe both pass. The probe is removed before the commit; the
  PR's test plan gives both outputs.
- Repeated runs: the compiled test file run 50 times in a row with `node --test
  out/test/session/saveCommand.test.js` while another `just check` runs in a second worktree on the
  same machine: 50 passes. The PR's test plan gives the count.
- The tests still check what they checked: with the gate never opened (a local probe, not
  committed), each test fails after its "no save" assertions, not on them; this shows the "no save"
  assertion now depends on the gate only.
- `just check` (formatting, TypeScript, unused exports, unit tests: the file runs in
  `npm run test:unit`), on Windows and in CI's `static` and `static-windows` jobs.
- `just requirements-lint` and `just check-markers` (markers unchanged).
- `just preflight` (on Windows the static and security stages only; CI runs the others).

No host or default matrix: nothing in this CR depends on the agent host or on a shipped default
versus a configured setting.

## Open questions for the Chief of Staff

None: both scope questions are answered in `02-answers.md`.
