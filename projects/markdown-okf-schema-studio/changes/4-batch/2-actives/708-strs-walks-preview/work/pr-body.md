## Summary

On the requirements site, most ways through the preview use cases showed no test that proves them. This change gives each of the 28 paths of the 18 preview use cases a test that walks it from start to end in a simulated host and one in real VS Code (27 new of each), and gives a test to preview scenarios that no test marked. Walking the paths found two product bugs, fixed here.

## Deliverables

Each path now has a "Tested by" and an "Accepted by" test:

```mermaid
flowchart LR
  P[28 preview paths] --> B[walk bench: real host logic in memory, built page in Chromium]
  P --> W[simulated VS Code window: paths that need a text editor]
  P --> A[acceptance in real VS Code]
  B --> T[Tested by]
  W --> T
  A --> Ac[Accepted by]
```

- One path keeps its earlier narrow-pane walk, and one keeps its earlier acceptance.
- **Back** now returns to the line you left after following a link from the preview. In VS Code, the page scrolled to the top first.
- Closing the preview while the **Export to HTML** save dialog is open no longer reports a false export error.
- Two requirements no longer promise a list of diagnostics after a failed render: the page stays, marked stale, with the reason.
- Two other preview requirements now say what the preview does: a `{bibliography}` directive shows the usual placeholder with a warning, and in a 460 px pane the sticky heading band is narrower by the 16 px contents rail only.

## Changes

- Walks: `test/walks/preview.test.ts`; the walk bench gains changing settings, closing and reopening a preview, and a save dialog answer; the simulated window gains an undo.
- Acceptances: three new groups (`layout-width`, `theme-zoom`, `toolbar-navigation`), new paths in `rendering-core`, and existing real-window tests completed into walks.
- Requirement markers on the preview scenarios, eight Chromium page tests in four new files in `test:breakout`, and text corrections of one use case and three scenario requirements.
- CI: the three groups join the `acceptance` matrix. The job is limited to 5 minutes and its test step to 4, from a heavy run at `9ddaf84` where the slowest job took 142 s and its test step 98 s.
- Requirements: a new acceptance criterion on link clicks in the preview, and corrected verification notes of three theme requirements.
- Documentation: `CONTRIBUTING.md`, `docs/how-we-test.md` and the CI and requirements guidelines follow the new groups and limits.
- Product: `src/page/modules/linkNavigation.ts` and `src/session/features/hostRequests.ts`; a `{bibliography}` rule that could never run is removed from `src/core/render/mystNormalize.ts`.

## Impacts

No visual change: the two fixes change where the page stays and which error shows, not what is drawn. In VS Code, an external link clicked in the preview is now opened by the extension only, no longer also handed to the webview's own opener, so in edit mode a plain click on it only edits its block.

## Blast radius

Grade: 2. The link fix stops a click on a preview link at the document, so link following is the part to check; a plain revert of its commit restores the previous behaviour. The rest is tests, requirements and CI.

## Autonomous decisions

- The two product bugs are fixed here with a small change and a test each, under the owner's standing rule for these walks.
- Eight Chromium page tests in four new files run in `test:breakout`; the walks themselves run by `test:walks`.
- The real-window walk of the reduced-motion path sets the preference by emulation.
- The preview requirement on failed renders is corrected like the use case text, title included.

## Human decisions

- A failed render: the requirement text is corrected (page kept, marked stale, with the reason); the product does not gain a list of diagnostics.
- Where a preview requirement contradicted the product, the behaviour is kept and the requirement corrected: the `{bibliography}` placeholder and the heading band width.
- The owner allows small fixes of product bugs found by these walks.

## Known gaps

- **UNVERIFIED:** the external-link change was read in the code and the webview's preload script, not observed in a window.
- An acceptance test step that hangs to its 4-minute limit leaves little of the 5-minute job limit for the hang dump.

## Test plan

- [x] New or changed tests (they fail on the previous code): the two product fix tests fail without their fix, and sampled walks fail on a broken path, checked at `5d1c302`
- [x] Requirements: SwRS updated, markers in tests, `just requirements-update`
- [x] Changelog: two user-facing lines under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at `9ddaf84`, and on the content of `5d1c302` before it was committed (second run; one comment-thread timing test failed once under full load and passes alone)
- [x] Review: approved, committed as `5d1c302`
- [x] CI green at `5d1c302`

## Evidence

<details>
<summary>Heavy run, walk breaks, simulated inputs, times and scenario tests</summary>

Heavy run with real VS Code at `5d1c302`: https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52219585823 (green on its second attempt; on the first, one earlier workspace walk timed out waiting for the text editor to get the keyboard). Acceptance job times: rendering-core 133 s, layout-width 74 s, theme-zoom 72 s, toolbar-navigation 107 s, trust-security 145 s.

The `visual-3` job, which runs the walks, took 282 s on `main` before any walk, and 317 s (pull request run) and 328 s (heavy run) at `5d1c302`.

### Each walk fails when its path is broken

Run on Windows on an earlier state of the branch; seven of these breaks were run again at `5d1c302`.

| Path | File broken | Temporary break | What failed |
|---|---|---|---|
| 001 S1 | `src/page/modules/motion.ts` | `targets.forEach((target) => markUntilEnd(target, UPDATED));` -> `targets.forEach(() => undefined);` | Timed out after 30000 ms waiting for the updated block to glow. |
| 001 S2 | `src/core/security/html-sanitizer.ts` | `setAttr(node, "dir", "auto");` -> `setAttr(node, "dir", "ltr");` | Arabic p is aligned right: {"left":0,"right":579.203125} |
| 002 S1 | `src/core/render/mystNode.ts` | `"data-sphinx-preview-included": "true"` -> `"data-x-included": "true"` | locator.waitFor: Timeout 30000ms exceeded. (locator('#sphinx-myst-preview-content [data-sphinx-preview-included]').first() to be visible) |
| 003 S1 | `src/session/features/rendering.ts` | `if (preview.stage?.activeDocumentIdentity === preview.documentUri) { this.setStatus(` -> `if (preview.stage?.activeDocumentIdentity === "") { this.setStatus(` | Timed out after 30000 ms waiting for Preview is stale. |
| 003 S2 | `src/core/render/mystNormalize.ts` | `class: "myst-unresolved myst-directive",` -> `class: "myst-directive",` | locator.waitFor: Timeout 30000ms exceeded. (locator('#sphinx-myst-preview-content .myst-unresolved') to be visible) |
| 004 S1 | `src/core/preview/styles/tableStyles.ts` | `overflow-x: auto;` -> `overflow-x: hidden;` | Timed out after 30000 ms waiting for the last column. |
| 004 S2 | `src/core/preview/styles/contentLayoutStyles.ts` | `figcaption, summary, a) { overflow-wrap: anywhere;` -> `figcaption, summary, a) { overflow-wrap: normal;` | 1400 px, margin width, current theme: the page scrolls sideways |
| 005 S1 | `src/page/modules/widthMode.ts` | `pick(context.initialViewPreferences?.widthMode) ??` -> `(removed)` | Timed out after 30000 ms waiting for the reopened preview in Auto. |
| 005 S2 | `src/core/preview/previewStyles.ts` | `const width = normalizePreviewContentWidth(maxContentWidth);` -> `const width = maxContentWidth === 0 ? 0 : 960;` | Timed out after 30000 ms waiting for a column of 600 px. |
| 006 S1 | `src/core/preview/styles/contentLayoutStyles.ts` | `margin-top: 40px;` -> `margin-top: 80px;` | read mode: the first element starts 80 px below the top |
| 006 S2 | `src/page/modules/firstClearance.ts` | `const measured = measure(shared);` -> `const measured = measure(null);` | expanded toolbar: the toolbar covers the editor or its palette  true !== false |
| 007 S1 | `src/core/preview/styles/pageChromeStyles.ts` | `--studio-editor-background: #1e1e1e;` -> `--studio-editor-background: #202020;` | dark colours + actual - expected |
| 007 S2 | `src/core/preview/previewStyles.ts` | `transition-duration: 0s !important;` -> `transition-duration: 1s !important;` | the new colour is there at once + actual - expected |
| 008 S1 | `src/session/features/viewState.ts` | `manager.choices.setPreviewThemeMode(message.previewThemeMode);` -> `(removed)` | Expected values to be strictly equal:  'cream' !== 'white' |
| 009 S1 | `src/page/modules/viewControls.ts` | `value: zoom,` -> `value: 100,` | Expected values to be strictly equal:  '100' !== '110' |
| 010 S1 | `src/page/modules/toolbarCollapse.ts` | `if (!window \|\| !rows \|\| !collapsed \|\| hintActive) return;` -> `if (!window \|\| !rows \|\| collapsed \|\| hintActive) return;` | Timed out after 30000 ms waiting for the rows to unroll once and roll up. |
| 011 S1 | `src/page/modules/headingFold.ts` | `const apply = (change?: ContentChange): void => {` -> `const apply = (change?: ContentChange): void => { if (change) { keys.clear(); change = undefined as ContentChange \| undefined; }` | Timed out after 30000 ms waiting for after the edit: the section to be hidden. |
| 012 S1 | `src/page/modules/findBar.ts` | `const replaceEverything = (): void => runReplace(matches, 0);` -> `const replaceEverything = (): void => runReplace(matches.slice(0, 1), 0);` | Expected values to be strictly equal: + actual - expected |
| 013 S1 | `src/page/features/stickyHeadings.ts` | `index >= 0 && labels.length < depth - 1;` -> `index >= 0 && labels.length < depth - 2;` | Timed out after 30000 ms waiting for the band of the section. |
| 013 S2 | `src/page/pageSettings.ts` | `return readPreviewBootSettings(context).stickyHeadingDepth;` -> `return 3;` | Timed out after 30000 ms waiting for a band of one line. |
| 014 S1 | `src/page/modules/tocColumn.ts` | `scrollToHeading(live ? live.heading : entry.heading);` -> `if (!live) scrollToHeading(entry.heading);` | Timed out after 30000 ms waiting for the heading at the reading line. |
| 015 S1 | `src/session/features/history.ts` | `history.depart(this.currentPlace(preview)); history.push(target);` -> `history.push(target);` | Timed out after 30000 ms waiting for Back to be enabled. |
| 016 S1 | `src/page/modules/linkNavigation.ts` | `link.setAttribute("title", title);` -> `link.setAttribute("data-x-title", title);` | Timed out after 30000 ms waiting for the tooltip to be the path. |
| 016 S2 | `src/page/features/stickyHeadings.ts` | `anchorPolicy.readingOffset(depth, lineHeight, 5),` -> `0,` | Timed out after 30000 ms waiting for the heading at the reading line. |
| 017 S1 | `src/session/features/scrollSync.ts` | `if (value.type === "previewScroll" && !preview.configuration.scrollPreviewWithEditor) {` -> `if (value.type === "previewScroll" && !preview.disposed) {` | Timed out after 30000 ms waiting for the editor to follow the preview. |
| 017 S2 | `src/page/features/scrollCore.ts` | `nearest?.setAttribute?.("data-sphinx-preview-current", "true");` -> `(removed)` | Timed out after 30000 ms waiting for River note 2: to be outlined. |
| 018 S1 | `src/core/export/exportContent.ts` | `if (hasAttr(element, "data-okf-folded")) removeAttr(element, "hidden");` -> `void element;` | the folded section is open |

### What the walks and acceptances simulate

#### Search

Run at the root of the worktree:

```sh
grep -nE 'postMessage|onDidReceiveMessage|renderHook|activate\(|manager\.|\.session\b|showSaveDialog|showOpenDialog|showQuickPick|showInputBox|showInformationMessage|stub|dispatchEvent|__studio|acquireVsCodeApi|executeCommand' \
  test/walks/preview.test.ts test/shared/previewPageFacts.ts test/integration/acceptance/previewWalk.ts \
  test/integration/acceptance/{rendering-core,layout-width,theme-zoom,toolbar-navigation}.acceptance.ts
```

Result: no page message, render hook, activation, manager or session call, and no stubbed dialog.
The only hits are three real VS Code commands in the acceptances
(`workbench.action.focusActiveEditorGroup`, and `workbench.action.files.revert` twice, to clean up
what a path typed).

Reads that use a test entry point of the extension, none of which drives it:

- the existing `waitForShownPreview` of `test/integration/acceptance/support.ts` reads the state of
  the active preview to wait for it;
- the 017 S1 acceptance (scroll suite) reads that state to wait for the refreshed preview;
- the 002 S1 acceptance (`projectFeatures.test.ts`) reads the rendered page from the host, as the
  test it completes already did, then reads the page the writer sees.

The acceptance of 012 S1 (`findInPreview.test.ts`) existed before this change and is not part of the
27 new ones; it activates the extension at its start.

#### Simulated inputs of the 27 walks

Each walk opens its preview (`openWalk`, or the "Open Preview" command in the simulated window).
Clicks, key presses, mouse wheel, `fill` and hover are Playwright input in the page.

| Path | Inputs |
|---|---|
| 001 S1 (window) | file opened, Open Preview, cursor moved, typing, undo |
| 001 S2 | none after opening |
| 002 S1 | none after opening |
| 003 S1 | typing, deletion of the typed text, typing |
| 003 S2 | none after opening |
| 004 S1 | hover, wheel |
| 004 S2 | pane width, Theme and Width presses |
| 005 S1 | setting set before opening, wheel, Width presses, preview closed and opened again |
| 005 S2 | pane width, setting changed |
| 006 S1 | Edit press, pane width, toolbar chevron |
| 006 S2 | pane width, Edit press, click on the first block, toolbar chevron, Width press |
| 007 S1 | wheel, Theme presses |
| 007 S2 | Theme presses, reduced-motion preference |
| 008 S1 | Theme presses, preview closed and another document opened |
| 009 S1 | pane width, Zoom in, preview closed and opened again |
| 010 S1 | toolbar chevron, preview closed and opened again |
| 011 S1 | heading chevron, typing, Refresh |
| 012 S1 | click, Ctrl+F, typing in the find field, Enter, Replace toggle, replacement, Replace all |
| 013 S1 | wheel |
| 013 S2 | wheel, setting changed |
| 014 S1 | contents button, contents entry |
| 015 S1 (window) | Open Preview, wheel, Edit press, click on a block, typing in the block editor, Ctrl+click on a link, Back |
| 016 S1 (window) | Open Preview, wheel, link click |
| 016 S2 | link click |
| 017 S1 (window) | setting set before opening, Open Preview, text editor scrolled, Anchor press, wheel, Refresh |
| 017 S2 (window) | Open Preview, setting changed, cursor moved, typing |
| 018 S1 | Theme, Width, heading chevron, file named in the save dialog, Export |

The walks only read the page otherwise (`evaluate`), with three observers that record and change
nothing: updated blocks, motion, and the toolbar hint (`addInitScript`).

#### Simulated input of the acceptances

One: PREVIEW-007 S2 sets the system's reduced-motion preference with Playwright's `emulateMedia`
(a state set before the walk). Everything else is real VS Code: its editor, its commands, its settings
and, for 018 S1, its own save dialog (`files.simpleDialog.enable`).

### Additions to the simulated window and the walk bench

#### Window (`test/walks/vscodeWindow.ts`)

| Addition | What it does | Real-window test that shows VS Code doing the same |
|---|---|---|
| `undo(file)` (with the list of typed texts) | removes the last typed text and announces the change with the undo reason | `test/integration/updateGlow.test.ts`: an undo of the typing glows |
| `controls.enableApplyEdit()` at install | an edit made in the preview reaches the document of the text editor | `test/integration/previewHistory.test.ts` |

The window has no new rule of its own about following, pairing or scrolling.

#### Bench (`test/walks/bench.ts`), not part of the window

- `settings` at opening and `setSetting`: the user's settings, and their change event.
- `deleteTyped`: removes the text `typeInEditor` typed last (a document edit, as `typeInEditor`).
- `reopen(file?)`: the tab is closed (panel disposed, page closed) and a preview opened in the same
  workspace.
- `answerSaveDialog(file)`: the file the user names in the next save dialog.
- `host.edits`: a count of the edits applied to the documents (read only), counted in the document
  store's `applyEdits`.

### Time of each walk (Windows, local, on an earlier state of the branch)

| Path | Seconds |
|---|---|
| PREVIEW-001 S1 | 2.6 |
| PREVIEW-001 S2 | 0.4 |
| PREVIEW-002 S1 | 0.3 |
| PREVIEW-003 S1 | 0.5 |
| PREVIEW-003 S2 | 0.3 |
| PREVIEW-004 S1 | 0.5 |
| PREVIEW-004 S2 | 3.7 |
| PREVIEW-005 S1 | 2.6 |
| PREVIEW-005 S2 | 0.4 |
| PREVIEW-006 S1 | 2.2 |
| PREVIEW-006 S2 | 2.8 |
| PREVIEW-007 S1 | 2.2 |
| PREVIEW-007 S2 | 2.1 |
| PREVIEW-008 S1 | 0.7 |
| PREVIEW-009 S1 | 0.6 |
| PREVIEW-010 S1 | 2.3 |
| PREVIEW-011 S1 | 1.0 |
| PREVIEW-012 S1 | 0.6 |
| PREVIEW-013 S1 | 0.9 |
| PREVIEW-013 S2 | 0.4 |
| PREVIEW-014 S1 | 0.5 |
| PREVIEW-015 S1 | 2.7 |
| PREVIEW-016 S1 | 1.9 |
| PREVIEW-016 S2 | 0.9 |
| PREVIEW-017 S1 | 3.4 |
| PREVIEW-017 S2 | 1.9 |
| PREVIEW-018 S1 | 0.9 |

### Preview scenarios that had no test

| Scenario | Title | Test |
| --- | --- | --- |
| 002 S3 | Map a one-line block and a directive child | `test/core/render/renderReq.renderingCore.requirements.test.ts` "a one-line block carries no larger end line and a directive child the line of its directive" |
| 002 S4 | Hide leading frontmatter from the body | `test/core/render/mystFeatures.test.ts` "block source ranges stay absolute when leading frontmatter is stripped" |
| 002 S7 | Map image-only blocks | `test/core/render/mystFeatures.test.ts` "figures and plain images are mapped blocks with their closing source line"<br>`test/core/render/mystFeatures.test.ts` "image directives are mapped blocks spanning the directive's source lines"<br>`test/core/render/mystFeatures.test.ts` "a lone raw &lt;img&gt; block is a mapped block with a source line" |
| 003 S2 | A narrow image keeps its natural size | `test/core/preview/previewStyles.test.ts` "images never overflow the preview column and a narrow one is not stretched" |
| 003 S3 | Place inline images on the text line | `test/visual/scenarioDefinitions3.ts` "rendering-core/v23-inline-image-in-text-light-900" |
| 003 S5 | An existing file loads | `test/visual/scenarioDefinitions3.ts` "rendering-core/v23-inline-image-in-text-light-900" |
| 005 S3 | Keep unsupported include forms as placeholders | `test/core/render/renderReq.renderingCore.requirements.test.ts` "an include with :literal:, an empty argument or an other option stays a placeholder; :class: expands" |
| 005 S5 | Nested includes carry the outer directive line | `test/core/render/includeMapping.test.ts` "nested includes keep the outer directive lines and the marker" |
| 006 S1 | Stop include depth | `test/core/render/includeBudget.test.ts` "a chain of eight nested includes expands seven of them and leaves the eighth as a placeholder" |
| 007 S6 | Inert styling | `test/core/preview/previewStyles.test.ts` "build-dependent placeholders are muted, an unknown directive boxed and a citation dotted" |
| 010 S1 | Soft appearance after the first input | `test/page/modules/motion.test.ts` "CR 046: editors and menus appear softly only after a pointer or key press, never after a patch" |
| 011 S1 | The parse time does not grow with the directives | `test/build/mystSourcePatches.test.ts` "the esbuild plugin patches the MyST packages in memory: one line split per parse, same tightness and citations" |
| 012 S3 | The allow-list of tags | `test/core/render/mystRawHtml.test.ts` "inside an HTML block the tags of the allow-list are kept, the nine others are text and a removed container goes with its content" |
| 016 S3 | GitHub Flavored Markdown gallery | `test/visual/scenarioDefinitions2.ts` "gfm/v0${index + 2}-gfm-gallery-full-${theme}-${width}" |
| 017 S1 | Default cap in a wide pane | `test/visual/scenarioDefinitions1.ts` "chapter-max-width-dark-full" |
| 018 S1 | Paragraph first in read mode | `test/visual/scenarioAssertions.ts` "first-element-gap-${name}-read-900" |
| 018 S3 | Edit mode | `test/visual/scenarioAssertions.ts` "first-element-gap-${name}-${viewport.width}" |
| 019 S3 | First-block editor narrowed | `test/page/modules/firstClearance.test.ts` "P3: an open first-block editor keeps its 40px gap and gives up the width the toolbar covers"<br>`test/page/modules/firstClearance.test.ts` "P3: a hidden Start writing button (the editor replaced it) counts as an open first-block editor" |
| 020 S3 | Scrolled document | `test/page/diagReq.layout.requirements.test.ts` "a width mode change keeps the line at the reading position, with or without an anchor yet" |
| 022 S2 | Column off the pane centre | `test/page/runtimePageControls.test.ts` "T10b: a wide element is centred on the available area, not on the column" |
| 023 S2 | Sixteen-column table at 900 px | `test/page/tableBreakout.test.ts` "a sixteen-column table in a 900 px dark pane scrolls to its far column and the page does not scroll sideways" |
| 023 S6 | Short identifiers | `test/core/preview/previewStyles.test.ts` "overflowing content tables keep short cells whole and show scroll shadows"<br>`test/page/runtimeScroll.test.ts` "markWideTables marks short cells and the overflow of a wide table, never the properties table" |
| 024 S3 | Measured in document coordinates and for any toolbar state | `test/page/modules/firstClearance.test.ts` "CR 226: the part of the toolbar inside a narrow column is published as the size of the text float" |
| 025 S4 | Tables without a plain grid and other width modes | `test/page/tableBreakout.test.ts` "Auto keeps a table in the column when its minimum widths fit and breaks it out when they do not"<br>`test/page/tableBreakout.test.ts` "Auto gives a table holding a nested table the rule of its natural width" |
| 025 S5 | Table measured uncapped and rounded up | `test/page/runtimePageControls.test.ts` "T10b: a wide table gets its fractional max-content width rounded up, so no cell wraps" |
| 025 S6 | Table with row handles in edit mode | `test/core/preview/previewStylesGutter.test.ts` "T10: the auto measure lifts every cap, the row-handle one included"<br>`test/page/runtimePageControls.test.ts` "T10b: a table with row handles keeps their room left of it when it breaks out" |
| 025 S7 | A cell editor keeps the breakout of its table | `test/page/tableBreakout.test.ts` "Auto keeps the breakout of a table while a cell is edited, in every cell it moves to"<br>`test/page/tableBreakout.test.ts` "Auto keeps a table that fits the column in the column while a cell is edited"<br>`test/page/tableBreakout.test.ts` "Auto measures a table again on a real resize while a cell is edited" |
| 026 S5 | Icon set is well formed | `test/core/preview/creamTheme.test.ts` "toolbar theme icons are well-formed sibling svgs, one per mode" |
| 027 S4 | The host tells every open preview | `test/host/openPreviews.test.ts` "a theme change tells every open preview with the identity of its render, then draws each Markdown document again once" |
| 027 S6 | A Markdown document is drawn again | `test/host/openPreviews.test.ts` "a theme change tells every open preview with the identity of its render, then draws each Markdown document again once" |
| 027 S9 | The page reports the theme mode it was given | `test/page/runtimeScroll.test.ts` "cycles preview theme modes and restores the saved selection" |
| 028 S7 | The same colours on both hosts | `test/page/themeHostsInChromium.test.ts` "a forced mode paints the page and the toolbar the same on a dark host, a light host and a host with its own palette" |
| 028 S8 | The three mode blocks of the stylesheet | `test/core/preview/creamTheme.test.ts` "explicit themes override the same host colors, including the floating toolbar"<br>`test/core/preview/themeTokens.test.ts` "the forced theme modes set the neutral tokens, not the VS Code variables" |
| 029 S1 | Variables of the stylesheet | `test/core/preview/creamTheme.test.ts` "cream text and background pairs meet WCAG AA 4.5:1" |
| 029 S2 | Rendered pages | `test/visual/capture_page_checks.py` "check_forced_cream_theme" |
| 030 S2 | Variable not set by the host | `test/page/themeHostsInChromium.test.ts` "a theme variable the host does not set leaves the fallback written in the rule" |
| 030 S3 | Stylesheet without the map | `test/core/preview/themeTokens.test.ts` "the page stylesheet reads VS Code variables only through the token map" |
| 030 S4 | Map first | `test/core/preview/themeTokens.test.ts` "the page stylesheet reads VS Code variables only through the token map" |
| 031 S1 | Zoom in, one step | `test/page/runtimePageControls.test.ts` "T08: zoom buttons set the zoom variable, post the preference and keep the state" |
| 031 S2 | Zoom in, last step | `test/page/runtimePageControls.test.ts` "T08: a page starts at 100 % without a usable stored zoom, and the last step up reaches the limit" |
| 031 S5 | The zoom a page starts at | `test/page/runtimePageControls.test.ts` "T08: a page starts at 100 % without a usable stored zoom, and the last step up reaches the limit" |
| 031 S6 | The tooltips name the value a click gives | `test/page/runtimePageControls.test.ts` "T08: the zoom limits disable the buttons and post nothing more" |
| 031 S7 | A click at a limit changes nothing | `test/page/runtimePageControls.test.ts` "T08: the zoom limits disable the buttons and post nothing more" |
| 032 S3 | Wide pane | `test/visual/scenarioDefinitions2.ts` "theme-zoom/v${String(9 + index).padStart(2, "0")}-zoom-${zoom}-light-${width}" |
| 032 S4 | Narrow pane | `test/visual/scenarioDefinitions2.ts` "theme-zoom/v${String(9 + index).padStart(2, "0")}-zoom-${zoom}-light-${width}" |
| 035 S2 | Visual order | `test/page/toolbarPlaceInChromium.test.ts` "the toolbar is as wide as its first row, keeps its place while the text scrolls under it and covers it" |
| 035 S6 | Scrolling | `test/page/toolbarPlaceInChromium.test.ts` "the toolbar is as wide as its first row, keeps its place while the text scrolls under it and covers it" |
| 035 S7 | Nothing else makes room | `test/page/toolbarPlaceInChromium.test.ts` "the toolbar is as wide as its first row, keeps its place while the text scrolls under it and covers it" |
| 036 S3 | The chevron is shown when it is useful | `test/core/preview/previewStyles.test.ts` "CR 143: the chevron shows on hover, focus and while folded, and a folded block drops its spacing" |
| 039 S4 | At start and after each press | `test/page/runtimePageControls.test.ts` "P8: the collapse button hides rows 2 to 4, posts the preference and keeps the state" |
| 039 S5 | The collapsed choice is kept for the workspace | `test/host/openPreviews.test.ts` "a toolbar collapsed in one preview starts collapsed in the next page of the workspace" |
| 042 S5 | The three options | `test/core/find/findMatches.test.ts` "whole word does not match inside a longer word"<br>`test/integration/findInPreview.test.ts` "// Match case narrows the matches; Escape closes the bar."<br>`test/page/modules/findBar.test.ts` "match case, whole word and regular expression narrow the matches; a bad expression shows its reason" |
| 044 S2 | Skipped level | `test/page/modules/toolbarReq.requirements.test.ts` "a skipped heading level gives one band line per heading that is there" |
| 044 S7 | Comment chips | `test/page/runtimeScroll.test.ts` "the sticky band label leaves out comment chips and their hidden bodies" |
| 044 S8 | Out of range and not a number | `test/core/configuration/previewConfiguration.test.ts` "normalizes sticky heading depth to one through six levels"<br>`test/page/pageSettings.test.ts` "the sticky heading depth is rounded and clamped to 1..6, else 3" |
| 045 S2 | Pointer | `test/page/stickyBandInChromium.test.ts` "the band lets a click through, starts where the text starts and makes room for the open table of contents" |
| 045 S3 | Text aligned with the column | `test/page/stickyBandInChromium.test.ts` "the band lets a click through, starts where the text starts and makes room for the open table of contents" |
| 045 S6 | Table of contents reserve | `test/page/stickyBandInChromium.test.ts` "the band lets a click through, starts where the text starts and makes room for the open table of contents" |
| 045 S8 | Flat, bold style with a rule | `test/page/stickyBandInChromium.test.ts` "the band is flat and bold, with the rule of the first heading below it" |
| 045 S11 | Back to the top | `test/page/runtimeScroll.test.ts` "the sticky band is marked as having content scrolled under it only below the top" |
| 046 S1 | Deep allowance | `test/page/modules/toolbarReq.requirements.test.ts` "at depth six a band of one line reserves the room of six lines" |
| 046 S3 | Layout changes with the band | `test/page/runtimeScroll.test.ts` "caps sticky heading convergence at three passes" |
| 047 S4 | Each press runs the layout update once | `test/page/modules/tocColumn.test.ts` "the toggle opens the TOC, posts the preference, remembers it and builds the entries" |
| 048 S2 | Wide pane | `test/page/tocColumnInChromium.test.ts` "the open column takes 256 px on a wide pane and only its rail on a narrow one" |
| 048 S3 | Pane width | `test/page/tocColumnInChromium.test.ts` "the open column takes 256 px on a wide pane and only its rail on a narrow one"<br>`test/core/preview/previewStylesGutter.test.ts` "a narrow pane with the TOC on pads the content for the 16px rail and keeps the overlay under the toolbar tooltip" |
| 048 S5 | Text and tables stay clear in Margin and Full width | `test/page/tocColumnInChromium.test.ts` "the text and a wide table end before the open column in Margin, Full width and at 200 % zoom" |
| 048 S6 | Zoom 200 | `test/page/tocColumnInChromium.test.ts` "the text and a wide table end before the open column in Margin, Full width and at 200 % zoom" |
| 049 S4 | Landmark | `test/page/tocColumnInChromium.test.ts` "the open column takes 256 px on a wide pane and only its rail on a narrow one" |
| 049 S8 | Same text twice | `test/page/modules/tocColumn.test.ts` "folding one of two headings with the same level and text folds that one only" |
| 051 S1 | Start disabled | `test/page/toolbarPlaceInChromium.test.ts` "the toolbar is as wide as its first row, keeps its place while the text scrolls under it and covers it" |
| 051 S4 | Press posts a move | `test/page/runtimePageControls.test.ts` "T11: Back and Next post previewHistoryGo and follow previewHistoryState" |
| 051 S6 | Document cannot be opened | `test/session/toolbarReq.requirements.test.ts` "a move to a document that cannot be opened warns and leaves the history as it was" |
| 053 S6 | With a request | `test/session/toolbarReq.requirements.test.ts` "a link message without a request records the page state and follows nothing" |
| 053 S10 | Request that is not a string | `test/core/protocol/pageToHost.test.ts` "previewLink refuses a request that is not a string" |
| 054 S2 | Same request twice | `test/page/modules/toolbarReq.requirements.test.ts` "two links with the same request are looked up once" |
| 054 S8 | No answer for another render | `test/session/toolbarReq.requirements.test.ts` "a discovery of another render gets no answer" |
| 054 S11 | Requests within the bounds | `test/core/protocol/pageToHost.test.ts` "previewLinkDiscover accepts no request and as many and as long requests as the limits allow" |
| 057 S4 | A target that is missing or not a regular file | `test/session/previewNavigator.test.ts` "a link to a missing file or to a folder is blocked with its reason" |
| 058 S1 | One match | `test/session/previewNavigator.test.ts` "a wikilink opens the one note of the workspace with its name, else the note beside the document, else it is blocked" |
| 058 S3 | Name with or without an extension, with or without a folder | `test/session/previewNavigator.test.ts` "a wikilink name gets .md only without an extension, and a name with a folder is not searched" |
| 058 S4 | Several files match | `test/session/previewNavigator.test.ts` "discovers bare wikilinks before accepting an active-root sibling"<br>`test/session/previewNavigator.test.ts` "several notes of the name block the wikilink, unless all but one are outside the workspace" |
| 058 S5 | No file matches | `test/session/previewNavigator.test.ts` "a wikilink opens the one note of the workspace with its name, else the note beside the document, else it is blocked" |
| 058 S6 | A match outside the workspace does not count | `test/session/previewNavigator.test.ts` "several notes of the name block the wikilink, unless all but one are outside the workspace" |
| 060 S2 | Unknown fragment | `test/session/toolbarReq.requirements.test.ts` "an anchor with no source line is sent to the page as the value only" |
| 061 S10 | Boolean | `test/core/protocol/pageToHost.test.ts` "the anchor mode message takes a boolean and nothing else" |
| 061 S11 | Not a boolean | `test/core/protocol/pageToHost.test.ts` "the anchor mode message takes a boolean and nothing else" |
| 062 S5 | A cursor move alone | `test/host/openPreviews.test.ts` "a cursor move without a scroll posts nothing to the preview, a scroll of the editor posts the cursor line" |
| 062 S6 | Marking and scrolling | `test/page/runtimeScroll.test.ts` "marks editor selection without moving the preview when following is disabled"<br>`test/page/runtimeScroll.test.ts` "following the editor scrolls to the line and marks its block, and a message with no selection line marks the line's block" |
| 072 S1 | Palette bottom edge of the first-block editor | `test/page/modules/firstClearance.test.ts` "P3: an open first-block editor keeps its 40px gap and gives up the width the toolbar covers"<br>`test/page/modules/firstClearance.test.ts` "P3: a first-block editor in a pane too narrow to be narrowed is pushed below the toolbar" |
| 072 S2 | Toolbar bottom edge for the sticky palette | `test/page/modules/firstClearance.test.ts` "P4: the toolbar's bottom edge is published for the sticky palette only where it overlaps the column" |
| 076 S3 | Tables that keep their own look | `test/visual/capture_table_row_colours.py` "check_table_row_colours" |
| 077 S2 | Tokens of a supported language are coloured | `test/core/render/codeBlockComfort.requirements.test.ts` "the tokens of a rust block and of a python block carry the Dark+ colour classes the stylesheet defines" |
| 007 S4 (its earlier test did not check it) | Bibliography directive | `test/core/render/renderReq.renderingCore.requirements.test.ts` "a {bibliography} directive shows the generic placeholder with its warning, a document without it none" |

#### Corrected markers

| Marker removed or moved | Test | Why it was wrong | Now |
| --- | --- | --- | --- |
| 003 S1, S4 | html-policy "strips figure images that escape even the workspace root" | it tests path refusal, not a scenario of 003 | none; S1 is on the previewStyles image test, S4 on visual v19-missing-image |
| 007 S4 | mystFeatures "project-scoped roles and directives degrade to labelled placeholders" | no bibliography assertion | 007 S1 stays; S4 is on the new test of renderReq.renderingCore |
| 012 S5 | mystPaletteRendering collapsible section; mystRawHtml picture sources | both are about allowed HTML, S2 | 012 S2 |
| 014 S4 | frontmatterValue, five tests | S4 is not what they assert | 014 S3 |
| 026 S2, S3 | diagReq.themeZoom "an unknown theme mode is ignored" | unknown modes belong to WORK-028 | WORK-028 S5 |
| 026 S2 | runtimePageControls "fresh workspace"; visual handbook-forced-cream | neither clicks from Cream | 026 S3 and 028 S3; 026 S2 is on runtimeScroll "cycles preview theme modes" |
| 028 S1 | creamTheme "cream defines a light warm palette" | S1 is a rendered White pane | 028 S4 stays |
| 042 S1, S2 | findMatches (whole word, empty matches), findIndex (two tests), findInPreview "Match case" | S2 is the folded section | 042 S4, S5, S7; S2 moved down to the folded-section step of findInPreview |
| 044 S1, S4 | previewConfiguration and pageSettings depth tests | they assert clamping | 044 S8 |
| 046 S4 | runtimeScroll convergence; capture_page_checks stress_sticky_heading_scroll | convergence is S3; the capture asserts no S4 | 046 S3; capture keeps S5 |
| 048 S7, S8 | tocColumn rail, hover, Escape, close tests | page-script tests of S4, no layout | 048 S4; S3, S7, S8 are on previewStylesGutter |
| 049 S3, S6 | tocColumn left-out headings, comment chip, list items off | they assert S2 | 049 S2 |
| 051 S3 | previewStyles toolbar rows; visual v30 | neither sends a non-true value | new test "only the value true enables Back and Next" |
| 052 S2, S6, S8, S9, S12 | navigationHistory (cap, depart, restore), runtimeScroll history move, studioTabNavigation fixed preview | titles of other scenarios | 052 S10, S8, S3, S4; S6 has a new test, S9 is on the per-panel history test |
| 053 S4, S8 | toolbarReq "Enter or Space on a link" | neither the host nor frontmatter | 053 S1, S3 |
| 054 S1, S3, S9, S12 | toolbarReq no observer; eventFanOut search; linkNavigation rescan, xmpp, discovery | titles of other scenarios | 054 S4, S5, S6, S1; S9 is on the failed discovery test |
| 057 S3 | previewNavigator second folder | no symbolic link in it | 057 S1 stays; S3 on the symlink test |
| 058 S2 | previewNavigator "discovers bare wikilinks before accepting an active-root sibling" | it asserts S4 | 058 S4 |
| 059 S2, S6 | previewNavigation.holes blocked link; empty fragment | 056 behaviour; no frontmatter marker | 056 S2 and 059 S4 stay |
| 061 S1, S2, S7 | core toolbarReq initial state; pageStateMessages validators | initial state is S2; validators are not initial state | 061 S2; S7 is on the session alignment test |
| 062 S3 | runtimeScroll "marks editor selection", visual v31 | both have the setting on | 062 S4, S6; S3 on pageSettings and settingsRegistry |
| 065 S2 | previewStyles toolbar rows | static markup, no command | 065 S1 stays |
| 005 S2 (StRS) | visual layout-width/v85 | the StRS path is walked by the walk | walk and acceptance |

</details>

## Internal references

CR-708 walks-preview.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
