# Make readerScrollInChromium prove its window on every CI run

## Goal

The Chromium test `test/page/readerScrollInChromium.test.ts` (CR-532) must stop failing on a
slow CI machine when the code is right. It failed once on `main` (run 46893033237, push of
635af780, job `visual`, 2026-12-02) and passed when the job was rerun, with no code change. After
this CR, the test passes on every run when the page keeps the reader's scroll. It still fails on
every run when the page takes that scroll back (the code before 863355ee). What it proves for
SwRS-MDOKFSTUDIO-LIFE-119#S4 and SwRS-MDOKFSTUDIO-LIFE-108#S1 stays the same.

This CR changes a test and the verification notes of two requirements. No product code changes.

## Why it failed: the trace

The trace of the failed run (from `intake/request.md`):

`settle-run@0 scroll@200 layout@200+1pending(379ms) key@200+1pending(382ms) scroll@725+1pending(394ms) settle-run@725(395ms) hold-start@725(398ms) ...`

What happened, step by step:

1. The paragraph was hidden. The probe's `ResizeObserver` callback recorded `layout` with a
   settling pass pending. It called `__held` and set a `setTimeout(…, 0)` to start the hold.
2. The test answered `__held` with `page.keyboard.press("PageDown")`. The key reached the page at
   382 ms, before that timer ran. Chromium's renderer ran the input and the next frame first, and
   the timer ran 19 ms after the layout.
3. The key's scroll came at 394 ms, with the settling pass still pending. The pass ran at 395 ms,
   after the scroll, and the page stayed at 725. So this run did hit the one-frame window, and the
   page kept the reader's scroll.
4. The hold started at 398 ms, after all of this. The first proof assertion requires
   `keyAt > holdStart`, so it failed with "the key reached the page after the hold started".
   The assertions after it look for the scroll and the pass after `hold-end`, so they would also
   have rejected this run.

The page behaved correctly. The test failed because its proof is tied to the hold, and on that
machine the hold started too late. The hold is there to widen the window; it is not the property
the requirement needs. That property is the order of events: a height change, then the reader's
key, then the key's scroll while a settling pass is pending, then the pass.

## What changes

### `test/page/readerScrollInChromium.test.ts`, first test

The test is "a key scroll made after a height change and before its settling pass is kept and
reported".

1. **Proof of the window, without the hold.** Each step is looked up after the one before it in
   the probe's events. The first `layout` must have `settlingPending > 0`. Then a `key` comes
   after that `layout`. Then the first `scroll` after that `key` must have `settlingPending > 0`.
   Then a `settle-run` comes after that scroll. The old assertions on the hold are removed: "the
   key reached the page after the hold started", the search for the scroll and the pass after
   `hold-end`, and the `holdStart`/`holdEnd` indexes. The hold, the key sent from `__held` and
   `HOLD_MS` stay, because they still widen the window on most runs. The comment at the top of
   the file and the comments on the probe say that the hold widens the window but does not decide
   the proof.
2. **A missed window is detected and the run is repeated inside the test.** One attempt is: a new
   tab from `settledAt`, the hide with the hold, the key, `atRest`, then reading the events. The
   attempt hit the window when step 1 holds. If it missed, the tab is closed and a new attempt
   starts in the same browser. There are at most `ATTEMPTS = 3` attempts (see question 2). When
   every attempt misses, the test fails with a message that holds every trace, one per attempt.
   It is never skipped and never passes in that case.
3. **The behaviour is checked only on the attempt that hit the window.** That means rule (a):
   the page rests at the browser's position, it reports that position, and the report's
   `anchorLine` and `line` match those of a plain scroll to the same place. These assertions run
   once, after the loop, and are never retried. If they fail on an attempt that hit the window,
   the test fails at once. So with the code before 863355ee, the test still fails on its first
   attempt that hits the window, and does not keep trying until it gets a pass.
4. **The trace says which attempt it comes from.** Every assertion message from the attempt that
   hit the window holds its trace and its attempt number (for example `attempt 2/3: …`). When some
   attempts were repeated, the test also writes the traces of the missed attempts with `t.diagnostic`
   on a run that passes. That way, the CI log shows how often the window is missed.

The second test ("a clamp caused by a height change, with no reader input, …") has no hold and
no key, and did not fail. It stays as it is (see "Out of scope").

### Requirements: verification notes only, no approved text

- `requirements/tiers/swrs/lifecycle-sync/SwRS-MDOKFSTUDIO-LIFE-119.md`, the "Verification notes"
  Method of `test/page/readerScrollInChromium.test.ts`: the text "the main thread is held 400 ms,
  PageDown is pressed during the hold and reaches the page before the pass" becomes this: PageDown
  is pressed while the page holds its main thread for 400 ms after the layout. The run counts only
  if the key's scroll comes while the settling pass is pending, and before the pass. A run that
  misses that window is repeated, up to 3 attempts. The figures "10 of 10 failures before,
  10 of 10 passes after" are replaced by the figures measured for this CR (see "Evidence").
- The Known issue on the Chromium test (line 124) gets one sentence: on a slow machine the key can
  come before the hold starts. That run is valid when the order of events holds, and a missed
  window is repeated.
- `requirements/tiers/swrs/lifecycle-sync/SwRS-MDOKFSTUDIO-LIFE-108.md`, the Method at line 168:
  "PageDown during a held main thread" becomes: PageDown after the height change and before its
  settling pass, the order of events proven by the probe, with a missed window repeated.
- The markers `@tests_req SwRS-MDOKFSTUDIO-LIFE-119#S4` and `@tests_req SwRS-MDOKFSTUDIO-LIFE-108#S1`
  stay on the first test. The marker `SwRS-MDOKFSTUDIO-LIFE-119#S4` stays on the second test.
- `requirements/tiers/log.md`: a dated entry with these lines. Changed: tests and verification
  notes only, for SwRS-MDOKFSTUDIO-LIFE-119 and SwRS-MDOKFSTUDIO-LIFE-108. The cause is the trace
  of run 46893033237. Verification: the figures of "Evidence". No approved requirement changes.
- Run `just requirements-update` after these edits.

### Not touched

`package.json` (`test:breakout` already lists the file), `test/build/test_workflows.py`, the
`justfile` (`ci-visual` part 1 already runs it with `STUDIO_REQUIRE_CHROMIUM=1`), `.github/` and
`test/page/chromiumPage.ts`. The last one may only get a small helper if the coder needs to close
a tab between attempts; the `Page.close` of Playwright is enough.

## Decisions

There is no `02-answers.md` for this CR. The grill recorded no decision. The only source is
`intake/request.md`, which gives two choices: "make the test hit its window on every run, or detect
a missed window and retry the run inside the test", and "keep the requirement it proves (CR-532)
intact". This specification uses both, together: the proof without the hold makes the failed
trace a valid pass, and the repeat covers any other way of missing the window. This choice, the
number of attempts and the move of the proof away from the hold are not decided by any answer.
They are questions 1 to 3 below, for the Chief of Staff to confirm or change.

## Out of scope

- Any change to `src/` (the page behaviour of CR-532 is correct; the trace shows it keeping the
  scroll).
- The second test (the clamp with no input). It has no hold and no key, so the race that failed
  here cannot happen there.
- Moving the hold into the `ResizeObserver` callback itself, so it starts before the key can come.
  This depends on when Chromium sends the `__held` binding call out of a task that is still
  running, which nobody has measured. It is question 3.
- Retrying at the job level: the `node:test` retry option, or a rerun of `just ci-visual`. A repeat
  must stay inside the test so it never repeats the behaviour assertions.
- The wheel, touch and scroll-bar cases, and smooth scrolling (Known issue unchanged).

## Evidence

All runs are on the CR's branch, in its worktree, after `just dev`.

1. **The proof accepts the failed CI trace.** Add a unit test in the same file, or a small pure
   function and its test. The function is the proof-of-window check (for example
   `hitWindow(events)`), exported only for its test. Its inputs are prepared event lists: the
   events of the failed trace of run 46893033237, which must count as hit; a trace where
   `settle-run` comes before the key's scroll, which must count as missed; and a trace with no
   key, which must count as missed. These prepared lists stand for cases the shipped page cannot
   produce on demand. They are paired with the real Chromium runs of point 2, which run on the
   page built from the sources at the head under test.
2. **It passes on the head, many times.** Run
   `node scripts/node-test.mjs breakout out/test/page/readerScrollInChromium.test.js` with
   `STUDIO_REQUIRE_CHROMIUM=1` 20 times in a row after `just compile`. Expect 20 passes. Record
   how many attempts each run needed (from the `t.diagnostic` lines).
3. **It passes under load, the CI condition.** Repeat point 2 with the CPU loaded, so the timer
   is late as it was on the runner. For example, run `just check` at the same time, or start one
   busy `node -e "for(;;){}"` per core, each in its own shell, and stop each one by its PID
   afterwards. Expect 20 passes, with some runs on attempt 2 or 3, or with the key before
   `hold-start`, accepted by the new proof. If no run under load ever misses the hold, say so in
   the PR. Point 1 is then the only proof of the failed case.
4. **It still fails on the code before the fix.** Put the `src/` of `863355ee^` in the worktree
   (`git -C <worktree> checkout 863355ee^ -- src`, then restore with
   `git -C <worktree> checkout HEAD -- src`), compile, and run the test 10 times. Expect 10
   failures on rule (a) ("the page rests at the browser's position …"), each on an attempt that
   hit the window, and none on "every attempt missed". Then restore `src/` and confirm that
   `git -C <worktree> status` shows only the CR's changes.
5. **CI.** The `visual` job (part 1) of the PR is green. `test/page/` is listed in
   `scripts/visual-scope-paths.txt`, so the PR runs the visual jobs. Point 2 does not have to be
   repeated on CI: one green `visual` job plus the local runs are enough.
6. **Gates.** `just requirements-lint`, `just requirements-update` (no stray diff after a second
   run), `just check`, and `just preflight` (on Windows, its static and security stages; CI runs
   the rest).

## Questions for the Chief of Staff

1. **Both fixes, or only one?** This spec does both: the proof without the hold and the repeat
   inside the test. Changing the proof alone would have made the failed run pass. The repeat alone
   would have repeated that run even though it hit the window. Confirm both, or name the one to
   keep.
2. **How many attempts?** This spec uses 3, which keeps the test under its 180 s timeout (one
   attempt takes a few seconds). Confirm 3 or give another number.
3. **Should the hold also start earlier?** Holding inside the `ResizeObserver` callback, right after
   `__held`, instead of in a `setTimeout(…, 0)`, could make the hold start before the key on
   every machine. It works only if Chromium sends the binding call before the task ends, which
   nobody has measured. Should the coder try it and keep it only if point 3 of "Evidence" shows
   fewer missed attempts, or leave it out (this spec leaves it out)?
4. **Is a missed attempt shown on a green run enough?** This spec writes the traces of missed
   attempts as `t.diagnostic` on a run that passes. Is that enough, or should the test fail when
   more than one attempt was needed on CI (which would bring back a flaky failure, but a louder
   one)?
