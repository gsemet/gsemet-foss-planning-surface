# Fix the other timing tests that fail under load, at their cause

## Goal

On a busy machine, `just check` still fails on tests that pass alone. A sound change then looks broken, and whoever prepares it reruns the gate or hands over without it.

`tests-that-fail-once-under-load` (merged as PR 801, commit `de52a4cf`) fixed a first list of ten. This change does the same for the other timing failures found in the gate logs of batch-16. A test waits for the result it checks, or measures the work itself; it no longer depends on how busy the machine is. A failure that cannot be reproduced is listed as such.

## What the logs say

The code was read at `ab2b3c5a`. The logs are in the planning project, under `changes/4-batch/3-done/<CR folder>/work/`, mostly in `gates/`. The first column of the logs is the number of the CR.

### To fix

| # | Test | What failed | Logs |
| --- | --- | --- | --- |
| 1 | `test/core/render/disallowedHtml.test.ts`, "100 000 characters of unclosed tags stay linear…" | 4,599 ms, limit 3,000 | 669 `check-head2.log` |
| 2 | `test/core/render/linearScans.test.ts`, "240,000 tag starts…" and "a comment thread beside 25,000 `<details>`…" | 1,025 ms, limit 1,000; 3,098 ms, limit 3,000 | 669 `check-head2.log` |
| 3 | `test/core/render/plantUmlJarIncludes.test.ts`, "a long hostile line is checked in linear time" | 1,148 ms and 1,432 ms, limit 1,000 | 670 `check-final.log`, 676 `just-check-run2.log` |
| 4 | `test/security/html-policy.test.ts`, "removes tens of thousands of siblings in linear time" | 2,999 ms, limit 2,000 | 676 `just-check.log` |
| 5 | `test/core/render/diagReq.jar.requirements.test.ts`, "the JAR pipeline runs one process per diagram…" | "the third diagram waits while 2 processes run" | 662 `check-r3.log`, 668 `preflight.log`, 669 `check-head2.log` |
| 6 | `test/host/previewTiming.test.ts`, "renders wait while the page has an inline editor open…" | "the deferred render arrives once the editor closed" | 676 `check-11fe5be6.log` |
| 7 | `test/site/cfmSpec.browser.test.ts`, "the examples are displayed in the Cream theme…" | example 1: "the thread t_1a2b3c4d has no highlight on the page" | 669 `check-head2.log` |
| 8 | `test/page/standaloneEnginesInChromium.test.ts` (mermaid), `standaloneFrameInChromium.test.ts` ("the frame reports…"), `standaloneThemeInChromium.test.ts` ("the same frame shows the light theme…") | each over its limit of 180 s | 669 `check-head2.log` |
| 9 | `test/page/commentRestyle.test.ts`, "saving one comment on a large git-tracked document…" and "replying to a thread of a large document…" | 30 s in the wait of `openPage` for `data-sphinx-preview-width` | 666 `preflight-3a1fa957.log`, 672 `ci-static-1.log` |
| 10 | `test/page/drawioPage.test.ts` ("a page number out of range…"), `test/page/modules/imageRetarget.test.ts` ("another picture of a found target's markers…"), `test/page/excalidrawPage.test.ts` ("when the drawer script is missing…") | 60 s in the wait for a figure's state; for the third, the log gives only its duration, 60.7 s | 672 `ci-static.log`, 676 `check-11fe5be6.log`, 667 `preflight.log` |
| 11 | `test/page/commentInContainerInChromium.test.ts`, "a selection that ends or starts inside an autolink…" | over its limit of 120 s | 669 `check-head2.log` |
| 12 | `editEqualityInChromium.test.ts` in `test/page/` and `test/host-web/`: cases of "math", "included files", "diagnostics" | over their limits of 120 s or 180 s | 676 `just-check.log`, 669 `check-head2.log` |
| 13 | `test/build/testFileLimit.test.ts`, "a test file over its time limit is stopped…" | the runner had not ended when the test gave up, after 120 s | 676 `just-check.log` |

### Expected to be fixed already by `de52a4cf`

These have a cause that commit removed. This change only runs them for proof (C9):

- colours lost on a busy machine: `renderReq.coreRows.requirements.test.ts` ("body source lines stay absolute…", where `type: finding` was found because it had lost its colours), `renderReq.codeBlocks.requirements.test.ts` ("the leading word of the fence label…"), `test/host-web/commentThenEditInChromium.test.ts`, and the equality cases that differed only by colours;
- a final save read before its answer: `test/host/editLineEndings.test.ts`, "a final save with a real change in a CR LF file…";
- a page written without the byte order mark: `test/page/tableBreakout.test.ts`, "Auto measures a table again…".

## What changes

### 1. A test of linear work measures the work, not the clock on the wall (1 to 4)

**Cause.** These tests compare elapsed time to a limit. Elapsed time includes the time the test spends waiting for a processor or for the disk.

A probe on the owner's machine, already busy with other work, shows the difference:

| Test | Elapsed | Processor time of the thread |
| --- | --- | --- |
| "removes tens of thousands of siblings…", 16 busy processes added | 668 ms | 78 ms |
| "a long hostile line…", 16 busy processes added | 1,194 ms | 16 ms |
| "65 distinct included files are refused…", none added | 29,657 ms | 235 ms |

There is no later result to wait for here: the work is one computation, and its cost is what the test checks.

**Change**, subject to question 1:

- The limit applies to the processor time of the test's thread (`process.threadCpuUsage()`, in Node.js 24). The limits keep their values.
- `within` in `test/shared/hostileInputs.ts` measures that way, and gets a form for asynchronous work. `quickly` in `linearScans.test.ts` and the hand-written measures use it. The failure message gives both times.
- Work done in another thread or process is not counted by this measure. The helper's comment says so, and no test of such work uses it.
- The other tests that compare a computation to a limit in elapsed time have the same cause and change with it: `bareAddresses.test.ts`, `bareUrlAutolink.test.ts`, `patternGuard.test.ts`, `anchoring.test.ts`, `inFileThreads.test.ts`, the 20 s limit in `plantUmlJarIncludes.test.ts`, and the callers of `within` (`inlineThread.test.ts`, `blankRuns.test.ts`, `svgSanitizer.test.ts`).

### 2. A test that proves "it did not wait for the timeout" shows it without a stopwatch

The same kind of limit is used for another purpose in `diagReq.jar.requirements.test.ts` (1,000 ms), `test/core/preview/flushWait.test.ts` (500 ms), `test/build/workbenchFocusDump.test.ts` (1,000 ms) and `test/build/realWindowTrace.test.ts` (4,000 ms). Only the first is in a test that failed.

Each proves the same thing by a state or by a controlled clock: the result arrives although the longer timeout has not fired.

### 3. The JAR pipeline test waits for the processes to start (5)

**Cause, from reading the code.** `settle` in this file sleeps 50 ms. The renderer first reads the JAR's file data, so on a busy machine the two processes may not have started yet.

**Change.** The test waits until two processes have started, then until the third has, on a condition that says on failure what had started. "At most 2 at once" stays proved by `peak`, which counts at every start, and by the check that the third has not started before one finishes.

### 4. The host tests that expect a message wait for it (6)

**Cause, from reading the code.** `settle` in `test/host/hostHarness.ts` runs 200 turns of the event loop; the render can need more. PR 801 fixed the same cause in two other files.

**Change.** The test waits with the harness's `until` for the patch, then lets the host settle and still checks that there is exactly one. The other tests in `test/host/` that expect something to arrive after `settle()` do the same. A test that checks that nothing arrives keeps its settling time.

If the message never comes, the product is at fault: see section 8.

### 5. The CFM display check waits for the highlight (7)

**Cause, from reading the code.** `checkDisplayed` in `test/site/cfmCapture.ts` reads the highlights once, as soon as the page reports that it is ready. The threads can be placed later.

**Change.** It waits for the state it checks: the highlight of each expected thread, and the stated target and frames. An example whose thread has no highlight still fails with the same message, naming the example. The site build uses the same function and gets the same wait.

### 6. The standalone page tests build their assets before the first test (8)

**Lead, strong.** The three failures are each on the first test of their file that needs the built assets. `builtAssets()` in `test/page/standaloneFrameHarness.ts` runs a whole `esbuild.mjs` build inside that test, so the build uses up the test's 180 s.

**Change.** The build runs in a `before` hook, outside the time of any test. The limits of the tests do not change. The coder first measures the build's share of the time, and drops the lead if it is small.

### 7. The pages that were never ready, and the long Chromium tests (9 to 13)

**Not proved.** For each, the fix first shows the cause.

- **9 and 10.** `commentRestyle.test.ts` and `openPreviewPage` in `test/page/chartPage.ts` still write their page without the byte order mark. Chromium can then guess the wrong character set, and the page script does not run. They write it with `writePageFile` of `test/page/pageWait.ts`, as do `alignedFloatLayout.test.ts` and `imageRetarget.test.ts`, which write a page themselves. Whatever the cause, a timeout of these waits now reports what the page held: errors, console messages, load state, and the state of each figure.
- **11 and 12.** The logs say only that the test ran out of time, not what it was waiting for. The coder finds the step that takes the time. A wait on time, or setup work counted in the test, is fixed. If each step only runs slowly on a starved machine, the test is listed as such.
- **13.** The runner had named both overdue files but had not ended after 120 s. The coder shows what it was waiting for, starting with the process lists it reads through PowerShell on Windows. The test must still fail when the runner stops nothing.

### 8. Product defects found on the way

This change is about tests. A product defect that shows up is fixed here if it is small, with its test and its requirement; otherwise it is reported to the Chief of Staff with its evidence.

### 9. Requirements

Two requirements give a limit in seconds that these tests check: `SwRS-MDOKFSTUDIO-GFM-013`, scenario S7 (under 1 s), and `SwRS-MDOKFSTUDIO-REVIEW-021`, scenario S7 (under 5 seconds). If question 1 is answered yes, they say that the time is processor time. The values stay.

A `@tests_req` marker moves with its test. `CHANGELOG.md` gets no line, unless a product defect is fixed.

### 10. The list in the pull request

The body has one line per row of the first table: the cause, the fix and the proof; or "not reproduced", with the number of runs, the load, and the leads dropped.

## Constraints

- No time limit is raised, no retry is added, and no sleep replaces a wait on a state (rule 12 of `.agents/guidelines/ci.guidelines.md`).
- No test is removed, skipped or made to run alone. The suite does not run fewer files at once.
- An assertion that changes is explained in the pull request (constitution, section 3).
- No new dependency.
- **The load stays moderate**, because 128 busy processes slowed the owner's PC. A proof adds at most 8 busy processes, half of the 16 logical processors, for one short series at a time. They are stopped by their own ids. The main proof is a delay put in on purpose, which needs no load.

## Out of scope

- The `MaxListenersExceededWarning` that makes a test of `testFileLimit.test.ts` fail in 678 `check-r3.log`: inbox item `test-reporter-maxlisteners-warning`.
- The failures of `cfmSpec.browser.test.ts` with "`out/embed/host/` is not built": a missing build, not a timing.
- C# lines that are slow to colour: inbox item `csharp-hostile-line-colouring-takes-a-minute`.
- "the host thread stays free while a worker renders" in `renderWorker.test.ts`: it compares two measured times, not a fixed limit, and is not in the failures found.
- The tests that run in a real VS Code window, and the time the gates take.

## Evidence

"Under load" means at most 8 busy processes added, as said in the constraints. Each proof gives the number of runs and the load.

- **C1**: For rows 1 to 4, a pause longer than the limit that uses no processor time, put inside the measure, makes the old test fail and the new one pass.
- **C2**: Each test file changed by section 1 still catches slow code: with work added that uses more processor time than the limit, its test fails. For rows 1 to 4, this is shown with a scan that reads its input again and again, put back in the product code for the proof.
- **C3**: For each test of section 2, making the code wait for the longer timeout makes the test fail. A slow machine, simulated by a delay longer than the old limit, does not.
- **C4**: With the read of the JAR's file data delayed beyond 50 ms, the old test of row 5 fails and the new one passes. The new one fails when three processes are allowed at once.
- **C5**: With the render slowed beyond 200 turns, the old test of row 6 fails and the new one passes. It still fails when no patch comes, and when two come.
- **C6**: With the placing of the threads delayed, the old check of row 7 fails and the new one passes. The existing cases of that test, a thread with no highlight and a wrong number of frames, still fail and name the example.
- **C7**: For row 8, the time of the asset build is given, idle and under load, and the build is no longer counted in the time of a test; or the lead is dropped with its figures.
- **C8**: For rows 9 to 13, each cause is shown and fixed, or the failure is listed as not reproduced or as only slow, with what was tried. For rows 9 and 10, a page whose script is blocked on purpose makes the wait fail with the state of the page.
- **C9**: Under load, the tests of rows 1 to 7 and the tests "expected to be fixed already" pass 20 times out of 20. The Chromium tests of rows 8 to 12 and the test of row 13 pass 5 times out of 5, or are listed under C8.
- **C10**: The names of the tests before and after are compared: none is missing, none is newly skipped. No limit in the changed tests is higher than before.
- **C11**: `just check` passes on the rebased head, and the pull request CI is green at the same commit, on Linux (`static-unit`, `visual`, `equality`) and on Windows (`static-windows-unit`).
- **C12**: The pull request body has the thirteen lines of section 10.
- **C13**: `GFM-013` and `REVIEW-021` say what their tests measure, and `just requirements-lint` passes.

## Questions for the Chief of Staff

1. The answers say that a test waits for its result instead of a time budget. For the tests of section 1 there is nothing to wait for: the cost is the result. May they keep their limits, measured in processor time instead of elapsed time, and may `GFM-013` and `REVIEW-021` say so? Recommended: yes. The other way is to count the characters read, which needs counters in the product code.
