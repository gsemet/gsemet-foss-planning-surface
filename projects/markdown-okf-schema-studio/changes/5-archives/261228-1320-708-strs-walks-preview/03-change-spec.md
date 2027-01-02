# Use case walks: the preview area, Tested by and Accepted by

## Goal

On the published requirements site, every path of the 18 preview use cases shows a test under "Tested by" and a test under "Accepted by". Today, of the 28 paths, 26 have no "Tested by" and 27 have no "Accepted by".

The change also gives a test to each of the 92 preview scenarios (SwRS) that no test marks today.

It also corrects two requirements that promise a list of diagnostics after a failed render, which the product does not show: the use case PREVIEW-003 and the SwRS PREVIEW-008 (section 6).

The product does not change: nothing under `src/` is edited.

This change comes after two others, both in its base when it starts:

- `strs-walks-trust` (CR-697) builds the walk bench `test/walks/` and the script `test:walks`;
- `strs-walks-workspace` (CR-703) builds the simulated VS Code window, `test/walks/vscodeWindow.ts`.

## Words

- **Path**: one declared way through a use case, `S1`, `S2`..., in the `scenarios:` of a StRS.
- **Walk**: a test that goes through every step of a path, in order, and checks its final result.
- **Tested by**: a walk marked `@tests_req <StRS-ID>#S<n>`, outside `test/integration/`.
- **Accepted by**: a walk marked `@accepts_req <StRS-ID>#S<n>`, in real VS Code.
- **Walk bench**: `test/walks/bench.ts` of CR-697. The Studio's real host logic, over files in memory, drives the built page in Chromium.
- **Simulated window**: `test/walks/vscodeWindow.ts` of CR-703. It runs the Studio's real host code, `src/host-vscode/` included, over an in-memory `vscode` module, and shows the page in Chromium.

## Decisions

They come from the grill of the parent item, of `strs-walks-trust`, of the series and of this change. All are the owner's, except those marked "Griller".

| Decision | What it means here |
| --- | --- |
| Every declared path, both columns | The 28 paths each get a "Tested by" and an "Accepted by". |
| A use case that cannot be tested takes a waiver | None is planned. The owner agrees to each one, one by one; being slow or expensive is no reason. |
| One change per product scope (strs-acceptance-Q1) | Only the `preview` scope is walked here. |
| "Tested by" comes from the real host logic in memory (Q2) | 22 walks run on the walk bench and 5 over the simulated window. The other path, PREVIEW-014 S2, stays in the page and keeps its present walk. |
| Existing partial tests first, SwRS markers kept (Q3) | Section 3 names the tests that are completed, and why others cannot be. New tests fill the gaps. |
| CI unchanged (Q4) | Acceptance and integration run on pushes to `main` and on demand. |
| Strict marker rule unchanged (2026-11-26) | A walk makes every step through the product: no page message posted by the test, no test hook, no faked answer of the host. |
| One test may carry both markers when the product is the built package (walks-trust-Q2) | Not used: the product of these use cases is the editor. |
| The waiver shows at the final coverage-mode switch (walks-trust-Q1) | Nothing about the waiver is built here. |
| Any other exception to the strict marker rule goes to the owner | None is needed. The coder stops if one seems to be. |
| Correct the text of PREVIEW-003 S1 here, path steps and diagram (walks-preview-Q1, 2026-12-26) | The last good page stays, marked stale, with the reason. Section 6 gives the text. |
| The title of `SwRS-MDOKFSTUDIO-PREVIEW-008`, and its text where it makes the same promise, are corrected here (walks-preview-Q4, Griller) | Section 6 gives the text. |
| A walk may run over the simulated window (walks-workspace-Q2, 2026-12-26) | Only VS Code is simulated. The acceptance walks the path in real VS Code. |
| This change waits for CR-703 (walks-preview-Q2, Griller) | The five walks that need a text editor use its window (section 1). No second text editor in memory is built. |
| The walks run by their own script, `test:walks`, in the job `visual-3` (Griller) | Section 5. Not in `test:breakout` of `visual`. No job is added. Past three quarters of the job's limit, the walks are spread over the visual jobs. |
| An act made outside the page, and a state set before the walk, are simulated inputs, within the strict marker rule (Griller) | In the "Tested by" walks: the typing, the undo, the cursor and the scroll in the text editor, a setting changed, the place chosen in the save dialog, the reduced-motion preference. The acceptance makes them for real, except the preference (next row). |
| In the acceptance of PREVIEW-007 S2, Playwright's emulation sets the reduced-motion preference (walks-preview-Q3, Griller) | It is a state set before the walk. The page of the real VS Code window reacts to it itself. |

## State at `98d52a9f`

- 18 live StRS, 28 paths. PREVIEW-001, PREVIEW-004 and PREVIEW-005 are approved, the others proposed.
- One path is accepted already and stays as it is: PREVIEW-012 S1 (`test/integration/findInPreview.test.ts`).
- Two paths have a "Tested by", both in `test/visual/scenarioDefinitions2.ts`:
  - PREVIEW-014 S2 is a true walk, with real clicks in a narrow page. It stays.
  - PREVIEW-005 S2 is not: its page is built with the width already set, so the setting never changes. Its StRS marker moves to a bench walk. The visual scenario stays, with its two SwRS markers.
- 77 SwRS, all proposed, with 418 scenarios, 92 of them with no test marker.
- The e2e groups `rendering-core`, `layout-width`, `theme-zoom` and `toolbar-navigation` exist in `test/shared/e2eGroups.ts`, with no acceptance file.

Other changes of the batch may touch this area. The coder counts again on the base of the pull request: a path or an unmarked scenario they add is part of this change.

## What changes

### 1. Where the 27 new walks run

**Over the simulated window of CR-703: five walks**, PREVIEW-001 S1, 015 S1, 016 S1, 017 S1 and 017 S2. They need a text editor beside the preview. The window opens files, types, scrolls, moves the cursor and changes a setting already.

This change adds to the window only what these five walks lack. One lack is known: **an undo in the text editor** (PREVIEW-001 S1), announced with VS Code's own reason for an undo. `editRange` of `test/host/fakeVscode.ts` can send it already.

The rules of the window stay those of CR-703:

- A walk acts only on the window and on the page. It never calls the activation, the manager or a session.
- Each behaviour added names, in a comment, the real-window test that shows VS Code doing the same. For the undo, that is `test/integration/updateGlow.test.ts`.
- The window holds no logic of its own about following, pairing or scrolling: that is the Studio's code.

**On the walk bench: the other 22.** `test/walks/bench.ts` gains the options below, which the other walks do not see. Another scope's change may have added one by then: it is reused, not doubled.

| Addition | Why |
| --- | --- |
| **Settings that change.** The walk sets a setting as the reader does, and the session hears of it. | PREVIEW-005 S2, 013 S2 |
| **A preview closed and opened again**, with the same workspace storage. | PREVIEW-005 S1, 008 S1, 009 S1, 010 S1 |
| **The save dialog.** The walk chooses the place when the Studio asks for one. This is the reader's answer, not the host's. | PREVIEW-018 S1 |
| **The page's size and the system's reduced-motion preference**, set through Playwright. | PREVIEW-004, 006, 007 S2 |

### 2. The 28 paths

- **"Tested by"**: `test/walks/preview.test.ts`, split before it passes 1,500 lines, except PREVIEW-014 S2.
- **"Accepted by"**: the file named in the last column. A group name means `test/integration/acceptance/<group>.acceptance.ts`, a new file.
- Both walks of a path use the same fixture where they can, in `test/integration/fixtures/acceptance/<group>/`.
- A walk covers the steps of its path, with every state a step names. It does not cover the `Option` lines: the SwRS tests do.
- A result is read in the page, the editor or the file, as the user sees it. A walk may also read the host's state, as the trust acceptance does, but never changes it through a hook.

| Path (`StRS-MDOKFSTUDIO-...`) | The walk | Accepted in |
| --- | --- | --- |
| PREVIEW-001 S1, edit and see the preview follow | Type in the text editor: the page shows the unsaved text, and the file on the disk is unchanged. Then undo in the text editor, with a real key in the acceptance: the changed block glows, and the glow goes. | `rendering-core` |
| PREVIEW-001 S2, read text of any script | A document in Arabic and in English, with no direction given: its Arabic paragraph, heading, list item, quote and table cell are aligned to the right, the English ones to the left. | `rendering-core` |
| PREVIEW-002 S1, show an included file | A document includes a Markdown file: its content stands in place of the directive, and each of its blocks maps to the line of the directive. | `projectFeatures.test.ts` |
| PREVIEW-003 S1, a render fails after a good one | A good page shows. An edit makes the next render fail: the page stays, and the status region shows "Preview is stale" with the reason. The walk follows the corrected text of section 6. See the note below. | `rendering-core` |
| PREVIEW-003 S2, a construct needs a full build | A document holds an unknown directive: a placeholder shows its name and its body, and the status region lists the warning with its line. | `rendering-core` |
| PREVIEW-004 S1, a wide table | A table wider than the pane, in Margin: it scrolls in its own box to its last column, and the page does not scroll sideways. | `layout-width` |
| PREVIEW-004 S2, long words and URLs | A document of long words and long URLs: the page does not scroll sideways, in the three width modes, the four themes, and a wide and a narrow pane. | `layout-width` |
| PREVIEW-005 S1, change the width mode | Scroll to a line. Press Width: Auto, with that line still at the reading line and a wide table wider than the column. Press twice more: Full width, then Margin. Choose Auto, close the preview and open it again: it opens in Auto. | `layout-width` |
| PREVIEW-005 S2, set the width in the settings | Change `preview.maxContentWidth` with the preview open in a wider pane: the column is exactly that wide, and centred. | `layout-width` |
| PREVIEW-006 S1, the first element starts below the top | Open a document in read mode, then turn edit mode on: the first element starts 40 px below the top each time. In a narrow pane with the toolbar expanded, no line of the first texts lies under the toolbar, and the box after them starts below it. | `layout-width` |
| PREVIEW-006 S2, the toolbar covers the first control | In edit mode, in a narrow pane, open the editor of the first block: it is clear of the toolbar. Collapse the toolbar, change the width mode and widen the pane: it is clear each time. | `layout-width` |
| PREVIEW-007 S1, go to the next theme | Press Theme through the four modes: the button names the mode and the next one. In Dark, White and Cream, the page, the toolbar, the heading band and the notes have the colours of the mode. | `realInput/previewWindow.ts` |
| PREVIEW-007 S2, switch the theme with reduced motion | The system asks for reduced motion. Press Theme: the new colours are there at once, and no transition or animation ran. | `theme-zoom` |
| PREVIEW-008 S1, pick a theme and find it again | Press Theme until White. Close the preview, open one on another document of the workspace: it is White. | `theme-zoom` |
| PREVIEW-009 S1, zoom in and keep the zoom | Press Zoom in: the zoom is 110 %, the text and the column are 10 % larger. Close the preview and open it again: it opens at 110 %. | `theme-zoom` |
| PREVIEW-010 S1, collapse the toolbar | The expanded toolbar has four rows of titled buttons, inside the pane, with no overlap. Press the chevron: rows 2 to 4 are hidden. Open a new preview: it is collapsed, its rows unroll once and roll up, and the choice is still "collapsed". | `toolbar-navigation` |
| PREVIEW-011 S1, fold sections | Press the chevron of a heading: its section is hidden, up to the next heading of the same level. Edit the text, then refresh the preview: it is still folded. Press again: it is shown. | `toolbar-navigation` |
| PREVIEW-012 S1, find a word and replace it | Press Ctrl+F (Cmd+F), type a word: every match is painted, and Enter goes to the next. Replace all: each match is replaced in its place, by one edit. | already accepted |
| PREVIEW-013 S1, keep the section in view | Scroll: the band shows the heading of the section and its parents, and text passes under it with a shadow. | `toolbar-navigation` |
| PREVIEW-013 S2, change the depth of the band | Change `preview.stickyHeadingDepth` to 1 with the preview open: under a third-level heading, the band has one line. | `toolbar-navigation` |
| PREVIEW-014 S1, open the table of contents and jump | Press Table of contents: the column opens and lists the headings of levels 1 to 4, in order. Click an entry: its heading is at the reading line, and the entry is marked. | `toolbar-navigation` |
| PREVIEW-014 S2, narrow pane | In a pane under 760 px, press Table of contents: a rail with one tick per heading shows, and no column. | `toolbar-navigation` |
| PREVIEW-015 S1, follow a link and go Back | In a long document, scrolled, type in a block editor and click a link with Ctrl (Cmd) at once. The typed text is in the document, the target is shown, and Back is enabled. Press Back: the first document is back, with the line that was left selected. | `toolbar-navigation` |
| PREVIEW-016 S1, see where a link leads and open it | Scroll until a link to a file of the workspace is in view: its tooltip becomes the path. Click it: that file is open and the preview shows it. | `toolbar-navigation` |
| PREVIEW-016 S2, follow an anchor | Click a link to a heading of the page: the heading is at the reading line, below the band. | `toolbar-navigation` |
| PREVIEW-017 S1, scroll the two panes together | The text editor is scrolled and the button is off. Press Anchor: the button says so, and the preview goes to the first visible line. Scroll each pane: the other follows. Refresh: the button is still on. | `scroll-sync-suite.ts` |
| PREVIEW-017 S2, see the cursor in the preview | Turn `preview.markEditorSelection` on. Put the cursor in a paragraph and type: that block is outlined, and only that one. | `toolbar-navigation` |
| PREVIEW-018 S1, export the page to HTML | A page with a local image, a folded section and a review comment. Press Export, choose the place. The file has the styles, the theme, the width and the image, no script, the folded section open, and no comment or editing control. | `toolbar-navigation` |

Notes for the coder:

- **A render that really fails (PREVIEW-003 S1).** Existing tests use a hook for it, which a walk may not. A paragraph of deeply nested emphasis does it: 10,000 lines of `*a`, then a line with ` b` and 10,000 `*`. The renderer throws "Maximum call stack size exceeded", in the host and in the product's render worker, and the next normal text renders again. This was tried on this repository with a build of 2026-12-17, on Windows: 1,000 levels render, 2,000 fail. The coder checks it on the head and on Linux. If the product handles it by then, the coder looks for another text that fails, and stops if there is none.
- **The glow (PREVIEW-001 S1) and the unrolling toolbar (PREVIEW-010 S1)** last less than a second. The walk starts watching the page before the action that causes them.
- **A cursor move alone outlines nothing (PREVIEW-017 S2)**: the host sends the cursor line after a render or a scroll. This is why the walk types.
- **Reduced motion in the real window (PREVIEW-007 S2)**: Playwright's `emulateMedia` on the workbench page, before the walk (walks-preview-Q3). The walk first checks that the preview's own frame reports the preference. If it does not, the coder stops and reports.
- **The save dialog in the real window (PREVIEW-018 S1)**: the walk sets VS Code's own setting `files.simpleDialog.enable`, and puts it back after. The dialog is then inside the window, and the walk types the path in it. The clip `docs/demo-video/clips/export-html/` already works that way.
- **No link to another file in the exported page (PREVIEW-018 S1)**: such a link opens a modal warning, and VS Code refuses modal messages in a test window ("refused to show dialog in tests"). The warning is an `Option` of the path, which its SwRS tests cover.
- **The starting state** may be set with `prepareWorkbench()` of `support.ts`, as the trust acceptance does. A choice that the path makes is made by a click.

### 3. The existing tests

**Three are completed into walks.** Each keeps its SwRS markers, its assertions and its captures.

| Test | What is added for the path |
| --- | --- |
| `run` of `test/integration/projectFeatures.test.ts` | PREVIEW-002 S1: the part on the included file becomes a function with the marker, and reads the page too, not only the host's HTML. |
| `scenarioToolbarState` (`test/integration/realInput/previewWindow.ts`) | PREVIEW-007 S1: the part on the themes becomes a function with the marker. It presses the real button on two VS Code themes already. Added: the names on the button, and the colours of the heading band. |
| `runScrollSyncSuite` (`test/integration/scroll-sync-suite.ts`) | PREVIEW-017 S1: one step after its loops, as a function with the marker, on the same fixture. It checks the names on the button, the alignment when the button is pressed, and the choice after a refresh. |

**These cannot become walks in place.** They stay, with their markers.

| Test | Why |
| --- | --- |
| `updateGlow.test.ts`, `previewHistory.test.ts`, `stepAnchorMode` in `previewEditing.test.ts` | They post page messages or report a key press through a hook. |
| `exportHtml.test.ts` | It replaces the two dialogs by a stub. |
| `scenarioFlushBeforeLink` (`realInput/flushBeforeNavigate.ts`) | Its click is an event sent by the test, on purpose, so that the focus stays in the editor. Its document is too short to have a line to come back to. |
| The zoom steps of `reload-suite.ts` | The preview is beside the text, too narrow to show that the column grows. |
| The page tests of `test/page/` and the scenarios of `test/visual/` | They have no host, except as said above for PREVIEW-014 S2. |

### 4. The 92 scenarios with no test marker

The table names the tests to read first, from the notes of each SwRS. The coder reads each test against the scenario, completes it if a row is missing, and adds the marker. Where no test checks the scenario, the coder writes one.

| Scenarios (`SwRS-MDOKFSTUDIO-...`) | Test to read first |
| --- | --- |
| PREVIEW-002 S3, S4, S7 | `test/core/render/mystFeatures.test.ts`, `renderReq.coreRows.requirements.test.ts` |
| PREVIEW-003 S2, S3, S5 | `test/core/preview/previewStyles.test.ts`; visual scenarios `rendering-core/v19` and `v23` |
| PREVIEW-005 S3, S5; PREVIEW-006 S1 | `test/core/render/renderReq.renderingCore.requirements.test.ts`, `includeMapping.test.ts`, `includeBudget.test.ts` |
| PREVIEW-007 S6; PREVIEW-010 S1 | `test/core/preview/previewStyles.test.ts`; `test/page/modules/motion.test.ts` |
| PREVIEW-011 S1; PREVIEW-012 S3 | `test/build/mystSourcePatches.test.ts`; `test/core/render/mystRawHtml.test.ts`, `disallowedHtml.test.ts` |
| PREVIEW-016 S3; PREVIEW-017 S1 | Visual scenarios `gfm/v02` to `v04`; `layout-width/v05` and `v06` |
| PREVIEW-018 S1, S3; PREVIEW-019 S3 | `test/visual/capture_first_gap_checks.py`; `test/page/modules/firstClearance.test.ts` |
| PREVIEW-020 S3; PREVIEW-022 S2 | `test/page/diagReq.layout.requirements.test.ts`; `test/page/runtimePageControls.test.ts` |
| PREVIEW-023 S2, S6; PREVIEW-024 S3 | `test/visual/scenarioDefinitions1.ts`, `test/page/runtimeScroll.test.ts`; `test/page/modules/firstClearance.test.ts` |
| PREVIEW-025 S4 to S7 | `test/page/tableBreakout.test.ts`, `test/page/runtimePageControls.test.ts` |
| PREVIEW-026 S5; PREVIEW-029 S1, S2 | `test/core/preview/creamTheme.test.ts`, `test/visual/capture_page_checks.py` |
| PREVIEW-027 S4, S6, S9 | `test/page/runtimePageControls.test.ts`, `test/integration/lifecycle.test.ts` |
| PREVIEW-028 S7, S8; PREVIEW-030 S2, S3, S4 | `test/core/preview/themeTokens.test.ts`, `creamTheme.test.ts` |
| PREVIEW-031 S1, S2, S5, S6, S7 | `test/page/runtimePageControls.test.ts`, `test/page/diagReq.themeZoom.requirements.test.ts` |
| PREVIEW-032 S3, S4 | Visual scenarios `theme-zoom/v09` to `v11` |
| PREVIEW-035 S2, S6, S7 | `test/visual/capture_layout_checks.py`, `capture_toolbar_checks.py` |
| PREVIEW-036 S3; PREVIEW-039 S4, S5 | `test/page/modules/headingFold.test.ts`; `test/page/runtimePageControls.test.ts` |
| PREVIEW-042 S5 | `test/core/find/findMatches.test.ts`, `test/page/modules/findBar.test.ts` |
| PREVIEW-044 S2, S7, S8 | `test/page/runtimeScroll.test.ts`, `test/core/configuration/previewConfiguration.test.ts` |
| PREVIEW-045 S2, S3, S6, S8, S11 | `test/visual/capture_final_checks.py`, `test/core/preview/previewStyles.test.ts`, `test/page/runtimeScroll.test.ts` |
| PREVIEW-046 S1, S3 | `test/page/modules/toolbarReq.requirements.test.ts`, `test/page/runtimeScroll.test.ts` |
| PREVIEW-047 S4; PREVIEW-048 S2, S3, S5, S6; PREVIEW-049 S4, S8 | `test/page/modules/tocColumn.test.ts`, `test/visual/capture_toc_checks.py` |
| PREVIEW-051 S1, S4, S6 | `test/page/runtimePageControls.test.ts`, `test/session/toolbarReq.requirements.test.ts` |
| PREVIEW-053 S6, S10; PREVIEW-054 S2, S8, S11 | `test/page/modules/linkNavigation.test.ts`, `test/session/toolbarReq.requirements.test.ts` |
| PREVIEW-057 S4; PREVIEW-058 S1, S3 to S6 | `test/session/previewNavigator.test.ts` |
| PREVIEW-060 S2 | `test/page/runtimeScroll.test.ts` |
| PREVIEW-061 S10, S11 | `test/core/protocol/pageStateMessages.test.ts` |
| PREVIEW-062 S5, S6 | `test/session/toolbarReq.requirements.test.ts`, `test/page/runtimeScroll.test.ts` |
| PREVIEW-072 S1, S2 (no test marks this SwRS at all) | `test/page/modules/firstClearance.test.ts` |
| PREVIEW-076 S3; PREVIEW-077 S2 | `test/visual/capture_table_row_colours.py`; `test/core/render/highlight.test.ts` |

The rules are those of CR-505:

- A missing test goes beside the tests of the same SwRS, or on the cheapest bench that can see the behaviour.
- A scenario is removed only when another one says the same thing, or when it cannot be observed. Each removal is listed in the pull request with its reason, and logged.
- The limit of 3 requirement ids per marker block holds: a second block goes at the assertion it names.

**Marker repairs.** The scopes were renumbered on 2026-12-16. The coder reads each `@tests_req` of the 77 preview SwRS against its test, and moves a marker that names the wrong scenario. The pull request lists the corrections, or says there were none.

### 5. CI wiring

- `.github/workflows/ci.yml`: the matrix of `acceptance` gains `rendering-core`, `layout-width`, `theme-zoom` and `toolbar-navigation`, in the order of `e2eGroups.ts`. `test/build/test_workflows.py` checks it. If another change of the series has already added a group and its file, the walks join that file.
- The job allows 5 minutes and its test step 3, set from the trust shard alone (another change may have changed them by then). For the first heavy run the branch uses 30 and 20. They are then set from that run by the existing rule: about twice the slowest shard's healthy time, never above 30 and 20, and never raised to make a red run pass.
- `toolbar-navigation` has 11 walks. It is split into a second file when its healthy time passes 7.5 minutes, half its launch deadline.
- The 27 walks run by `test:walks`, in the job `visual-3` (`just ci-visual 3`). CR-697 creates the script, so this change adds only its test files, and none goes in `test:breakout`.
- `visual-3` allows 12 minutes. On `main`, before any walk, it took 282 s (run 51917245573); the walks of the changes merged before this one come on top. The mark is three quarters of the limit, 540 s. If these walks take the job past it, this change spreads the walk files over the four visual jobs, each file in one job only. If an earlier change has spread them already, this one follows its split. The limit is not raised.
- No new job in the workflow, and no new trigger. The matrix makes four more shards on each push to `main`.

### 6. Requirements and documentation

**The text of `StRS-MDOKFSTUDIO-PREVIEW-003`, path S1** (walks-preview-Q1). When a render really fails, the renderer stops before it returns any diagnostic (`renderPreviewDocument` in `src/core/render/renderPipeline.ts`). The page stays and shows "Preview is stale" with the reason, and the list is empty. The text says so:

| Place | Today | Corrected |
| --- | --- | --- |
| Step 1, the line of PREVIEW-008 | the next render fails and the status region lists each diagnostic while the previous page stays | the next render fails and the status region says that the preview is stale, with the reason, while the previous page stays |
| Step 2 | The last good page stays with the diagnostics listed | The last good page stays, marked stale, with the reason |
| Diagram, `StalePage` | Last good page stays, diagnostics listed | Last good page stays, marked stale, with the reason |
| The sentence under the diagram | the last good page with its diagnostics when a later render fails | the last good page, marked stale, with the reason, when a later render fails |

The id and title of S1, its `Option` lines, path S2, the normative text and the lifecycle `proposed` do not change. The StRS is not approved, so the correction needs no new approval. The written text of the other 17 StRS does not change.

**The text of `SwRS-MDOKFSTUDIO-PREVIEW-008`** (walks-preview-Q4). Its title and its statement make the same promise:

| Place | Today | Corrected |
| --- | --- | --- |
| Title, in the frontmatter and in the first heading | A failed render keeps the previous page and lists its diagnostics | A failed render keeps the previous page and shows the reason |
| Statement, in `description` and in "Normative behavior" | When a render fails or yields diagnostics, Markdown OKF Studio SHALL list each diagnostic in the status region with its file, line, message and severity and, on a failure, keep the failure message and mark the previous page as stale, or show an error page when no previous page exists. | When a render yields diagnostics or fails, Markdown OKF Studio SHALL list each diagnostic in the status region with its file, line, message and severity or, on a failure, keep the failure message and mark the previous page as stale, or show an error page when no previous page exists. |

The new title has 60 characters: the project allows 70 at most. The listed diagnostics of a render that succeeds stay in the statement and in S1. The four scenarios and the verification notes are right and do not change. The id and the lifecycle `proposed` stay. `just requirements-update` carries the new text to the generated parts: the link in PREVIEW-003 and the index of the scope. `requirements/id-mapping-2026-12.md` keeps the old title, as a record of the renumbering.

**The rest:**

- `requirements/guidelines/project.guidelines.md`, "Benches": the four groups among those with an acceptance file. CR-703 writes there the simulated window and the rule on simulated inputs; this change adds the case of walks-preview-Q3, limited to PREVIEW-007 S2.
- `docs/how-we-test.md`: the line "Groups with acceptance files". `test/site/howWeTest.test.ts` checks it.
- SwRS notes that stop being true are corrected. One is known: the notes of PREVIEW-026, 027 and 028 name `test/integration/realInput/markers.ts`, which no longer exists.
- `just requirements-update`, its generated files, and a dated entry in `requirements/tiers/log.md`, which names the corrections of `StRS-MDOKFSTUDIO-PREVIEW-003` and `SwRS-MDOKFSTUDIO-PREVIEW-008` and their reason.

## Where each part runs

| Host | Walks (bench and simulated window) | New acceptance files | Completed real-window tests |
| --- | --- | --- | --- |
| Windows, developer | `npm run test:walks`, with Chromium | `npm run test:acceptance -- --group <group>` | `npm run test:integration` |
| Linux, pull request | `visual-3`, in the visual scope | on demand (`-f heavy=true`) | on demand (`-f heavy=true`) |
| Windows, pull request | not run | not run | not run |
| Linux, push to `main` | `visual-3` | `acceptance (<group>)`, four shards | `integration` |

**What a runner lacks** compared with a developer's machine: an installed VS Code (it is downloaded) and a real display (Xvfb stands in).

**What only CI can prove**: the save dialog and the reduced-motion preference under Xvfb, the text that makes a render fail on Linux, and the time added to `visual-3`, `integration` and `acceptance`.

## Out of scope

- Any change under `src/`. A bug found on the way is reported, not fixed here.
- Making the product list diagnostics after a failed render: the text is corrected instead (walks-preview-Q1).
- The other 12 scopes, and the `Option` lines of the paths.
- The switch of the coverage mode, the check that refuses a path with no "Tested by", and the waiver display: they are the last change of the series.
- A waiver on any StRS.
- A new CI job or trigger.
- A second text editor in memory, beside the simulated window of CR-703.

## Evidence

Every check reads the files of the head under test.

- **C1**: a count over the declared paths of the live preview StRS gives 28 paths, 28 with a `@tests_req` outside `test/integration/` and 28 with an `@accepts_req`. Over all scopes, paths without "Tested by" are 26 fewer than on the base of the pull request, and paths without "Accepted by" 27 fewer.
- **C2**: the built site shows, on each of the 18 use case pages, at least one file under "Tested by" and one under "Accepted by" for every path.
- **C3**: `STUDIO_REQUIRE_CHROMIUM=1` with `npm run test:walks` runs the 27 preview walks, none skipped, on Windows locally and in the job `visual-3` (or in the visual jobs that share the walks). No walk file is in `test:breakout`.
- **C4**: each of the 27 walks fails when its path is broken. For each one the pull request names the temporary break in `src/` and the assertion that failed; the breaks are not committed.
- **C5**: no walk, in either column, posts a page message, sets a render hook or calls the activation, the manager or a session, and no acceptance stubs a dialog. The pull request gives the search that shows it, and lists the simulated inputs of the 27 walks, and the one of the acceptances (PREVIEW-007 S2).
- **C6**: a heavy run on the branch is green for the four new shards of `acceptance` and the three parts of `integration`. The logs name the 27 new acceptances. The pull request gives the run's link, the measured times and the limits set from them.
- **C7**: both PREVIEW-003 S1 walks show that the render failed for real: the reason in the status region is the renderer's own error, and a normal text renders again after it.
- **C8**: both PREVIEW-007 S2 walks record no transition and no animation. The recorder is shown to work: with the preference off, the same press records the colour transition. In the acceptance, the preview's own frame reports the preference before the press.
- **C9**: the file written by the PREVIEW-018 S1 acceptance is attached to the run. It has no script, no address outside itself, and shows no user name and no home folder.
- **C10**: the completed tests of section 3 still make all their earlier assertions, and the captures `theme-zoom/r01` to `r08`, `toolbar-navigation/r02` and `r03` and those of the scroll suite are still produced.
- **C11**: every scenario of the 77 preview SwRS has a test marker. The pull request has a table of the 92: the test marked, completed or written, or the removal with its reason. It also lists the markers corrected.
- **C12**: `just check` passes, `check-markers` and `requirements-lint` included, with no growth of a baseline.
- **C13**: the pull request CI is green at the final head. The pull request gives the time of `visual-3` before and after, and the time of each walk. Every visual job that runs walks stays under 540 s.
- **C14**: the difference with the base holds no file under `src/`, and no StRS carries `acceptance_exemption: true`.
- **C15**: in the difference with the base, the only StRS whose written text changes is `StRS-MDOKFSTUDIO-PREVIEW-003`, at the four places of section 6. Neither its path S1 nor its diagram speaks of listed diagnostics any more, and its page on the built site shows the new text. Generated links do not count.
- **C16**: `SwRS-MDOKFSTUDIO-PREVIEW-008` has the title and the statement of section 6, in the frontmatter and in the body, and its four scenarios are unchanged. The old title is left only in `requirements/id-mapping-2026-12.md` and in dated log entries. The wording check of `just requirements-lint` gives no warning for this SwRS.
- **C17**: the walks of PREVIEW-001 S1, 015 S1, 016 S1, 017 S1 and 017 S2 run over `test/walks/vscodeWindow.ts`, and `test/walks/bench.ts` has no text editor. The pull request lists what was added to the window, each with the real-window test that shows VS Code doing the same. The walks of CR-703 and the tests of `test/host/` still pass, with no assertion changed.

## The coder stops and reports when

- a path cannot be walked because the product does not do what the path says;
- a path seems impossible to test: a waiver is the owner's decision, never the coder's;
- a walk would need a message posted by the test, a test hook or a faked answer to pass;
- the simulated window would have to do something that no real-window test shows VS Code doing, or would need a rule of its own about following, pairing or scrolling;
- a "Tested by" walk passes and the acceptance of the same path fails, or the reverse;
- the base has no `test/walks/bench.ts`, no `test/walks/vscodeWindow.ts` or no `test:walks` when the change starts;
- the walks, once spread over the four visual jobs, still take one of them past three quarters of its limit (540 s).

## Questions for the Chief of Staff

None. The four questions of the earlier versions were answered on 2026-12-26 (walks-preview-Q1 to Q4, see "Decisions").
