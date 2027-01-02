# Use case walks: the editing area, Tested by and Accepted by

## Goal

On the published requirements site, every path of the 19 editing use cases shows a test under "Tested by" and a test under "Accepted by". Today none of the 33 paths has a "Tested by", and 29 have no "Accepted by".

The change also gives a test to each of the 207 editing scenarios (SwRS) that no test marks today.

The product does not change: nothing under `src/` is edited.

This change comes after `strs-walks-trust` (CR-697), which builds the walk bench `test/walks/`.

## Words

- **Path**: one declared way through a use case, `S1`, `S2`..., in the `scenarios:` of a StRS.
- **Walk**: a test that goes through every step of a path, in order, and checks its final result.
- **Tested by**: a walk marked `@tests_req <StRS-ID>#S<n>`, outside `test/integration/`.
- **Accepted by**: a walk marked `@accepts_req <StRS-ID>#S<n>`, in real VS Code.
- **Walk bench**: `test/walks/bench.ts` of CR-697. The Studio's real host logic, over files in memory, drives the built page in Chromium.

## Decisions

All are the owner's, from the grill of the parent item and of `strs-walks-trust`.

| Decision | What it means here |
| --- | --- |
| Every declared path, both columns | The 33 paths each get a "Tested by" and an "Accepted by". |
| A use case that cannot be tested takes a waiver | None is planned. The owner agrees to each one, one by one; being slow or expensive is no reason. |
| One change per product scope (strs-acceptance-Q1) | Only the `editing` scope is walked here. |
| "Tested by" comes from the real host logic in memory (Q2) | All 33 walks run on the walk bench. |
| Existing partial tests first, SwRS markers kept (Q3) | 15 of the 29 missing acceptances complete a test that exists. 14 are new. |
| CI unchanged (Q4) | Acceptance and integration run on pushes to `main` and on demand. |
| Strict marker rule unchanged (2026-11-26) | A walk makes every step through the product: no page message posted by the test, no test hook, no faked answer of the host. |
| One test may carry both markers when the product is the built package (walks-trust-Q2) | Not used: the product of these use cases is the editor. |
| The waiver shows at the final coverage-mode switch (walks-trust-Q1) | Nothing about the waiver is built here. |
| Any other exception to the strict marker rule goes to the owner | See question 2. |
| Running batch: batch-16. Spec critic: no | |

## State at `c1884361`

- 19 live StRS, 33 paths. Four paths have an acceptance: EDIT-004 S2, EDIT-005 S1, EDIT-006 S1 and EDIT-016 S1. Those tests were read against their paths. They make every step, so they stay as they are.
- 140 SwRS, all `proposed`, with 732 scenarios. 207 scenarios, on 97 SwRS, have no test marker.
- StRS EDIT-003, EDIT-006, EDIT-009 and EDIT-015 are `approved`. Their text is not touched.
- The e2e groups `block-editing` and `palette-slash` exist in `test/shared/e2eGroups.ts`, with no acceptance file.

## What changes

### 1. What the walk bench gains

These are additions to `test/walks/bench.ts`. Each is an option that the other walks do not see. Another scope's change may have added one by then: it is reused, not doubled.

| Addition | Why |
| --- | --- |
| **Undo in the document.** The document keeps a history. An edit that asks for its own undo step is one step; plain edits that follow one another are merged, as VS Code does. The change is announced with the reason `undo`. The model is `src/host-web/webDocumentStore.ts`, which keeps a history but does not merge. | EDIT-007, EDIT-009 S1 |
| **VS Code's keys.** The page lets some keys through to VS Code. The bench reads `contributes.keybindings` in `package.json` and, while the host says a text box is being edited (`setPreviewEditing`), runs the edit command bound to the key, as `src/host-vscode/activation.ts` does. | Undo in the text box: EDIT-015, 017, 018, 019 |
| **The page's saved state.** `getState` and `setState` keep their value for the life of a panel, also when its page reloads. | EDIT-002 S2 |
| **A workspace memory that lasts.** What the host stores for the workspace is still there when a second preview opens. | EDIT-011 S1 |
| **User settings that change.** The walk sets a setting as the writer does, and the session hears of it. `strs-walks-diagrams` plans the same addition. | EDIT-002 S2, EDIT-010 S2 |
| **The file dialog.** The walk names the file the writer will pick, among the files of the workspace. The host's own code then checks it and answers the page. | EDIT-013 S1 (question 2) |
| **The clipboards.** The host's clipboard can be filled and read. The browser context has the clipboard permissions, as in `test/embed/editing.test.ts`. | EDIT-008, 009 S2, 010, 016 |

On the bench, "one undo step" proves what the Studio asks of its host. That VS Code really merges typed edits into one step is proved by the acceptance.

### 2. The 33 walks

- **"Tested by"**: `test/walks/editing.test.ts` for EDIT-001 to EDIT-010, and `test/walks/editing-palette.test.ts` for EDIT-011 to EDIT-019. A file is split before it passes 1,500 lines.
- **"Accepted by"**: the place in the last column. "New" is an acceptance file of section 3; a name is an existing test, completed as section 3 says.
- The two walks of a path use the same document text where they can. New fixtures go in `test/integration/fixtures/acceptance/block-editing/` and `palette-slash/`.
- A walk covers the steps of its path, with every state a step names. It does not cover the `Option` lines: the SwRS tests do.

| Path (`StRS-MDOKFSTUDIO-...`) | The walk | Accepted in |
| --- | --- | --- |
| EDIT-001 S1, tick a task | Click the checkbox of a `[ ]` task. One character of the source changes, one undo step is made, the preview refreshes once, the box is ticked. | `checkboxToggle.test.ts` |
| EDIT-002 S1, turn edit mode on and off | Click Edit: the button shows it and the text does not move. Open a block, type, click Edit again: the text is saved, and no editor, selection or hover outline is left. | `scenarioEditModeNoReflow` |
| EDIT-002 S2, reopen a document | Waits for question 1. | new, `block-editing` |
| EDIT-003 S1, edit a block in place | Click a paragraph. Its frame opens in its place with its raw Markdown, its line range, the keys, Done and Cancel. Type in it. | `scenarioEditAffordances` |
| EDIT-004 S1, type, then finish | Type and wait: the text reaches the document as one small replacement, with no new render. Press Done: the editor closes, and the block is rendered once with the text. | `scenarioParagraphBlurCommit` |
| EDIT-004 S2, leave while typing | Type, then at once follow a link; the same with Back, and with another document. The text is saved each time and no editor is left. | done |
| EDIT-005 S1, type a list | Enter at the end of a nested item: the next line starts with the same marker and indentation. | done |
| EDIT-005 S2, move on to the next block | Change a text, then press ArrowDown on its last line. The text is saved, and the next block's editor is open with the caret at its start. | `scenarioArrowNavigation` |
| EDIT-006 S1, add a block between two blocks | Click the plus button, type, press Done. The block is between its neighbours, with one blank line on each side. | done |
| EDIT-006 S2, start an empty document | In an empty document, click Start writing. The editor of the first block is open. | `scenarioInsertBlocksFromPreview` |
| EDIT-006 S3, write on a blank line | A document with extra blank lines shows them. Click one and type. The text replaces that line only, and the other blank lines stay. | new, `block-editing` |
| EDIT-007 S1, move a block with an arrow | Click the arrow of an insert point. The two blocks are swapped, their separator kept, with one render. One undo puts them back. | new, `block-editing` |
| EDIT-007 S2, move a block with the keyboard | Alt+ArrowDown on a focused block. It is swapped, it keeps the focus, one render. One undo puts it back. | `scenarioBlockMoveKeys` |
| EDIT-007 S3, move a list item | Drag an item of an ordered list by its handle. The item is moved and the numbers follow, one render. One undo puts it back. | `scenarioOrderedDragAndUndo` |
| EDIT-008 S1, select, copy and paste blocks | Shift+click selects three blocks and opens no editor. Copy: the clipboard holds their exact Markdown. Paste: new blocks follow the selection. | `scenarioBlockSelection` |
| EDIT-009 S1, edit a block and undo it | In a CRLF document, type in a block and finish. The change is minimal and CRLF is kept everywhere. One undo restores every byte. | `scenarioTypingUndoGrouping` |
| EDIT-009 S2, cut blocks and paste them | Select blocks and cut: they are on the clipboard, and gone with one separator. Select another block and paste: they follow it. | `scenarioCutCopyListBeforeBlankLines` |
| EDIT-010 S1, copy a selection verbatim | Select from a paragraph to a table row and copy. The clipboard holds the exact source as text, and the rendered selection as HTML without the Studio's buttons. | `scenarioRawCopy` |
| EDIT-010 S2, copy a cut construct | Set `preview.rawCopy.balanceEdges`. Select from inside a bold word and copy: the text has the missing delimiters, and the HTML is there too. | `scenarioRawCopy`, second part |
| EDIT-011 S1, switch the palette mode | In a text box, press Ctrl/Cmd+Shift+M: the focus is on the mode select. Choose another mode: the buttons change. Close the preview and open a new one: its palette has the same mode. | new, `palette-slash` |
| EDIT-012 S1, press a button and keep writing | The palette is a toolbar on top of the frame, and still in view after scrolling down a tall editor. Press Bold: the focus stays in the text. Press Done: the edit is saved and the editor closed. | `scenarioPalette` |
| EDIT-012 S2, see the palette appear softly | Open an editor with a click, a popover, then the slash menu. Each one starts transparent and ends fully shown. | new, `palette-slash` |
| EDIT-013 S1, insert an image | Press Image. The file dialog opens and the editor stays open. Pick a file in a subfolder: `![name](folder/file.png)` is in the text. | new, `palette-slash` |
| EDIT-013 S2, colour a selection | Press Colour. The picker has its two tabs, 16 swatches, a code field and Remove. Pick a swatch: the selection is in a colour span. | new, `palette-slash` |
| EDIT-014 S1, refer to a label | A document with two labels, and a third inside a code fence. Press Reference: the two labels are listed. Choose one: `` {ref}`label` `` is in the text. | new, `palette-slash` |
| EDIT-014 S2, fence code in a language | Press Code block: `text` comes first, then the languages, sorted and each once. Choose one: the lines are in a fence of that language. | new, `palette-slash` |
| EDIT-015 S1, run a slash command | Type `/`: the menu lists the commands of the mode. Type `h2`: Heading 2 is first. Enter: the heading is written, and one undo brings `/h2` back. | `scenarioSlashMenu` |
| EDIT-015 S2, find a command by another name | Type `/hr`, another name of the horizontal rule: its command is lit. Click it: the rule is in the text. | new, `palette-slash` |
| EDIT-016 S1, paste a screenshot | Paste a PNG. It is saved beside the document as `image.png`, byte for byte. Its reference is a paragraph of its own. | done |
| EDIT-016 S2, paste rich text | Paste HTML with a heading, bold, a link and a list over a selection. The selection becomes the Markdown of each element. | new, `palette-slash` |
| EDIT-017 S1, bold a word, take it back | Select a word and press Bold: it is in two asterisks. One undo: the text is as before. | new, `palette-slash` |
| EDIT-018 S1, insert an alert | GFM palette. Press Alert: the lines are quoted under `> [!NOTE]`, with the five types listed. One undo: the text is as before. | new, `palette-slash` |
| EDIT-019 S1, wrap lines in an admonition | MyST palette. Press Admonition and choose a type: the lines are in a colon fence of that type. One undo: the text is as before. | new, `palette-slash` |

"Done" means the acceptance exists already. The bench walk is still to write.

### 3. The acceptances

**Tests to complete, in place.** They stay in the integration run, and keep their SwRS markers, their assertions and their captures. The ones without a file name are in `test/integration/realInput/`.

| Test | What it lacks for its path |
| --- | --- |
| `test/integration/checkboxToggle.test.ts` | the count of renders after the click |
| `editorWidgets.ts`, `scenarioEditModeNoReflow` | the state of the button; edit mode turned off over a changed editor, then over a selection and a hovered block |
| `editorWidgets.ts`, `scenarioEditAffordances` | the raw Markdown, the line range and the keys shown in the frame |
| `blockKeys.ts`, `scenarioParagraphBlurCommit` | the autosave seen before the editor is left, its size, and the count of renders |
| `blockKeys.ts`, `scenarioArrowNavigation` | a text changed before the arrow, its save, and the place of the caret |
| `renderPatching.ts`, `scenarioInsertBlocksFromPreview` | only its marker: its first part is the whole path of EDIT-006 S2 |
| `blockKeys.ts`, `scenarioBlockMoveKeys` | the undo, which its comment announces but no line makes, and the count of renders |
| `test/integration/listItemMoves.ts`, `scenarioOrderedDragAndUndo` | the count of renders |
| `blockKeys.ts`, `scenarioBlockSelection` | the paste, added after its check that selecting changes nothing |
| `textEditing.ts`, `scenarioTypingUndoGrouping` | a second round on a CRLF document |
| `blockKeys.ts`, `scenarioCutCopyListBeforeBlankLines` | the paste of the cut blocks at another place |
| `rawCopy.ts`, `scenarioRawCopy`, both parts | the HTML on the clipboard |
| `textEditing.ts`, `scenarioPalette` | the name and place of the palette, a tall editor, and Done instead of Escape at the end of one edit |
| `textEditing.ts`, `scenarioSlashMenu` | the commands listed before the query |

An undo made for a walk is a real key press in the text editor that shows the document, as `checkboxToggle.test.ts` does.

**New acceptance files**, both trusted windows with the helpers of `support.ts`:

- `test/integration/acceptance/block-editing.acceptance.ts`: 3 paths (EDIT-002 S2, EDIT-006 S3, EDIT-007 S1);
- `test/integration/acceptance/palette-slash.acceptance.ts`: 11 paths.

**Why these are new.** `blankLines`, `blockMove`, `paletteMode` and `imagePicker.test.ts` post page messages, and `mystPickers.test.ts` calls the host directly. The strict rule refuses both. These tests stay, with their markers.

Notes for the coder:

- **The file dialog (EDIT-013 S1).** The existing tests replace `showOpenDialog`, which a walk may not do. With the user setting `files.simpleDialog.enable`, VS Code opens its own dialog inside the window, and the test types the path in it. The clip `docs/demo-video/clips/export-html/` already uses this setting. It is put back at the end.
- **Rich text (EDIT-016 S2).** Put real HTML on the clipboard with `navigator.clipboard.write`, then press Ctrl/Cmd+V. In VS Code the call is made in the workbench page. `pasteUrl.test.ts` shows that a real paste of plain text works there.
- **The screenshot (EDIT-016 S1).** The accepted test sends a paste event that holds the PNG, because no image could be put on the clipboard. On the bench, use the real clipboard.
- **The mode select (EDIT-011 S1).** Change it from the keyboard. The list that macOS opens cannot be driven, so there `selectOption` is used, as in `scenarioFigureInsert`.
- **The soft fade (EDIT-012 S2).** The fade lasts 120 ms, so record its start and end from the page's own animation events, not with timed reads. The walk sets the system preference to "no reduced motion" first.
- **CRLF.** `withFixturePreview` turns CRLF into LF, so a CRLF document needs its own set-up.
- **Stored choices.** The acceptance windows start with the MyST palette (`storedChoices.ts`). EDIT-011 and EDIT-018 change the mode through the select, and the next test must not depend on it.

### 4. The 207 scenarios with no test marker

Each of the 97 SwRS already names at least one test file in its verification notes or markers. For most scenarios a test probably exists there without its marker. The coder reads it against the scenario, completes it if a row is missing, and adds the marker.

| Part | Scenarios (`SwRS-MDOKFSTUDIO-EDIT-...`) |
| --- | --- |
| Blocks (76) | 001 S3; 002 S4 S6 S7 S8; 004 S4; 006 S3; 007 S1 S2 S3; 008 S6 S8 S11 S12; 009 S5; 012 S3; 013 S5 S7; 014 S4 S6 S7; 015 S2 S3 S4 S7; 016 S3 S8; 017 S1 S3 S6; 018 S6; 019 S4; 020 S1 S6 S10; 021 S1 S2; 023 S9; 024 S4; 025 S2 S3 S5 S6 S7; 026 S5; 027 S4 S6 S8; 028 S3 S5 S6; 029 S2; 030 S3 S6; 031 S1; 032 S1 S3 S5 S9 S10; 033 S4 S8; 034 S1 S2 S7; 035 S2 S3 S4 S7 S9; 039 S2; 042 S3 S8; 047 S1; 051 S7; 052 S5 |
| Raw copy (12) | 055 S2; 056 S2; 057 S2; 058 S2; 059 S2; 060 S2; 064 S1; 065 S1; 067 S2; 068 S1 S2; 069 S3 |
| Palette and pickers (74) | 072 S4 S5 S8; 074 S2; 076 S1 S3 S4 S5; 077 S7; 078 S2 S4; 079 S5; 080 S6; 081 S3; 082 S2 S3; 083 S1 S3 S5; 084 S6 S7; 085 S2 S5 S6; 086 S2 S4 S6; 087 S3 S4 S5 S6; 088 S2; 089 S2 S5; 090 S2 S4 S5; 091 S5; 093 S2 S4; 095 S2; 096 S1 S2 S4 S5; 097 S2; 098 S1 S3 S4 S5; 099 S3; 100 S3; 101 S3; 102 S4; 103 S2 S3; 104 S3 S4 S6 S8; 105 S4 S6 S8 S9; 106 S1 S2 S3 S6; 107 S2 S5; 108 S1 S2 S6; 109 S4 |
| Paste (12) | 111 S1 S2; 112 S2 S4 S5; 113 S1 S2 S3 S4 S7; 114 S2 S3 |
| Slash menu (22) | 115 S2 S3 S4; 116 S3 S6 S8; 117 S2 S4; 118 S2 S3 S6 S7 S8; 119 S1 S2 S4; 120 S1 S2 S4; 121 S3 S4 S5 |
| Other keys and actions (11) | 122 S4; 123 S1 S2 S4; 125 S2; 129 S2 S3 S8 S9; 131 S4; 132 S2 |

The notes of some SwRS say that a case is "untested" or "deduced from the code". Those tests are to write. Known ones: 013 S5, 076 S5, and rows of 083 S5, 100 S3, 102 S4, 105, 108 S6 and 112.

The rules are those of CR-505:

- A missing test goes beside the tests of the same SwRS, or on the cheapest bench that can see the behaviour.
- A scenario is removed only when another one says the same thing, or when it cannot be observed. Each removal is listed in the pull request with its reason, and logged.
- A marker block names at most 3 requirement ids: a second block goes at the assertion it names.

**Marker repairs.** The scopes were renumbered on 2026-12-16. The coder reads each `@tests_req` of the 140 editing SwRS against its test, and moves a marker that names the wrong scenario. The pull request lists the corrections, or says there were none.

### 5. CI wiring

- `.github/workflows/ci.yml`: `block-editing` and `palette-slash` join the matrix of `acceptance`, in the order of `e2eGroups.ts`. `test/build/test_workflows.py` checks it.
- The job allows 5 minutes and its test step 3, set from the trust shard alone, unless another walk change has raised them. The limits are set again from the first heavy run, by the existing rule: about twice the slowest shard's healthy time, never above 30 and 20 minutes, and never raised to make a red run pass. For that first run they are 30 and 20 on the branch.
- An acceptance file is split in two when its healthy time passes 7.5 minutes, half its launch deadline.
- The bench walks run in the job `visual`, by the pattern CR-697 adds to `test:breakout`. No job and no trigger is added.
- `scenarioPalette`, `scenarioSlashMenu` and the checkbox test are also in the default stress plan. Their new steps must keep the margin that `test/build/hangWatchdog.test.ts` checks, and the two `stress` jobs green.

### 6. Requirements and documentation

- `requirements/guidelines/project.guidelines.md`, "Benches", and `docs/how-we-test.md`, "Groups with acceptance files": add the two groups. `test/site/howWeTest.test.ts` checks the second.
- SwRS notes that stop being true are corrected, such as "not tested" where a test now exists.
- StRS-MDOKFSTUDIO-EDIT-002: as question 1 is answered. The text of the other 18 StRS does not change.
- `just requirements-update`, its generated files, and a dated entry in `requirements/tiers/log.md`.

### 7. Order of the commits

Each commit leaves `just check` green:

1. the bench additions, with the walks and acceptances of EDIT-001 to EDIT-010, and the shard `block-editing`;
2. the walks and acceptances of EDIT-011 to EDIT-019, and the shard `palette-slash`;
3. the 207 scenarios and the marker repairs, one commit per part of the table.

## Where each part runs

| Host | Walks (bench) | Completed tests | New acceptance files |
| --- | --- | --- | --- |
| Windows, developer | run with Chromium | `npm run test:integration` | `npm run test:acceptance -- --group block-editing`, then `palette-slash` |
| Linux, pull request | `visual` | on demand (`-f heavy=true`) | on demand (`-f heavy=true`) |
| Windows, pull request | not run | not run | not run |
| Linux, push to `main` | `visual` | `integration` | `acceptance (block-editing)`, `acceptance (palette-slash)` |

The keys differ by system: Cmd on macOS, Ctrl elsewhere. The walks use the existing `MOD` helper.

**What a runner lacks** compared with a developer's machine: an installed VS Code (it is downloaded) and a real display (Xvfb stands in).

**What only CI can prove**: HTML on the clipboard and VS Code's own file dialog under Xvfb, and the time added to `visual`, `integration`, `stress` and `acceptance`.

## Out of scope

- Any change under `src/`. A bug found on the way is reported, not fixed here.
- The other 12 scopes, table editing included, and the `Option` lines of the paths.
- The switch of the coverage mode, the check that refuses a path with no "Tested by", and the waiver display: they are the last change of the series.
- A waiver on any StRS.
- A new CI job or trigger.

## Evidence

Every check reads the files of the head under test.

- **C1**: a count over the declared paths of the live editing StRS gives 33 paths, 33 with a `@tests_req` outside `test/integration/` and 33 with an `@accepts_req`. Over all scopes, the "Tested by" gap is 33 smaller than on the base of the pull request, and the "Accepted by" gap 29 smaller.
- **C2**: the built site shows, on each of the 19 use case pages, at least one file under "Tested by" and one under "Accepted by" for every path.
- **C3**: `STUDIO_REQUIRE_CHROMIUM=1` with `npm run test:breakout` runs the 33 editing walks, none skipped, on Windows locally and in the job `visual`.
- **C4**: each bench walk fails when its path is broken. For each one the pull request names the temporary break in `src/` and the assertion that failed; the breaks are not committed.
- **C5**: a heavy run on the branch is green for `integration`, `stress`, `acceptance (block-editing)` and `acceptance (palette-slash)`. The logs name the 29 new or completed acceptances. The pull request gives the run's link, the measured times and the limits set from them.
- **C6**: a search in `test/walks/editing*.test.ts` and in the two new acceptance files finds no `sendPreviewMessageForTests`, no replaced `showOpenDialog`, and no other call of a test hook that acts in place of the writer.
- **C7**: the EDIT-013 S1 acceptance leaves a screenshot of VS Code's own file dialog open over the editor. It shows no user name and no home folder.
- **C8**: the EDIT-009 S1 walks compare the document byte for byte, in both columns: CRLF everywhere after the edit, and the first text after one undo.
- **C9**: the 14 completed tests keep all their earlier assertions and captures. The pull request lists what was added to each.
- **C10**: every scenario of the 140 editing SwRS has a test marker. The pull request has a table of the 207: the test marked, completed or written, or the removal with its reason. It also lists the markers corrected.
- **C11**: `just check` passes, `check-markers` and `requirements-lint` included, with no growth of a baseline.
- **C12**: the pull request CI is green at the final head. The pull request gives the time of `visual` before and after (5 min 32 s of its 12 minutes on `main` at run 51848920697, before CR-697).
- **C13**: the difference with the base holds no file under `src/`, no text change in an approved StRS, and no StRS with `acceptance_exemption: true`.

## The coder stops and reports when

- a path cannot be walked because the product does not do what the path says;
- a path seems impossible to test: a waiver is the owner's decision, never the coder's;
- a walk would need a message posted by the test, a test hook or a faked answer to pass;
- HTML cannot be put on the clipboard of the VS Code window, or VS Code's own file dialog cannot be driven there;
- the job `visual` goes past three quarters of its limit (9 minutes) with the new walks.

## Questions for the Chief of Staff

1. **What should EDIT-002 S2 say?** The path says that a new preview "opens in the edit mode last chosen". The product does not do that. Since commit `b84b0585` (2026-11-03), a new preview always starts in reading mode, and only a reload of the same document keeps edit mode. `SwRS-MDOKFSTUDIO-WORK-029`, the diagram of the same StRS and `scenarioEditModeNoReflow` all say so. `requirements/tiers/log.md` already records this as a question waiting for the owner.
   - **Recommended:** correct the StRS to what the product does. S2 becomes "Reload a document in edit mode": the preview is in edit mode, its page reloads, and it is in edit mode again (WORK-029). The statement, the user need and the line "remembered per workspace" are corrected too. EDIT-002 is `proposed`, so no approval is needed. Both walks reload the page by changing `preview.rawCopy.balanceEdges`, as `scenarioRawCopy` does.
   - Otherwise, the product changes to reopen in edit mode. That is another change, and S2 stays without a walk until it is done.
   - The other 32 paths do not depend on the answer.
2. **On the bench, may the walk play two acts the writer makes outside the page?** These are choosing a file in the system's dialog (EDIT-013 S1), and undoing in the text editor that shows the document (EDIT-007 S1 to S3, EDIT-009 S1). The bench has neither a dialog nor a text editor. The walk would name the file, or ask for the undo, and the Studio's real host logic does the rest. CR-505 already treats a human step as a simulated input, so this specification reads it as inside the strict marker rule.
   - **Recommended:** yes. The acceptances make both acts for real, in VS Code's own dialog and with a real key. If it counts as an exception, it is the owner's to agree, limited to these five paths.
3. **If the change does not fit in its rounds, where is it cut?** It holds 33 bench walks, 29 acceptances and 207 scenarios, the largest part of the series so far.
   - **Recommended:** start it as one change, as decided. If the Foreman must cut it, cut after commit 2: both columns are then full, and the 207 scenarios become a second change of the same scope.
