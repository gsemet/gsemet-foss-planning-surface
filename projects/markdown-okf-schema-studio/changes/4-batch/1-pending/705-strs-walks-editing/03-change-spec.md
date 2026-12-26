# Use case walks: the editing area, Tested by and Accepted by

## Goal

On the published requirements site, every path of the 19 editing use cases shows a test under "Tested by" and a test under "Accepted by". Today none of the 33 paths has a "Tested by", and 29 have no "Accepted by".

The change also corrects the text of the use case EDIT-002, which says that a new preview opens in the edit mode last chosen. The product opens it in reading mode.

The product does not change: nothing under `src/` is edited.

This change comes after `strs-walks-trust` (CR-697), which builds the walk bench `test/walks/` and the script `test:walks`. The 207 editing scenarios with no test marker are the next change, `strs-scenarios-editing`.

## Words

- **Path**: one declared way through a use case, `S1`, `S2`..., in the `scenarios:` of a StRS.
- **Walk**: a test that goes through every step of a path, in order, and checks its final result.
- **Tested by**: a walk marked `@tests_req <StRS-ID>#S<n>`, outside `test/integration/`.
- **Accepted by**: a walk marked `@accepts_req <StRS-ID>#S<n>`, in real VS Code.
- **Walk bench**: `test/walks/bench.ts` of CR-697. The Studio's real host logic, over files in memory, drives the built page in Chromium.

## Decisions

They come from the grill of the parent item, of `strs-walks-trust`, of the series and of this change. All are the owner's, except the two marked "Griller".

| Decision | What it means here |
| --- | --- |
| Every declared path, both columns | The 33 paths each get a "Tested by" and an "Accepted by". |
| A use case that cannot be tested takes a waiver | None is planned. The owner agrees to each one, one by one; being slow or expensive is no reason. |
| One change per product scope (strs-acceptance-Q1) | Only the `editing` scope is walked here. |
| The editing scope takes two changes (walks-editing-Q2) | This one keeps the 33 walks, the 29 acceptances and the text of EDIT-002. The 207 unmarked scenarios go to `strs-scenarios-editing`, after it. |
| The text of EDIT-002 is corrected to what the product does (walks-editing-Q1) | A new preview opens in reading mode. Only a reload of the same document keeps edit mode. Section 4. |
| "Tested by" comes from the real host logic in memory (Q2) | All 33 walks run on the walk bench. |
| Existing partial tests first, SwRS markers kept (Q3) | 16 of the 29 missing acceptances complete a test that exists. 13 are new. |
| CI unchanged (Q4) | Acceptance and integration run on pushes to `main` and on demand. |
| Strict marker rule unchanged (2026-11-26) | A walk makes every step through the product: no page message posted by the test, no test hook, no faked answer of the host. |
| An act the writer makes outside the page, and a state set before the walk, are simulated inputs, within the strict marker rule (series rule, Griller) | On the bench, the walk names the file chosen in the file dialog (EDIT-013 S1), and asks for the undo made in the text editor (EDIT-007 S1 to S3, EDIT-009 S1). The acceptances make both for real. |
| The walks run by their own script, `test:walks`, in the job `visual-3` (series rule, Griller) | Section 5. Not in `test:breakout` of `visual`. No job is added. Past three quarters of the job's limit, the walks are spread over the visual jobs. |
| A walk may run over a simulated VS Code window, `test/walks/vscodeWindow.ts`, built by `strs-walks-workspace` (walks-workspace-Q2) | Allowed, not needed: the 33 walks run on the bench, and this change does not wait for `strs-walks-workspace`. |
| One test may carry both markers when the product is the built package (walks-trust-Q2) | Not used: the product of these use cases is the editor. |
| The waiver shows at the final coverage-mode switch (walks-trust-Q1) | Nothing about the waiver is built here. |
| Any other exception to the strict marker rule goes to the owner | None is needed. The coder stops if one seems to be. |
| Running batch: batch-16. Spec critic: no | |

## State at `98d52a9f`

- 19 live StRS, 33 paths. Four paths have an acceptance: EDIT-004 S2, EDIT-005 S1, EDIT-006 S1 and EDIT-016 S1. Those tests were read against their paths. They make every step, so they stay as they are.
- StRS EDIT-003, EDIT-006, EDIT-009 and EDIT-015 are `approved`. Their text is not touched. EDIT-002 is `proposed`, so its correction needs no new approval.
- The e2e groups `block-editing` and `palette-slash` exist in `test/shared/e2eGroups.ts`, with no acceptance file.

Other changes of the batch also touch editing. The coder counts again on the base of the pull request. A path they add is part of this change.

## What changes

### 1. What the walk bench gains

These are additions to `test/walks/bench.ts`. Each is an option that the other walks do not see. Another change of the series may have added one by then: it is reused, not doubled.

| Addition | Why |
| --- | --- |
| **Undo in the document.** The document keeps a history. An edit that asks for its own undo step is one step; plain edits that follow one another are merged, as VS Code does. The change is announced with the reason `undo`. The model is `src/host-web/webDocumentStore.ts`, which keeps a history but does not merge. | EDIT-007, EDIT-009 S1 |
| **VS Code's keys.** The page lets some keys through to VS Code. The bench reads `contributes.keybindings` in `package.json` and, while the host says a text box is being edited (`setPreviewEditing`), runs the edit command bound to the key, as `src/host-vscode/activation.ts` does. | Undo in the text box: EDIT-015, 017, 018, 019 |
| **The page's saved state.** `getState` and `setState` keep their value for the life of a panel, also when its page reloads. A new panel starts with none. | EDIT-002 S2 |
| **A workspace memory that lasts.** What the host stores for the workspace is still there when a second preview opens. | EDIT-002 S2, EDIT-011 S1 |
| **User settings that change.** The walk sets a setting as the writer does, and the session hears of it. `strs-walks-diagrams` plans the same addition. | EDIT-002 S2, EDIT-010 S2 |
| **The file dialog.** The walk names the file the writer will pick, among the files of the workspace. The host's own code then checks it and answers the page. | EDIT-013 S1 |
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
| EDIT-002 S2, reload a document, then open it again (text of section 4) | In edit mode, change `preview.rawCopy.balanceEdges`: the page reloads and is still in edit mode. Close the preview and open the document in a new one: it is in reading mode. | `scenarioEditModeNoReflow`, last part |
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

**Tests to complete, in place.** These 14 tests give 16 paths. They stay in the integration run, and keep their SwRS markers, their assertions and their captures. The ones without a folder are in `test/integration/realInput/`.

| Test | What it lacks for its path |
| --- | --- |
| `test/integration/checkboxToggle.test.ts` | the count of renders after the click |
| `editorWidgets.ts`, `scenarioEditModeNoReflow` | S1: the state of the button; edit mode turned off over a changed editor, then over a selection and a hovered block. S2: the reload in edit mode, before its present last step, which closes the preview, opens the document again and finds it in reading mode |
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

**New acceptance files**, both in the trusted window, with the helpers of `support.ts`:

- `test/integration/acceptance/block-editing.acceptance.ts`: 2 paths (EDIT-006 S3, EDIT-007 S1);
- `test/integration/acceptance/palette-slash.acceptance.ts`: 11 paths.

**Why these are new.** `blankLines`, `blockMove`, `paletteMode` and `imagePicker.test.ts` post page messages, and `mystPickers.test.ts` calls the host directly. The strict rule refuses both. These tests stay, with their markers.

Notes for the coder:

- **The reload (EDIT-002 S2).** The page reads `preview.rawCopy.balanceEdges` once, when it starts, so a change of it reloads the page. `scenarioRawCopy` does this already. The walk checks that the page really reloaded: a mark set on its window before the change is gone. The setting is put back at the end.
- **The file dialog (EDIT-013 S1).** The existing tests replace `showOpenDialog`, which a walk may not do. With the user setting `files.simpleDialog.enable`, VS Code opens its own dialog inside the window, and the test types the path in it. The clip `docs/demo-video/clips/export-html/` already uses this setting. It is put back at the end.
- **Rich text (EDIT-016 S2).** Put real HTML on the clipboard with `navigator.clipboard.write`, then press Ctrl/Cmd+V. In VS Code the call is made in the workbench page. `pasteUrl.test.ts` shows that a real paste of plain text works there.
- **The screenshot (EDIT-016 S1).** The accepted test sends a paste event that holds the PNG, because no image could be put on the clipboard. On the bench, use the real clipboard.
- **The mode select (EDIT-011 S1).** Change it from the keyboard. The list that macOS opens cannot be driven, so there `selectOption` is used, as in `scenarioFigureInsert`.
- **The soft fade (EDIT-012 S2).** The fade lasts 120 ms, so record its start and end from the page's own animation events, not with timed reads. The walk sets the system preference to "no reduced motion" first.
- **CRLF.** `withFixturePreview` turns CRLF into LF, so a CRLF document needs its own set-up.
- **Stored choices.** The acceptance windows start with the MyST palette (`storedChoices.ts`). EDIT-011 and EDIT-018 change the mode through the select, and the next test must not depend on it.
- **Marker blocks.** A block names at most 3 requirement ids. A marker that does not fit goes at the assertion it names.

### 4. The text of EDIT-002

`requirements/tiers/strs/editing/StRS-MDOKFSTUDIO-EDIT-002.md` says in several places that a new preview opens in the edit mode last chosen. Since commit `b84b0585` (2026-11-03) it does not. `SwRS-MDOKFSTUDIO-WORK-028`, `SwRS-MDOKFSTUDIO-WORK-029` and the diagram of the same StRS already say what the product does. The meaning below is fixed. The coder may adjust a word where `requirements-lint` asks for it.

| Where | New text |
| --- | --- |
| `title` and heading | A writer switches edit mode and keeps it through a reload |
| `description` and "Normative behavior" | When a writer clicks the Edit button of a preview, opens a document in a new preview, or reloads the page of a document, Markdown OKF Studio SHALL switch edit mode on or off, saving or closing what is open, open the new preview in reading mode, and keep the edit mode of the document that reloads. |
| `user_need` and the paragraph that repeats it | A writer needs to turn edit mode on to change a document in the preview, turn it off to read again, find every new preview ready to read, and stay in edit mode when the page of the same document reloads, told when VS Code holds the file read-only, so that nothing typed is lost and editing is one click away. |
| "Preserved stakeholder intent", second paragraph | "Writers expect the preview to remember whether they were editing" becomes "Writers expect a preview that reloads to remember whether they were editing". The rest stays. |
| "Rationale and constraints", third point | A new preview opens in reading mode, whatever mode was last chosen. Only a reload of the same document keeps edit mode. |
| Sentence above the diagram | The preview is in reading mode or in edit mode. The writer moves it between them, and a reload of the same document keeps it. |
| `scenarios`, title of S2, and its heading | Reload a document, then open it again |

The new steps of path S2:

1. The preview shows the document in edit mode
   - SwRS-MDOKFSTUDIO-WORK-029: the page of the same document reloads and starts in edit mode
   - Option SwRS-MDOKFSTUDIO-WORK-028 (refusal): a saved value that is not true, or one saved by another document, gives reading mode
2. The page has reloaded, still in edit mode
   - SwRS-MDOKFSTUDIO-WORK-029: the document is opened in a new preview, which starts in reading mode
3. The new preview is in reading mode

What does not change: the id S2, path S1, the diagram, the list of derived SwRS and the lifecycle `proposed`. The new title also appears in the generated index and in the generated links of the six derived SwRS; `just requirements-update` writes them.

The entry in `requirements/tiers/log.md` says that the owner answered on 2026-12-26 the question "edit mode at reopen" left open in that log. The old entry is not edited.

### 5. CI wiring

**The acceptance shards**

- `.github/workflows/ci.yml`: `block-editing` and `palette-slash` join the matrix of `acceptance`, in the order of `e2eGroups.ts`. `test/build/test_workflows.py` checks it.
- The job allows 5 minutes and its test step 3, set from the trust shard alone, unless another walk change has raised them. For the first heavy run the branch uses 30 and 20. They are then set from that run by the existing rule: about twice the slowest shard's healthy time, never above 30 and 20 minutes, and never raised to make a red run pass.
- An acceptance file is split in two when its healthy time passes 7.5 minutes, half its launch deadline.
- The checkbox test, `scenarioPalette` and `scenarioSlashMenu` also run in the `stress` jobs. Their new steps must keep the margin that `test/build/hangWatchdog.test.ts` checks, and the two jobs green.

**The bench walks**

- They run by `test:walks`, in the job `visual-3`. CR-697 creates the script, so this change adds only its two test files.
- On `main`, before any walk, `visual-3` took 295 s of its 12 minutes (run 51848920697). The mark is three quarters of the limit, 540 s. If these walks take the job past it, this change spreads the walk files over the four visual jobs, each file in one job only. The limit is not raised.

No job and no trigger is added.

### 6. Requirements and documentation

- `StRS-MDOKFSTUDIO-EDIT-002`: section 4. The text of the other 18 StRS does not change.
- `requirements/guidelines/project.guidelines.md`, "Benches": `block-editing` and `palette-slash` join the groups with an acceptance file. The section also gives the rule on simulated inputs (see "Decisions"), with the file dialog and the undo in the text editor as examples, unless another change of the series has written it by then.
- `docs/how-we-test.md`, "Groups with acceptance files": the two groups. `test/site/howWeTest.test.ts` checks the line.
- SwRS notes that these walks make untrue are corrected, such as "not tested" where a completed test now checks it.
- `just requirements-update`, its generated files, and a dated entry in `requirements/tiers/log.md`.

### 7. Order of the commits

Each commit leaves `just check` green:

1. the text of EDIT-002, the bench additions, the walks and acceptances of EDIT-001 to EDIT-010, and the shard `block-editing`;
2. the walks and acceptances of EDIT-011 to EDIT-019, and the shard `palette-slash`.

## Where each part runs

| Host | Walks (bench) | Completed tests | New acceptance files |
| --- | --- | --- | --- |
| Windows, developer | `npm run test:walks`, with Chromium | `npm run test:integration` | `npm run test:acceptance -- --group block-editing`, then `palette-slash` |
| Linux, pull request | `visual-3`, in the visual scope | on demand (`-f heavy=true`) | on demand (`-f heavy=true`) |
| Windows, pull request | not run | not run | not run |
| Linux, push to `main` | `visual-3` | `integration`, `stress` | `acceptance (block-editing)`, `acceptance (palette-slash)` |

The keys differ by system: Cmd on macOS, Ctrl elsewhere. The walks use the existing `MOD` helper.

**What a runner lacks** compared with a developer's machine: an installed VS Code (it is downloaded) and a real display (Xvfb stands in).

**What only CI can prove**: HTML on the clipboard and VS Code's own file dialog under Xvfb, and the time added to `visual-3`, `integration`, `stress` and `acceptance`.

## Out of scope

- Any change under `src/`. A bug found on the way is reported, not fixed here. That includes making a new preview open in edit mode.
- The 207 editing scenarios with no test marker, and the check of the existing `@tests_req` markers of the editing SwRS: they are `strs-scenarios-editing`.
- The other 12 scopes, table editing included, and the `Option` lines of the paths.
- The switch of the coverage mode, the check that refuses a path with no "Tested by", and the waiver display: they are the last change of the series.
- A waiver on any StRS.
- A new CI job or trigger.

## Evidence

Every check reads the files of the head under test. C10 was about the 207 scenarios and left with them; its id is not reused.

- **C1**: a count over the declared paths of the live editing StRS gives 33 paths, 33 with a `@tests_req` outside `test/integration/` and 33 with an `@accepts_req`. Over all scopes, the "Tested by" gap is 33 smaller than on the base of the pull request, and the "Accepted by" gap 29 smaller.
- **C2**: the built site shows, on each of the 19 use case pages, at least one file under "Tested by" and one under "Accepted by" for every path.
- **C3**: `STUDIO_REQUIRE_CHROMIUM=1` with `npm run test:walks` runs the 33 editing walks, none skipped, on Windows locally and in the job `visual-3` (or in the visual jobs that share the walks).
- **C4**: each bench walk fails when its path is broken. For each one the pull request names the temporary break in `src/` and the assertion that failed; the breaks are not committed. EDIT-002 S2 has two: a reload that loses edit mode, and a new preview that opens in edit mode.
- **C5**: a heavy run on the branch is green for `integration`, `stress`, `acceptance (block-editing)` and `acceptance (palette-slash)`. The logs name the 29 added acceptances. The pull request gives the run's link, the measured times and the limits set from them.
- **C6**: a search in `test/walks/editing*.test.ts`, in the two new acceptance files and in the lines added to the completed tests finds no `sendPreviewMessageForTests`, no replaced `showOpenDialog`, and no other call of a test hook that acts in place of the writer.
- **C7**: the EDIT-013 S1 acceptance leaves a screenshot of VS Code's own file dialog open over the editor. It shows no user name and no home folder.
- **C8**: the EDIT-009 S1 walks compare the document byte for byte, in both columns: CRLF everywhere after the edit, and the first text after one undo.
- **C9**: the 14 completed tests keep all their earlier assertions and captures. The pull request lists what was added to each.
- **C11**: `just check` passes, `check-markers` and `requirements-lint` included, with no growth of a baseline.
- **C12**: the pull request CI is green at the final head. The pull request gives the time of `visual-3` before and after, and the time of each walk. Every visual job that runs walks stays under 540 s.
- **C13**: the difference with the base holds no file under `src/`, no text change in a StRS other than EDIT-002, and no StRS with `acceptance_exemption: true`.
- **C14**: a search in the EDIT-002 file finds no "last chosen" outside the diagram and the third constraint, no "remembered per workspace" and no "last in edit mode". Its description, user need, constraints, path S2 and diagram all say that a new preview opens in reading mode or that only a reload of the same document keeps edit mode, and none says otherwise. The file is still `proposed`, with the paths S1 and S2.
- **C15**: every file of `test/walks/` runs in one visual job and one only, and none in `test:breakout`. The difference with the base adds no CI job and no trigger.

## The coder stops and reports when

- a path cannot be walked because the product does not do what the path says;
- a path seems impossible to test: a waiver is the owner's decision, never the coder's;
- a walk would need a message posted by the test, a test hook or a faked answer to pass;
- a bench walk passes and the acceptance of the same path fails, or the reverse;
- HTML cannot be put on the clipboard of the VS Code window, or VS Code's own file dialog cannot be driven there;
- the base has no `test/walks/bench.ts` or no `test:walks` when the change starts;
- a visual job still goes past 540 s once the walks are spread over the four.

## Questions for the Chief of Staff

None. The three questions of the first version were answered on 2026-12-26 (walks-editing-Q1 and Q2, and the series rule on simulated inputs, see "Decisions").
