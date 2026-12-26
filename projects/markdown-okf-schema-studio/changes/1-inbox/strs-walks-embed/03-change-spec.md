# Use case walks: the embed area, Tested by and Accepted by

## Goal

On the published requirements site, every path of the embed use case (a web application shows and edits a Markdown file with the Studio) shows a test under "Tested by" and a test under "Accepted by". Today its 4 paths have an "Accepted by" and no "Tested by".

The walks already exist, twice: on a test page, and in the sample application that uses the packed package. Neither set proves every step. This change completes both sets, then marks them.

The product does not change: nothing under `src/` or `examples/` is edited, and no test file is added.

This change comes after `strs-walks-trust` (CR-697), which writes the rules of the series in the project guidelines.

## Words

- **Path**: one declared way through a use case, `S1`, `S2`..., in the `scenarios:` of a StRS.
- **Walk**: a test that goes through every step of a path, in order, and checks its final result.
- **Tested by**: a walk marked `@tests_req <StRS-ID>#S<n>`, outside `test/integration/`.
- **Accepted by**: a walk marked `@accepts_req <StRS-ID>#S<n>`, in real VS Code, or on the product itself when the product is not the editor. For this use case, the product runs in Chromium.
- **Test-page walks**: `test/host-web/studioInChromium.test.ts`. A page of the test calls `createStudio` from the web host built at the head, over files in memory.
- **Packed walks**: scenarios 4, 5, 7 and 11 of `test/embed/editing.test.ts`. The sample application `examples/embed-vite/`, built by Vite against the packed package, runs the Studio under the desktop application's content policy.

## Decisions

They come from the grill of the parent item and of the series. All are the owner's, except those marked "Griller".

| Decision | What it means here |
| --- | --- |
| Every declared path, both columns | The 4 paths of `StRS-MDOKFSTUDIO-EMBED-001`, the only use case of the area. |
| A use case that cannot be tested takes a waiver, agreed by the owner one by one; slow or expensive is no reason | None is planned. |
| One change per product scope (strs-acceptance-Q1) | Only the `embed` scope is walked here. |
| A path that goes through the host is "Tested by" the real host logic in memory (Q2) | The test-page walks. They run the real web host and its session, over files in memory. |
| Existing partial tests are completed first; new tests for the gaps only; SwRS markers kept (Q3) | The 8 existing walks are completed in place. A SwRS marker moves only when it names the wrong scenario (section 3). |
| CI unchanged (Q4) | No job or trigger changes. |
| Strict marker rule unchanged (2026-11-26) | Section 1 says what the reader does and what the application does. |
| One test may carry both markers when it runs on the product itself (walks-trust-Q2, walks-delivery-Q1) | The test-page walks take `@tests_req` and keep their `@accepts_req`. The text of the use case names both sets as its acceptance. |
| Any other exception to the strict marker rule goes to the owner | None is needed. |
| The waiver shows at the final coverage-mode switch (walks-trust-Q1) | Nothing about the waiver is built here. |
| A walk may run over a simulated VS Code window (walks-workspace-Q2) | Not used: no VS Code in this use case. |
| The walks of the series run by `test:walks`, in the job `visual-3`, not in `test:breakout` of `visual` (Griller) | This change adds no file to `test/walks/`. Where the existing test-page walks run is question 1. |
| Acts outside the page and states set before the walk are simulated inputs (Griller) | The application's own acts, section 1. |
| Running batch: batch-16. Spec critic: no | |

The walk bench of CR-697 (`test/walks/bench.ts`) is not used. It plays VS Code, which can save and can be untrusted. The product here is another host, `createWebHost`, with its own page: a sandboxed frame.

## State at `98d52a9f`

| Path of `StRS-MDOKFSTUDIO-EMBED-001` | Tested by | Accepted by | What the present walks do not prove |
| --- | --- | --- | --- |
| S1, open, edit, report the change and undo | none | both sets | The reader leaves the text box by a scripted `blur()`, not by a key or a click. |
| S2, the application sets a text during an edit | none | both sets | Packed: that the application's text is still shown after the undo attempt. |
| S3, change the mode at run time | none | both sets | Both: that the typed text was not already written when the mode changes. Packed: a comment in limited mode; in read-only mode, that the Edit button is absent and that a click on the checkbox changes nothing. |
| S4, dispose, then create a new Studio | none | both sets | Both: that the typed text was not already written when dispose is called, and that the session is gone. Packed: the test clicks the application's Dispose button, and that click alone makes the open block save. |

The area has 26 SwRS, all `proposed` like the StRS, with 96 scenarios. Each scenario has a test marker.

## What changes

### 1. Who acts in a walk

This applies to the 8 walks.

- **The reader** acts only in the frame of the Studio, by real clicks and key presses. Three scripted acts are replaced:

  | Today | Becomes |
  | --- | --- |
  | `fill` on the text box | Select its text and type over it with the keyboard. |
  | `blur()` from a script (`leaveTextBox`) | Press Ctrl+Enter, the "done" key of the block editor. |
  | A text selection made by a script (`selectWord`) | Double-click the word. |

- **The application** is played by the test. It acts only through the public API (`createStudio`, then `setText`, `setMode` and `dispose` of the instance) or through the sample's own controls. It learns the result only from `onChange` and its own page.
- No walk posts a page message, reads or calls the session, or fakes an answer.

**The state "typed and not yet written" (S3 and S4).** The Studio saves an open block 400 ms after the last key, or when the block loses the focus. The walk therefore:

- calls `setMode("limited")` or `dispose()` on the instance, without moving the focus out of the frame, as the packed S2 walk already does for `setText`;
- reads what the application had heard, in the same call, just before: the typed text is not there;
- reads it again when the promise resolves: the typed text is the last one.

If a slow machine let the autosave go first, the walk types another text and tries again, a few times at most, then fails with that reason. It never slows or replaces the page's clock.

### 2. The walks

Present assertions stay. A walk covers the steps of its path. It does not have to cover the `Option` lines, which the SwRS tests check.

| Path | The walk, in both sets |
| --- | --- |
| S1 | The application creates the Studio: the text is shown and nothing is reported. The reader turns edit mode on and edits a block: the whole text is reported. A second edit is a second report. The reader leaves the block and presses Ctrl+Z, then Ctrl+Y: the application has the undone text, then the redone one. |
| S2 | A block is being edited. The application sets a text that changes this block: the typing stays and a notice offers Reload. The reader clicks Reload: the application's text is shown, the editor is closed and nothing is reported. Ctrl+Z changes nothing, and the application's text is still shown. |
| S3 | A block holds a typed text, not yet written. The application sets the mode to limited: the text is reported before the call resolves, the editor closes and the Edit button goes. The reader ticks a task, then comments a word: each is reported, and the comment names the user the application gave. The application sets read-only: there is still no Edit button. The E key, a click on a paragraph and a click on the checkbox change nothing, and the Comment button is unavailable. |
| S4 | A block holds a typed text, not yet written. The application disposes the Studio: the text is in the last report, before the call resolves. The container has no frame, the page has no render worker left, and `setText` on the old instance brings nothing back. The application creates a Studio in the same container: it shows the saved text, and an edit is reported. |

| File | Change |
| --- | --- |
| `test/host-web/studioInChromium.test.ts` | Completed as above. Each walk takes `@tests_req StRS-MDOKFSTUDIO-EMBED-001#S<n>` beside its `@accepts_req`. The comment at the top says both. |
| `test/embed/editing.test.ts` | Completed as above. The markers stay as they are: `@accepts_req` of the StRS and `@tests_req` of the SwRS. |
| `test/embed/sampleHarness.ts` | `typeInBlock` and `leaveTextBox` use real keys. |

The other scenarios of `test/embed/` stay, with their markers. So do the checks of scenarios 4 and 5 that belong to no step of a path: the save key, and a Studio created read-only.

Scenario 11 no longer clicks the Dispose button of the sample. The button stays in the application.

### 3. Marker repairs

No scenario lacks a marker. The scopes were renumbered on 2026-12-16, so each marker was compared with the title of its test. Four corrections are known:

| Test | Marker today | Correction |
| --- | --- | --- |
| `test/core/protocol/studioMessages.test.ts`, "a new address for an image passes only as an http, https or data address" | `EMBED-022#S1` (notices, confirmations, pickers) | `EMBED-022#S7`, the new address of an image. |
| `test/build/noAjvInBundles.test.ts`, its three tests | `EMBED-020#S1` (every engine draws) | `EMBED-020#S3`, the validator compiles nothing. |
| `test/host-web/webStudio.test.ts`, "CR-602: a reply in read-write mode adds no render and no load..." | `REVIEW-076#S1` and `EMBED-021#S1` (message classes, edit save and checkbox) | The `EMBED-021#S1` marker goes: the scenario says nothing of a reply. Two other tests keep it. |
| `test/host-web/webStudio.test.ts`, "setTheme tells the page the new theme kind, and an unknown theme is ignored" | `EMBED-011#S2` | `EMBED-011#S4` is added: the only test of an unknown theme. |

The coder then reads the assertions behind each marker of the 26 SwRS. A marker that names the wrong scenario is moved, and a scenario left without a test gets one. The pull request lists every correction.

### 4. Requirements and documentation

- `requirements/guidelines/project.guidelines.md`, "Benches": the paths of EMBED-001 are tested on the test page (`test/host-web`), and accepted there and on the packed package (`test/embed`). Also what the reader does and what the application does in these walks.
- `docs/how-we-test.md`: the bullet on EMBED-001, the row and section "Embedded in a web page", and the section "Simulated VS Code host", where the test-page walks run.
- `CONTRIBUTING.md`, the "Benches" bullet: it names `test/host-web` only for EMBED-001. It also names `test/embed`, and the "Tested by".
- `.agents/glossary/common.md`, "Bench": the test page of the embedded Studio.
- `just requirements-update`, its generated files, and a dated entry in `requirements/tiers/log.md`.

The text of the StRS does not change. `scripts/check-marker-companions.mjs` needs no change: it already allows these markers in these folders.

## CI

No job, trigger, script or time limit changes, unless question 1 is answered otherwise.

| Walks | Job | Limit | Last green `main` run (51917245573) |
| --- | --- | --- | --- |
| Test page | `visual`, in `test:breakout` | 12 min | 6 min 5 s |
| Packed | `embed` | 15 min | 2 min 42 s |

| Host | Test-page walks | Packed walks |
| --- | --- | --- |
| Windows, developer | `npm run compile`, `npm run bundle`, then `npm run test:breakout` with `STUDIO_REQUIRE_CHROMIUM=1` | `just ci-embed` |
| Linux, pull request | `visual`: this change edits `test/host-web/`, which is in the visual scope | `embed`, on every pull request |
| Windows, pull request | not run | not run |
| Linux, push to `main` | `visual` | `embed` |

In the unit jobs, the test-page walks are skipped with a message, as today: the web host is not built there.

## Out of scope

- Any change under `src/` or `examples/`. A bug found on the way is reported, not fixed here.
- The text of the use case and of its paths.
- The other 12 scopes, and the walk bench of CR-697.
- The Copilot canvas tests of `test/embed/`: CR-700 (delivery area) changes them.
- Browser engines other than Chromium, which the use case leaves out.
- The last change of the series: the coverage mode, the check that refuses a path with no "Tested by", and the waiver display.

## Evidence

Every check reads the files of the head under test.

- **C1**: a count over the declared paths of the live embed StRS gives 4 paths, 4 with a `@tests_req` outside `test/integration/` and 4 with an `@accepts_req`. Over all scopes, paths without "Tested by" are 4 fewer than on the base of the pull request, and paths without "Accepted by" are the same number.
- **C2**: the built site (`just requirements-chunks`, then the site step) shows, on the page of the use case, `studioInChromium.test.ts` under "Tested by" for each of the 4 paths, and at least one file under "Accepted by".
- **C3**: the pull request has a table with one line per step of each path, and the assertion that proves it in each of the two sets. No step is without one.
- **C4**: each of the 8 walks fails when its path is broken. For each path the pull request names the temporary break in `src/` and the assertion that failed in each set; the breaks are not committed. Expected breaks: the undo key ignored (S1), a set text that never counts as touching the open edit (S2), a mode change that does not write the typed text first (S3), a dispose that does not write it first (S4).
- **C5**: in S3 and S4, each walk asserts that the typed text was not reported when the application made its call. The pull request gives the result of 20 runs in a row of these 4 walks on one machine: all pass, with the number of retries.
- **C6**: a search over the two test files and `sampleHarness.ts` finds no `fill`, scripted `blur()`, scripted selection, posted message or replaced clock in the 8 walks.
- **C7**: with `STUDIO_REQUIRE_CHROMIUM=1`, the 4 test-page walks run in `visual` and the 4 packed walks in `embed`, none skipped. The pull request links the logs.
- **C8**: the packed walks load the package written at the head under test: `just ci-embed` packs it and builds the sample before the tests.
- **C9**: the screenshots of scenarios 5 and 11 (`out/reports/embed/screenshots/`) show the limited mode with its comment, the read-only mode without the Edit button, the empty container and the new Studio. They show no user name and no home folder.
- **C10**: every assertion of the 8 walks before the change is still made. The pull request lists what was added or replaced, and why.
- **C11**: every scenario of the 26 embed SwRS has a test marker, and the pull request lists the markers corrected, the four of section 3 included.
- **C12**: `just check` passes, `check-markers` and `requirements-lint` included, with no growth of a baseline.
- **C13**: the pull request CI is green at the final head. The pull request gives the time of `visual` and `embed` before and after.
- **C14**: the difference with the base holds no file under `src/` or `examples/`, no text change in the StRS, no change in `.github/workflows/`, and no StRS with `acceptance_exemption: true`.

## The coder stops and reports when

- a path cannot be walked because the product does not do what the path says;
- a path seems impossible to test: a waiver is the owner's decision, never the coder's;
- a walk would need a posted message, a call to the session or a faked answer to pass;
- Ctrl+Enter changes the text or the number of reports, or the undo key does not reach the document after it;
- the "not yet written" state cannot be reached steadily with a few tries;
- a walk passes in one set and fails in the other;
- `visual` or `embed` goes past three quarters of its time limit.

## Questions for the Chief of Staff

1. **Do the four test-page walks stay in `test:breakout`, in the job `visual`?** The rule of the series puts its walks in `test:walks`, in `visual-3`, and not in `test:breakout`. These four are not new: they already run in `visual`, and no file is added to it.
   - **Recommended:** yes, they stay. They need the web host bundle, which `test:breakout` builds and `test:walks` does not, and the change adds only a few steps to them.
   - Otherwise: `studioInChromium.test.ts` moves to `test:walks`, which then builds the web host first. `package.json`, `test/build/test_workflows.py`, `test/build/visualScope.test.ts` and the comment of `ci-visual` in the `justfile` change with it. `visual-3` took 4 min 42 s of its 12 minutes on the same run, before any walk.
   - Everything else in this specification can start without the answer.
