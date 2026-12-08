# checkbox-toggle waits for the page to show its render, not the host

## Goal

The real-window integration step `checkbox-toggle` fails now and then on CI while it waits for
its first checkbox render, and a rerun passes (`01-intent.md`). The owner wants one of two
outcomes: the step waits on a reliable render signal, or the cause of the slow first render is
found. Either way the scenario passes without reruns.

This CR has no `02-answers.md`: the only decisions are the ones of `01-intent.md`. Every choice
below that goes further is marked and repeated in the questions at the end.

## What the CI evidence shows

Two failures are on record; this specification rests on them, not on a guess.

1. **2026-11-11, run 43079731969 attempt 1, job `integration` (head 601e0bf1, PR #365).** The
   step ran out of its 180 s budget: `STEP TIMEOUT: checkbox-toggle did not finish within
   180000 ms; last progress marker: waiting for the first checkbox render`. At that head the
   marker covered two calls: `waitForRender` (a synchronous host check, bounded at 10 s, which
   cannot hang for 180 s) and an unbounded Playwright frame lookup. So the hang was in the frame
   lookup, the same hang CR 425 recorded as a Known issue of SwRS-MDOKFSTUDIO-BLOCK-058. Since
   then, fef0731e (2026-11-14) bounded each Playwright call of the lookup and split the marker
   (`looking for the first checkbox frame`), and 85be4287 (2026-11-26) looks only at
   `vscode-webview://` frames. That 180 s hang cannot come back as such.
2. **2026-12-04, run 47280337900 attempt 1, job `integration` on `main` (head f2fb635f).** The
   flake came back in a new form, 10.5 s after the step started, in the first
   `currentPreviewFrame` call: `Timed out waiting for the rendered Studio webview`. The host
   reported the render as ready (`phase` `ready`, version 1, request 2, checkboxes in the HTML),
   so `waitForCheckboxRender` returned. But the only Studio webview had no
   `#sphinx-myst-preview-content` in its outer frame and `null` for
   `data-sphinx-preview-document-id`, `-document-version` and `-request-id` in its inner frame:
   the page runtime (`startPreviewRuntime` in `src/page/runtime.ts`, which sets those attributes
   first) had not started 10 s later. The step before it was `open-at-line-studio` (part 1 of the
   trusted launch). Attempt 2 passed.

The cause: `waitForRender` in `test/integration/realInput/harness.ts` waits for the **host**
(`getActivePreviewForTests().phase === "ready"`, the build queue's state). It says nothing of the
**page**. The frame lookup then gives the page only the 10 s of `waitFor` to load and run. When
the first webview of the step loads slowly, the lookup fails even though nothing is wrong.

The product already has the signal the step lacks. `getActivePreviewForTests()` exposes
`webviewReady` (true once the page reported `previewReady` for the shown stage:
`preview.page.readyRequestId === preview.stage.requestId`, set in `onReady` of
`src/session/features/rendering.ts`) and `shownRequestId`. About twenty other integration
scenarios wait on `webviewReady` already (for example `test/integration/paletteMode.test.ts`,
`test/integration/blockMove.test.ts`), and `showsCurrentRender` / `waitForShownPreview` in
`test/integration/acceptance/support.ts` wait on `shownRequestId === requestId && webviewReady`
with a 30 s bound. `checkbox-toggle` does not.

The cause of the slow first page load itself (why one webview took more than 10 s to start its
runtime) is not proven by the logs: they show the state, not the time the page would have taken.
See "Out of scope" and question 3.

## What changes

### `test/integration/checkboxToggle.test.ts`

- `waitForCheckboxRender(document)` waits for the page as well as the host: for the active
  preview of `document`, `phase === "ready"`, `documentVersion === document.version`, the HTML
  holds `myst-checkbox` (as today), **and** `requestId !== undefined`,
  `shownRequestId === requestId` and `webviewReady === true`. This is the condition of
  `showsCurrentRender` in `test/integration/acceptance/support.ts`, plus the checkbox condition.
- Every call of `waitForCheckboxRender` in the step uses it: the first render after
  `COMMAND_ID` opens the side preview, and the renders after the first click, the undo and the
  table-cell click (four calls today). A render after a click can be applied as an in-place
  content patch, and `webviewReady` reads only `page.readyRequestId`, while a patched stage is
  recorded in `page.patchedRequestId` (`pageHasStage` in `src/session/features/pageDocument.ts`).
  The Driver checks in the real window whether `webviewReady` becomes true for a patched render.
  If it does not, the first call keeps the full condition and the later three use
  `shownRequestId === requestId` without `webviewReady`; the PR says which and why.
- The bound of the first wait: see question 2. The later waits keep the 10 s of `waitFor`.
- When the first wait times out, its error names what the host reports, so the next failure
  tells "the page never loaded" from "the page loaded and never said ready" from "the host never
  rendered": `phase`, `status`, `documentVersion` against `document.version`, `requestId`,
  `shownRequestId`, `webviewReady`, `htmlAssignments`, `panelActive`. The shape is the one of
  `previewState()` in `test/integration/acceptance/support.ts`; the Driver reuses it if the import
  boundaries allow it, else writes the same fields inline.
- The progress markers stay as they are (`waiting for the first checkbox render`, `looking for
  the first checkbox frame`): the wait is still the first render, it now means the page's.
- `currentPreviewFrame(page)` is unchanged: once the page said ready for the current stage, the
  lookup finds the frame in milliseconds, and its own 10 s bound and failure dump stay as the
  guard of a real lookup problem.

### `test/integration/realInput/harness.ts`

Unchanged by default. `waitForRender` has about 200 calls in 40 files; whether they all get the
page condition is question 1.

### A guard in `test/build/`

A new case (in a new `test/build/checkboxToggleRenderWait.test.ts`, or an existing build test of
the integration sources if one fits better) reads `test/integration/checkboxToggle.test.ts` at
the head under test and fails unless the render wait of the step checks `webviewReady` and
`shownRequestId`. It runs in `just check` (the `test:unit` glob of `package.json` includes
`out/test/build/**/*.test.js`). Its comment names this CR and the two CI runs above.

### Requirements

- `requirements/tiers/swrs/block-editing/SwRS-MDOKFSTUDIO-BLOCK-058.md`, "Known issues": the CR 425
  paragraph is updated to what is now true: the 180 s hang was in the frame lookup, which is
  bounded since fef0731e; the failure seen since (run 47280337900) was a page that had not started
  its runtime 10 s after the host's render was ready; the step now waits for the page to report
  ready for the current render before it looks for the frame. The paragraph says what is proven
  and what is not (the cause of the slow page load), per
  `requirements/guidelines/requirements.guidelines.md`. Whether the Known issue is closed in this
  CR is question 5.
- No normative change, no new SwRS, no `@implements_req` change; the `@tests_req` markers of
  `run()` (BLOCK-058 S3, S4) stay.
- `requirements/tiers/log.md`: a dated entry "checkbox-toggle waits for the page (CR <n>)":
  Changed (the Known issue of BLOCK-058), Sources: none (test-only change), Tests:
  `test/integration/checkboxToggle.test.ts` and the new build test.
- `just requirements-update` after the change.

### `test/shared/stressPlan.ts`

The comment of `checkbox-toggle` in `STRESS_SCENARIOS_BY_HOST.trusted` (CR 326) gains the second
failure form and this CR, in one line. The scenario stays in the default stress plan.

## Out of scope

- Any change in `src/`: the page load time, the webview creation, `getActivePreviewForTests`.
  The product already exposes the signal; this CR only waits on it.
- Finding why one Studio webview took more than 10 s to start its runtime on that CI run (the
  second half of the intent's "or"): the dumps cannot prove it. Question 3 asks whether the owner
  wants that measure in this CR or in a follow-up.
- The other 39 callers of the harness `waitForRender` (question 1).
- The step budget (180 s), the hang watchdog, the CI workflow and its jobs.
- `open-at-line-studio` or any other predecessor step's teardown.

## Evidence

- `just check` passes, the new build test with it (it fails on the current
  `checkboxToggle.test.ts`: the Driver shows that red run before the fix, in the PR).
- `just requirements-lint` and `just requirements-update` pass; `just preflight` passes (on
  Windows, its static and security stages; CI runs the rest).
- A heavy CI dispatch on the CR branch that loops the step:
  `gh workflow run ci.yml --ref <branch> -f heavy=true -f stress_scenarios=checkbox-toggle -f stress_repeat=<N>`,
  green, every round of `checkbox-toggle` passing, attempt 1, no rerun (per
  `test/shared/stressPlan.ts`: "A pass of N rounds is the evidence that a flake fix holds; a retry
  never is"). N: question 4.
- The same heavy run's `integration (1)` and `integration (2)` jobs green on attempt 1.
- The PR quotes the two CI failures above with their run IDs and says, in one sentence each, why
  the first cannot recur and why the second is now waited out.

## Questions for the Chief of Staff

1. **Scope of the fix.** Only `checkbox-toggle` (what this spec does, by the CR's title), or the
   harness `waitForRender` of `test/integration/realInput/harness.ts` too, so its 200 calls in 40
   files wait for the page? The wider change protects every step from the same race but touches
   many scenarios and their timing; it may be its own CR.
2. **Bound of the first wait.** The first render wait gives the page how long to report ready:
   the 10 s of `waitFor` (no more time, only a better signal and a better failure message), or
   30 s like `waitForShownPreview` of the acceptance tests (rides out a slow first page load)?
   The December failure would have passed with 30 s only if the page loaded within 30 s, which
   the logs cannot tell.
3. **The slow page load.** Should this CR also record, in the failure message or a trace, the
   time from the panel's creation to the page's `previewReady`, so a slow load is measured the
   next time; or is that a follow-up CR, or not wanted?
4. **Stress rounds.** How many rounds of `checkbox-toggle` alone make the proof: the default 11,
   or more (up to 100; one round takes about 2 s plus the window setup)?
5. **The Known issue of BLOCK-058.** If the stress run is green, close it in this CR (remove the
   line or turn it into a verification note), or keep it open until the step has stayed green on
   `main` for a while?
