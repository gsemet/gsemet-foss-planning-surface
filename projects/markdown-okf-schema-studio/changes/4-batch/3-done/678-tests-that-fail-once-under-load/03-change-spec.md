# Fix the tests that fail once under load, at their cause

## Goal

On a loaded machine, `just check` and `just preflight` fail on one test at a time out of more than 8,000, a different one at each run, and each passes alone. A sound change then looks broken, and whoever prepares it reruns the gate or hands over without it.

After this change, each failure of the list below has a known cause, fixed in the test or in the product, or is listed with what was tried to reproduce it. No time limit is raised blindly, and no coverage is removed.

One cause is a product defect that readers can meet: on a busy machine, a line of a code block can lose its colours part of the way through.

## What the logs say

The code was read at `2ad92058`. The logs are in the planning project, under `changes/4-batch/3-done/675-page-own-scrolls-taken-back/work/gates/` unless said otherwise.

| # | Test | What failed | Log |
| --- | --- | --- | --- |
| 1 | `test/core/render/highlight.test.ts`, "colours tokens for a registered grammar" | `fn` and `main` are coloured, then `() { let x = 1; }` is one plain piece | `driver-check-r3.log`, `preflight-6cb2f62.log` |
| 2 | `test/host-memory/browserRenderWorker.test.ts`, "the browser worker renders as the in-process render does…" | the worker coloured `print(1)`, the in-process render left it plain | `preflight-6cb2f62.log` |
| 3 | `test/host/editLineEndings.test.ts`, "an autosave then a final save that writes nothing more…" | no answer yet: `0 !== 1` | `just-check-run2-unit.log` |
| 4 | `test/host/lifeReq.requirements.test.ts`, "renaming a file the render depends on…" | "the dependency rename renders the document again" is false | `driver-check2-fa84c0c3.log` |
| 5 | `test/host-web/webStudio.test.ts`, "setText with a new text replaces the document silently…" | "the page is given the new render" is false | `preflight-6cb2f62.log` |
| 6 | `test/node-services/renderWorker.test.ts`, "an abort stops the render at once…" | settled after 139.6 ms, the bound is 50 ms | `just-check-run3-unit.log` |
| 7 | `test/page/commentInContainerInChromium.test.ts`, "an image alone in a list item or first on its line…" | the click on Comment succeeded, then the box was not there for 30 s; the page had no selection and no Comment button left | `preflight2-6cb2f62.log` |
| 8 | `test/page/codeBlockRightMargin.test.ts`, "a file name does not widen its code block" | 30 s in the wait of `withPage` for `data-sphinx-preview-width` to be `margin`, before the body of the test | CI run 51473419657, attempt 2, job `visual` |
| 9 | gitleaks "missing" in the security scan | the scan of the VSIX said it is missing; the scans just before and just after, in the same run, used it | `preflight-6cb2f62.log`, from line 8691 |
| 10 | `test/build/checkMarkers.test.ts` | the process of the test file was killed by `SIGKILL` after 22.4 s, with no test reported | CI run 51446332533, attempt 1, artifact `reports-static-attempt-1`, `unit/tests-unit.xml` |

## What changes

### 1. The colours of a code block do not depend on the load (1 and 2)

**Cause, proved.** Shiki stops colouring a line after 500 ms of clock time (`tokenizeTimeLimit`, default in `@shikijs/primitive`) and returns the rest of the line as one plain piece, with no error. `tokenizeLines` in `src/core/render/highlight.ts` does not set this limit. The first line of a language is the slow one, because its patterns are prepared then. With the limit set to 1 ms, the line of test 1 gives exactly the output of the log.

The cut result also goes into `highlightCache`, so the block stays partly plain on later renders, until it leaves the cache.

**Change**, in `src/core/render/highlight.ts`:

- No clock decides the colours any more: the 500 ms limit is turned off (`tokenizeTimeLimit: 0`). The same text in the same language gets the same colours, however long the machine takes, and no partly coloured line can reach the cache.
- A fixed length bounds a very long line instead (owner's decision). A line longer than that length is shown whole, as plain text without colours. The other lines of the block keep theirs; the lines after it are coloured as if the long line were not there, so a comment or string it opens is not carried on.
- The length is one named constant. Shiki's `tokenizeMaxLineLength` does this, but it also leaves out a line of exactly the length it is given; the constant and the code say which side the boundary is on.

The coder proposes the length from measures: the time to colour one long line at several lengths, in a few of the bundled languages, slow ones included. The pull request gives the figures, the length chosen and why. For scale, a one-line TypeScript block of 22,400 characters took about 0.8 s with the clock limit and 1 s without it, and is fully coloured today. A line over the length, a minified file for example, loses the colours it has today.

Tests 1 and 2 keep their assertions. The change that readers can see is written in the same pull request:

- `SwRS-MDOKFSTUDIO-GFM-007` gets a scenario for each behaviour: colours that do not depend on time, and a line at, and just over, the length;
- `CHANGELOG.md` gets a line under `## Unreleased`, which names the length;
- the writing skill, `skills/writing-for-markdown-okf-schema-studio/SKILL.md`, names the length, because `AGENTS.md` asks for it when a limit of a rendered syntax changes.

### 2. The host tests wait for the result, not for a number of turns (3, 4 and 5)

**Cause, from reading the code.** These tests look at the result after a fixed wait, while the render is still running:

- `settle` in `test/host/hostHarness.ts` and in `test/host/lifeReqHarness.ts` runs 200 event-loop turns;
- `settleRender` in `test/host-web/harness.ts` sleeps 250 ms of real time, then runs 25 turns.

The logs do not exclude a missing answer in the product. The fix establishes it: with the wait on the condition, the answer must come. If it does not, the product is fixed.

**Change:**

- Test 3 waits, with the `until` of its harness, for the first answer (a `done` or a patch), then lets the host settle and still checks that there is exactly one.
- Test 4 waits, with `until`, for the render that follows the rename. "An unrelated rename starts no render" stays.
- Test 5 waits for the new render to reach the page. `test/host-web/harness.ts` gets a wait on a condition that fails with what the page was sent.
- The other callers of `settleRender`, in `webStudio.test.ts` and `webWorker.test.ts`, that expect something to arrive use that wait too: they have the same cause. A caller that checks that nothing arrives keeps a settling time.

### 3. The abort of a render is proved without a stopwatch (6)

**Cause.** The test compares a real duration to 50 ms. On a loaded machine the test's own thread can wait longer than that.

**Change.** The test proves what the bound stood for: the abort does not wait for the render. A worker that has received the render and never answers it is aborted; the render rejects as canceled, the thread is stopped, and the next render gets a fresh one. The file already has a stub worker (`stubWorker`). The abort of a real render, with its counters, stays; only its 50 ms assertion goes.

In `SwRS-MDOKFSTUDIO-WORK-057` and `SwRS-MDOKFSTUDIO-WORK-004`, the criterion "the abort settles in under 50 ms" is replaced by "the abort does not wait for the render" (decided). Their other criteria stay.

### 4. The comment box that did not open (7)

**Not proved.** The press reached the page, but the selection was gone and the box did not open.

Lead: the test does not wait for the picture `a.png` to load. A picture that loads between the selection and the press moves the page, and the press can land beside the button, which clears the selection. Another test of the same file already waits for the pictures.

The fix first shows which event removed the selection. If a reader can lose a selection this way while pressing Comment, `src/page/modules/commentCompose.ts` is fixed, with its requirement. If only the test can, the test waits for the page to be stable.

### 5. The page that was never ready (8)

**Not proved.** The wait is for the page script to start, so the content of the test is not in question. The failure says nothing about the page.

Leads, to confirm or drop:

- `withPage` writes the page without the byte order mark that `test/page/chromiumPage.ts` adds, because Chromium "may guess Windows-1252 for it under load";
- the wait polls at each drawn frame, and a starved browser may draw none.

`tableBreakout.test.ts` has the same wait, writes its page the same way, and timed out the same way once (`head-breakout-run1-timeout.log`). A cause found here is fixed in both.

Whatever the cause, a timeout of this wait in these two files now reports what the page held: errors, console messages, load state and the width attribute.

### 6. gitleaks says why it cannot run (9)

**Cause of the message, proved.** `installed_version` in `scripts/install_gitleaks.py` runs `gitleaks version` and returns nothing for four different cases: no file, a system error, no answer within 60 s, and a non-zero exit. `check` calls all of them "missing". The file was there. Which of the last three happened is not in the log.

**Change.** The four cases get four messages, with the system's error or the exit code. "is missing … run 'just dev'" is kept for a file that is not there. The scan still fails in all four cases: it never passes without a result. The 60 s limit does not change.

If the real cause is found, it is fixed. If not, it is listed as not reproduced, and the next failure will name it. `SwRS-MDOKFSTUDIO-DELIV-033` is updated.

### 7. The test file that was killed (10)

**Not proved.** This is no failed assertion: something killed the process.

Leads, to confirm or drop:

- The run is the first one on `main` with the time limit per test file (`7d73b50f`). `test/build/testFileLimit.test.ts` runs in the same suite. It starts runners with a 20 s limit that stop processes with `SIGKILL`, and its tests took 21.4 s and 21.2 s in that run. `stopTree` and `processesUnder` in `scripts/node-test.mjs`, and `kill` in that test, must be shown unable to reach a process they did not start, a reused process id included.
- The system of the CI machine killed the process for lack of memory.

If the runner or its test is the cause, it is fixed there, with a test. If not, the failure is listed with what was tried. `scripts/node-test.mjs` then prints the signal that ended a test file, which the console did not show.

### 8. The list in the pull request

The pull request body has one line per failure of the table: the cause, the fix, and the proof; or "not reproduced", with the number of runs, the load, and the leads dropped.

## Constraints

- No timeout or time bound is raised to make a test pass. Shiki's clock limit is not raised: a fixed length replaces it. No retry, and no sleep added in place of a wait on a state (rule 12 of `.agents/guidelines/ci.guidelines.md`).
- No test is removed, skipped or made to run alone. The suite does not run fewer files at once.
- An assertion that changes (test 6) is explained in the pull request, as section 3 of the constitution asks.
- No new dependency.

## Out of scope

- The other failures under load found in the same logs: time budgets of one to three seconds, the PlantUML JAR pipeline test, and 30 s and 60 s waits in other Chromium tests. They are the inbox item `other-timing-tests-that-fail-under-load`. The equality cases that differed only by missing colours have the cause of section 1 and are fixed by it.
- The time the gates take, and the order or sharing of the CI jobs.

## Evidence

"Under load" means: with 64 busy processes on the 16 logical processors of the Windows machine, the load already used for `test/shared/hangDump.ts`. The busy processes are stopped by their own ids. The number of runs is written in the proof.

- **C1**: A test makes the clock pass the limit while a line is coloured. The line still gets all its colours, and a second render gives the same result. The test fails on the code before this change.
- **C2**: A test shows that a line of exactly the chosen length is fully coloured, and that a line one character longer is plain, with its text whole and the lines around it still coloured. The pull request gives the measures behind the length, and the time to render a block with a line at the length and one far over it, before and after.
- **C3**: Tests 1 and 2 pass 20 times out of 20 under load, with their assertions unchanged.
- **C4**: Tests 3, 4 and 5 pass 20 times out of 20 under load. With the render made slower than the old wait, the old version of each fails and the new one passes.
- **C5**: Test 3 still fails when the host gives no answer, and when it gives two.
- **C6**: Test 6 passes 20 times out of 20 under load. It fails when the abort is made to wait for the render's answer.
- **C7**: For test 7, the event that removed the selection is named with a trace, and the test passes 20 times out of 20 under load; or the failure is listed as not reproduced.
- **C8**: For test 8, the cause is shown and the two files pass 20 times out of 20 under load; or the failure is listed as not reproduced. In both cases, a page whose script is blocked on purpose makes the wait fail with the state of the page.
- **C9**: `test/build/test_gitleaks_pin.py` covers the four cases of `installed_version`, each with its own message, and each makes the check fail.
- **C10**: For the killed test file, a test shows that the runner stops only the processes of its own tree; or the lead is dropped with the reason. A test file killed by a signal is reported with the name of the signal.
- **C11**: The names of the tests before and after are compared: none is missing, none is newly skipped.
- **C12**: `just check` passes on the rebased head, and the pull request CI is green at the same commit, on Linux (`static-unit`, `visual`) and on Windows (`static-windows-unit`).
- **C13**: The pull request body has the ten lines of section 8.
- **C14**: `GFM-007`, `CHANGELOG.md` and the writing skill give the same length as the code. `WORK-057` and `WORK-004` no longer hold the 50 ms criterion. `just requirements-lint` and `test/core/render/writingSkill.test.ts` pass.

## Questions for the Chief of Staff

None. The four earlier questions are answered in `02-answers.md`, and the answers are applied above.
