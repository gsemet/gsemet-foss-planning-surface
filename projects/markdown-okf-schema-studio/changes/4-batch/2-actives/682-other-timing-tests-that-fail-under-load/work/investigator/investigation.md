# CR-682 investigation (code at ab2b3c5a, read only)
Smallest change, tests only unless a product cause shows: rows 1-4 processor time of the test thread; spec §2 controlled clock or state;
rows 5-7 wait on a condition, then the same assertion; row 8 build in a `before` hook; rows 9-10 byte order mark and page state on a timeout;
rows 11-13 step diagnostics first, and a fix only for a cause they show.
Questions for the user: none
Risks:
- R1 A failing JAR test hangs its whole file
- R2 Processor time still grows under load
- R3 Rows 9-13: causes not proved
- R4 Script pages without a byte order mark outside the specification
- R5 Stated times left in TRUST-009 and DIAG-048
- R6 Negative CFM examples wait out the bound
- R7 The settle pattern is wider than row 6
- R8 Mocked timers and the waits that use them
- R9 Row 8 keeps three concurrent builds

## Files and entry points

### Rows 1-4 and the other elapsed measures (spec §1)
- `test/shared/hostileInputs.ts` `within(limit, run)`: `Date.now()`. Change it here and add the async form. Callers: `inFileThreads.test.ts`, `inlineThread.test.ts`, `blankRuns.test.ts`, `svgSanitizer.test.ts`.
- `test/core/render/linearScans.test.ts` `quickly(run, limit=1000)` (one caller passes 3000, with a comment about a busy machine to update).
- Hand-written measures: `disallowedHtml.test.ts` ~318-333 (two, 3000), `plantUmlJarIncludes.test.ts` ~371-376 (1000) and ~456 (20000), `html-policy.test.ts` ~146-152 (2000), `bareAddresses.test.ts:115`, `bareUrlAutolink.test.ts:152,158,164`, `patternGuard.test.ts:45`, `anchoring.test.ts` ~222 (5000), `inFileThreads.test.ts` ~491 (10000).
- All run the measured code in the test thread (no render worker), so `process.threadCpuUsage()` counts it. It exists on Node 24.22.2. File reads in the libuv pool are not counted: that goes in the helper's comment.
- One helper (sync and async) that returns processor and elapsed time covers every site. Failure message: both times and the limit.

### §2 no stopwatch
- `core/preview/flushWait.test.ts` (500 ms): `src/core/preview/flushWait.ts` uses `Date.now()` and `setTimeout`, so mock both.
- `build/workbenchFocusDump.test.ts` (1000 ms): mock `setTimeout`, tick the bound, check the promise has resolved, keep the message assertion.
- `build/realWindowTrace.test.ts` (4000 ms): same, the bound is in `test/shared/hangWatchdog.ts` `withTimeout` (it also awaits a hang report before rejecting, so tick, then let turns run).
- `diagReq.jar.requirements.test.ts:111` (1000 ms): fake runner; the point is "no wait on the 30 s process timeout". Mocked `setTimeout` never ticked and the render resolving shows it.

### Row 5 `diagReq.jar.requirements.test.ts` "the third diagram waits"
- `settle = wait(50)`; the renderer stats the JAR through the file port (`plantUmlRenderer.ts:98`) before it takes a slot and starts.
- Wait until `started.length >= 2` with a bounded deadline whose message prints `started`, then a few turns, then the same `deepEqual`. Same for the third after `finish("b")`. Keep `peak`.
- Fault point for C4: `hostOf(runner)` returns `{ processes, files: nodeFiles }`; a probe passes a `files.stat` that waits.

### Row 6 `test/host/previewTiming.test.ts` ~370-401 (spec §4)
- `await host.settle()` (200 turns, `hostHarness.ts`) then `patches.length === 1`. Add `await host.until(...)` for the first patch before `settle()`.

### Row 7 `test/site/cfmCapture.ts` `checkDisplayed` (spec §5)
- `waitUntilShown` covers content, diagrams, images, two frames. Threads come in a later `previewComments` message, and no page attribute says they are placed.
- Smallest: a bounded wait for the expected highlight, target and frame count, a timeout swallowed, then the existing assertions with their messages.
- Also used by the site build (`test/site/cfmSpec.ts` ~161). The test file runs in `test:viewer-graph`.

### Row 8 `test/page/standaloneFrameHarness.ts` `builtAssets()`
- A synchronous whole `esbuild.mjs` run, started lazily inside the first test of each of the 3 files. Add `before(() => builtAssets())`. Limits unchanged.
- The 669 log shows first tests of 191-233 s against 4-40 s for later ones; it does not split build from test. Measure that first (C7).

### Row 9 `test/page/commentRestyle.test.ts` `openPage` (lines 71-151)
- Writes with `fs.writeFileSync` (line 108), no byte order mark, no `watchPage`, then waits 30 s for `data-sphinx-preview-width`. Use `writePageFile` and `watchPage` from `test/page/pageWait.ts`.
- `waitForWidthMode` reports ready state, character set, width attribute and console. The spec also wants each figure's state: add it there.
- Code shows: the page is exposed to the charset guess fixed in de52a4cf. Code and logs cannot show: that the guess happened in 666/672 (no page state was printed; reruns pass in 3-7 s).

### Row 10 drawio, excalidraw, imageRetarget
- All three open pages through `test/page/chartPage.ts` `openPreviewPage`, which writes without the mark (line 246). It collects `problems`, but the tests assert them after the waits, so a timeout prints nothing. Fix in this helper; it serves about 17 files.
- `alignedFloatLayout.test.ts:172` writes the same way. The rewrite in `imageRetarget.test.ts` ~322 keeps the mark (harmless).
- Code shows: all three waits need `preview.js` to run (it sets every diagram state), and the pages carry no mark. Cannot show: that it did not run. `preflight.log` of 667 has no error text for the excalidraw failure (2.9 s then 60.7 s), so not even which of the three variants failed.

### Row 11 `commentInContainerInChromium.test.ts` autolink (~379-394, 120 s)
- Code shows: 4 `commentBetween` calls, each launching its own Chromium: 4 launches, 8 page loads, 8 renders in one budget, more than its single-selection neighbours. Every inner wait has its own 30 s limit and message, and none fired (146.5 s).
- Cannot show: which step was slow. Consistent with "only slow". Candidate: one browser for the test; print step times on failure.

### Row 12 `test/page/editEqualityInChromium.test.ts` and `test/host-web/editEqualityInChromium.test.ts`
- Page case (120 s): 3 renders, 3 pages, threads, 2 patches, edit toggles. Host-web case (180 s): 3 browser contexts. Several steps have no limit of their own (`drawn`/`frames` double frame wait, `setText`, `__start`, `stateOf`).
- 676 log, page: all failures are the 120 s limit, in "included files" and "diagnostics"; rerun alone they pass at 3-25 s per case, 3 to 5 times slower than "math" by nature (long documents).
- 676 log, host-web math: rerun-studio-math.log has three consecutive cases ending at exactly 180 s after cases of 8-20 s, followed by cases of 8-9 s; the next rerun passes the three in 8-9 s. This points to a step that stalls, not uniform slowness. The log cannot say which step.
- The host-web "constructs" failures at about 28 s are code colour differences (the group expected fixed by de52a4cf).
- Smallest first step: name each step, give each untimed wait a bound below the case limit with that name (or keep the last step and print it on abort; check that the output survives a node:test timeout).

### Row 13 `test/build/testFileLimit.test.ts`
- `runSuite` gives up after 120 s without `close`. `scripts/node-test.mjs` `stopOverdueFiles` runs, per overdue file, a synchronous PowerShell CIM query then `taskkill`, none with a timeout.
- 676: both "still running" lines were printed, then `no end`; the test took 207.7 s and its neighbour 22.6 s on a saturated machine.
- Code shows: what was left after the second message (second `taskkill`, end of the child `node --test`, pipe close). Cannot show which. May be only slow.
- Candidate: time-stamped lines around the query and the kill, printed by the failure; one CIM query per check for all overdue files. The test must still fail when the runner stops nothing.

### §8, §9
- `requirements/tiers/swrs/gfm/SwRS-MDOKFSTUDIO-GFM-013.md` S7 (~111-118) and `review/SwRS-MDOKFSTUDIO-REVIEW-021.md` S7 (~97-101): say processor time. Then `just requirements-update` and a log entry.

## Values derived from what changes
No limit and no size changes; the clock and the waits do.
- Messages "took X ms" (`within`, `quickly`, hand-written): all gain both times.
- Comments that justify a limit by a busy machine (`linearScans.test.ts`), and the `wait(50)` comment.
- Requirement wording "under 1 s" / "under 5 seconds" (GFM-013, REVIEW-021; also R5).
- 200 settle turns: every "expected something" assertion after `settle()` depends on it (R7).

## Risks

### R1 A failing JAR test hangs its whole file
`activeRenders` in `plantUmlRenderer.ts` is module state that `clearPlantUmlCacheForTests` does not reset. If the assertion fails while processes are held, their slots stay taken and the next test waits until the 1800 s file limit (seen in 669). Release the held runs in a `finally`.

### R2 Processor time still grows under load
A busy sibling hardware thread and clock scaling raise CPU time; Windows counts it in steps of about 15.6 ms. Rows 1-2 failed close to their limit (1,025/1,000; 3,098/3,000 elapsed). Measure processor time idle and loaded, and report the margin. The limits stay.

### R3 Rows 9-13: causes not proved
The mark is a sound fix for an exposure in rows 9-10, not a proof. Rows 11-13 may end as "not reproduced" or "only slow"; the spec allows that in C8. Do not call them fixed without a reproduction.

### R4 Script pages without a byte order mark outside the specification
`codeBlockBreakout.test.ts:124`, `svgBreakout.test.ts:52`, `coreReq.direction.requirements.test.ts:48` write the same way (the first two wait on the width attribute). Same one-line change; add them or say why not.

### R5 Stated times left in TRUST-009 and DIAG-048
TRUST-009 ("in well under a second", row 4) and DIAG-048 ("linear time (well under a second)", row 3) also state a time now measured as processor time. Spec §9 names only two requirements. Smallest: same wording in all four. Also, no test carries a REVIEW-021#S7 marker: the T45 cost test is marked REVIEW-020#S6/S8.

### R6 Negative CFM examples wait out the bound
The three failing-by-design cases in `cfmSpec.browser.test.ts` (~232-236) will each wait the whole bound. Keep it well under the file's time, without going so short that a slow thread placement fails again.

### R7 The settle pattern is wider than row 6
Spec §4 includes the other `test/host` tests that expect something after `settle()`: `previewTiming.test.ts` (~107, 181, 219, 257, 274, 299, 315, 343, 361, helper `renderFrom` ~479-491, ~530), `editLineEndings.test.ts` ~150, `fmtableReq.requirements.test.ts` (7 sites), `contentPatchDelta.test.ts` ~41, `pageMessageWaitsForShow.test.ts` ~61, `openAtLine.test.ts` ~103, `studioLine.test.ts` ~160, `trustReq.requirements.test.ts` ~32. Tests expecting nothing keep `settle()`. `test/session` has a 20-turn `settle()` with the same pattern, outside the spec.

### R8 Mocked timers and the waits that use them
Host tests already mock `setTimeout`; `until` counts turns and wall time, keep it. In the JAR test, mocking `setTimeout` for the §2 check would freeze a `wait()` based row 5 condition: poll with `setImmediate` and file turns there.

### R9 Row 8 keeps three concurrent builds
The hook takes the build out of the 180 s limit; the three files still build at once. If the build proves a small share (C7), drop this lead as spec §6 says.

## Questions for the user
None.

## Evidence plan
Kind: test reliability, plus wording of requirements. Nothing to see on screen, so no screenshot: the evidence is test output. Start with `just dev` (fresh worktree). Probes are temporary edits, reverted, never committed. Main proof: a delay or fault put in on purpose, with no load. Run "before" on the base code, "after" on the branch.

| # | Before | After |
|---|--------|-------|
| C1 | rows 1-4: `Atomics.wait` longer than the limit inside the measure: fails | passes |
| C2 | | each changed measure fails on a busy loop over the limit; rows 1-4 with a rescanning loop put in the product scan |
| C3 | | §2 tests: a longer product timeout fails them; a delay beyond the old limit does not |
| C4 | `files.stat` delayed over 50 ms: fails | passes; still fails with 3 slots |
| C5 | patch delayed by more than 200 turns: fails | passes; still fails with no patch and with two |
| C6 | thread placing delayed: fails | passes; the three negative cases still fail and name the example |
| C7 | time `builtAssets()` idle and loaded | shown outside the limit, or lead dropped |
| C8 | rows 9-10: a page script made to fail | the timeout prints errors, console, load state, figure states; rows 11-13: the failure names the step, or listed with what was tried |

- C9: rows 1-7 and the "expected fixed" tests 20/20, rows 8-13 5/5, with at most 8 busy processes (half of 16 logical processors), one short series at a time, each stopped by its own id. Host-web needs `npm run bundle && npm run bundle:web-host`. For rows 11-12, keep the full step output of any stall.
- C10: compare test names in `out/reports/*/tests-*.xml` before and after (none gone or newly skipped); read the diff for timeout values.
- C11: `just check` on the rebased head, then PR CI green at the same commit (Linux and Windows jobs).
- C12: PR body with one line per row. C13: the requirement wording and `just requirements-lint`.

Cannot be shown: the original cause of rows 9-13 unless reproduced; that no timing test will fail again; CI behaviour before the PR runs.

No test, build or check was run for this investigation.
