## Summary

The requirements site showed no test walking any path of the editing use cases, and almost no acceptance in real VS Code. Every editing path now has both. Walking them found one bug, fixed here: in VS Code, one Undo gave back only the last autosaved part of a block you had typed in, not the block as it was before.

The use case about edit mode also said that a new preview opens in the mode last chosen. It opens in reading mode, and the text now says so.

## Deliverables

```mermaid
flowchart LR
  U["editing use case paths"] --> T["Tested by: walks on the in-memory bench"]
  U --> A["Accepted by: tests in real VS Code"]
  T --> P["built page + real session logic"]
  A --> V["VS Code window"]
```

| Editing use cases | Before | After |
| --- | --- | --- |
| Declared paths | 33 | 33 |
| Paths with a "Tested by" | 0 | 33 |
| Paths with an "Accepted by" | 4 | 33 |

The fix, one undo step per block editor session:

```mermaid
sequenceDiagram
  participant E as block editor
  participant S as session
  participant T as VS Code text editor
  E->>S: first autosave
  S->>T: write, undoGroup "start"
  E->>S: next autosave or Done
  S->>T: write, undoGroup "join"
  Note over T: one Undo restores the block
```

## Changes

- The walk bench (`test/walks/bench.ts`) gains undo, VS Code's edit keys, a second preview, changing settings, the file dialog and clipboard permissions.
- Walks in `test/walks/editing.test.ts` and `editing-palette.test.ts`; they run with `npm run test:walks` in the `visual-3` job.
- Acceptances: existing real VS Code tests completed, plus `block-editing` and `palette-slash` acceptance files and their CI shards.
- The fix: `ApplyEditOptions.undoGroup`, written through the text editor that shows the document.
- When the text editor does not apply a write of a session and the document is unchanged, the save goes through a workspace edit, so typed text is not lost.
- Unit tests of the fix (`test/host-vscode/documents.test.ts`, `test/session/blockReq.requirements.test.ts`); `docs/how-we-test.md` and the requirements guidelines describe the two walk files, the two acceptance groups and the inputs a walk simulates.

## Impacts

No visual change: no rendering or interface is touched. In VS Code, when a text editor shows the document, one Undo now reverts everything typed during one block editor session.

## Evidence

At 8b1b9ce. The [PR run](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52189118795) and the [heavy run](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52189338438) (real VS Code jobs included) are green.

| Job | Time | Limit |
| --- | --- | --- |
| `visual-3` (runs the walks; 294 s on main at 056bb57, run 52118579560) | 336 s on the PR run, 287 s on the heavy run | 12 min |
| `acceptance (block-editing)` | 71 s | 5 min |
| `acceptance (palette-slash)` | 91 s | 5 min |
| `stress (1)`, `stress (2)` | 495 s, 516 s | unchanged |

<details><summary>Each walk fails when its path is broken (breaks made locally at earlier states of this branch, 9 of them again at 8b1b9ce, never committed)</summary>

| Use case and path (ids of `requirements/`) | Temporary break (file) | Failing assertion |
| --- | --- | --- |
| EDIT-001 S1 | a ticked box writes `[ ]` back (checkboxMarkers.ts) | the source to hold [x] for the task, and nothing else to change |
| EDIT-002 S1 | leaving edit mode keeps the block selection (editMode.ts) | waiting for no `[data-sphinx-preview-block-selected]` left |
| EDIT-002 S2 (reload) | a reloaded page forgets edit mode (runtime.ts) | waiting for the reloaded page in edit mode (timeout) |
| EDIT-002 S2 (new preview) | a new preview opens in the mode last chosen (editMode.ts, runtime.ts) | a new preview opens in reading mode: 'on' !== 'off' |
| EDIT-003 S1 | the frame names the wrong line (blockEditor.ts) | hint must match `^Line 8 ...`, got 'Line 9 ...' |
| EDIT-004 S1 | no autosave is posted (blockEditor.ts) | the autosave to put the typed text in the document |
| EDIT-004 S2 | neither the blur nor the flush saves on leaving (blockEditor.ts, blockSourceEditor.ts) | the typed text to be saved in the document left by the link |
| EDIT-005 S1 | the next item gets no marker (textEditing.ts) | the next item starts with its marker |
| EDIT-005 S2 | ArrowDown does not leave the block (textControls.ts) | waiting for the editor of the table, the next block |
| EDIT-006 S1 | no blank line before the inserted block (insertion.ts) | the new block to stand between its neighbours |
| EDIT-006 S2 | Start writing opens nothing (insertPoints.ts) | waiting for the editor's text box (timeout) |
| EDIT-006 S3 | the text takes the line break of the blank line too (insertion.ts) | lines added or removed: 7 !== 8 |
| EDIT-007 S1 | the arrow does nothing (blockMoves.ts) | the two blocks to be swapped, the blank separator kept |
| EDIT-007 S2 | Alt+arrow outside the editor moves nothing (blockMoves.ts) | the two blocks to be swapped |
| EDIT-007 S3 | a moved item keeps its number (listItemMove.ts) | the item to move after its sibling and the list to be renumbered |
| EDIT-008 S1 | a block copy gets one line break more (sourceEdits.ts) | clipboard text strictly equal |
| EDIT-009 S1 | each autosave is an undo step of its own (blockEdits.ts) | one undo to restore every byte |
| EDIT-009 S2 | a cut leaves one blank line too many (sourceEdits.ts) | the cut blocks to be gone with one blank separator |
| EDIT-010 S1 | the copy is the browser's plain text (rawCopy.ts) | the raw copy |
| EDIT-010 S2 | the balance setting is ignored (rawCopy.ts) | the raw copy |
| EDIT-011 S1 | the host does not store the palette mode (viewState.ts) | the new preview's palette has the same mode: 'gfm' !== 'myst' |
| EDIT-012 S1 | the palette does not stick to the top (editPaletteStyles.ts) | the palette is still in view |
| EDIT-012 S2 | popovers appear at once (propertiesStyles.ts) | waiting for the fade of the palette menu |
| EDIT-013 S1 | the reference gets another path form (imageReference.ts) | the image reference in the text |
| EDIT-013 S2 | the colour span is written another way (colourEditActions.ts) | the colour span |
| EDIT-014 S1 | labels inside code fences are listed (mystTargets.ts) | the labels outside code fences |
| EDIT-014 S2 | the languages are listed in reverse order (editActions.ts) | each language once, sorted |
| EDIT-015 S1 | Enter does not run the lit command (slashMenu.ts) | the heading to be written |
| EDIT-015 S2 | the horizontal rule loses its other names (paletteActions.ts) | waiting for the horizontal rule lit |
| EDIT-016 S1 | the image is not a paragraph of its own (pasteImage.ts) | the reference as a paragraph of its own |
| EDIT-016 S2 | every heading becomes level 1 (htmlToMarkdown.ts) | the Markdown of each element in place of the selection |
| EDIT-017 S1 | Bold writes underscores (inlineEditActions.ts) | the word between two asterisks |
| EDIT-018 S1 | the default alert is a tip (blockEditActions.ts) | the alert |
| EDIT-019 S1 | the admonition uses a backtick fence (blockEditActions.ts) | the colon fence |
| EDIT-004 S2, another document | no flush of page edits on the switch (previewManager.ts) | the typed text to be saved in the document left for another one |
| EDIT-010 S1 and S2, selection by drag | the preview refuses `selectstart` (rawCopy.ts) | the raw copy |

</details>

<details><summary>Time of each editing walk in <code>visual-3</code> (heavy run)</summary>

| Walk | Time |
| --- | --- |
| the palette mode chosen from the keyboard is the one a new preview opens with | 3.1 s |
| the palette stays in reach over a tall editor, a press keeps the caret, and Done saves | 1.6 s |
| the palette, a popover and the slash menu each fade in softly | 1.8 s |
| Image asks a file dialog, and the picked file is referred to from the document's folder | 1.4 s |
| the Colour picker wraps the selection in a colour span | 1.5 s |
| Reference lists the labels of the document and writes the chosen one | 1.6 s |
| Code block lists text and the highlighted languages, and fences the lines | 1.5 s |
| a slash lists the commands, a query narrows them, Enter runs one, one undo takes it back | 1.4 s |
| an alternative name finds a command, and a click runs it | 1.6 s |
| a pasted screenshot is saved beside the document and referred to in its own paragraph | 1.4 s |
| rich text pasted over a selection arrives as Markdown | 1.4 s |
| Bold wraps the selected word, and one undo takes it back | 1.3 s |
| Alert quotes the lines under a note head with the five types listed, one undo takes it back | 1.3 s |
| Admonition wraps the lines in a colon fence of the chosen type, one undo takes it back | 1.5 s |
| a click ticks a task: one character, one undo step, one refresh | 2.6 s |
| the Edit button turns edit mode on, then off with what is open saved or closed | 1.6 s |
| a page that reloads keeps edit mode, and a new preview opens in reading mode | 1.5 s |
| a click on a block opens its raw Markdown in a frame with its lines, keys, Done and Cancel | 1.3 s |
| typed text is autosaved, and Done renders the saved block once | 4.1 s |
| text typed just before a link, Back or another document is saved before the preview leaves | 2.2 s |
| Enter in a list item starts the next item with its marker | 1.3 s |
| ArrowDown on the last line saves the text and opens the next block with the caret at its start | 1.3 s |
| the plus button between two blocks adds a block with a blank line on each side | 1.3 s |
| Start writing opens the editor of the first block of an empty document | 1.4 s |
| text typed on a blank-line block takes the place of that line only | 1.3 s |
| an arrow of an insert point swaps two blocks, and one undo reverts the move | 2.9 s |
| Alt+ArrowDown on a focused block moves it, keeps the focus on it, and one undo reverts | 2.8 s |
| a list item dragged by its handle moves, the numbers follow, and one undo reverts | 3.0 s |
| Shift+click selects blocks, which copy as Markdown and paste as new blocks | 1.2 s |
| an edit of a CRLF document keeps its line endings, and one undo restores every byte | 3.7 s |
| cut blocks leave one separator, and paste puts them in their new place | 1.4 s |
| a copied selection is the Markdown under it as text, and the rendered selection as HTML | 1.3 s |
| with balanced edges on, a copy cut inside a construct gets its missing delimiters | 0.8 s |

</details>

<details><summary>What was added to the existing tests (no capture removed; a closing Escape and the `undo` command are replaced, as listed)</summary>

- `checkboxToggle.test.ts`: one render per click.
- `scenarioEditModeNoReflow`: button state; edit mode off over a changed editor, then over a selection and a hovered block; reload in edit mode before the reopen (the reopen assertion moved inside it, unchanged).
- `scenarioEditAffordances`: block replaced by the frame, raw Markdown, line and keys, Done and Cancel.
- `scenarioParagraphBlurCommit`: autosave seen before leaving, typed text only replaced, no render, then one render.
- `scenarioArrowNavigation`: text changed before the arrow, its save, caret at the start of the next editor.
- `scenarioInsertBlocksFromPreview`: marker only.
- `scenarioBlockMoveKeys`: undo and redo, render count.
- `scenarioOrderedDragAndUndo`: render count; the undo is now a real key press in the text editor (was the `undo` command).
- `scenarioBlockSelection`: copy and paste; a new scenario selects three blocks, sees no editor open, copies and pastes them.
- `scenarioTypingUndoGrouping`: a CRLF round with two autosaves.
- `scenarioCutCopyListBeforeBlankLines`: paste of the cut list after another block.
- `scenarioRawCopy` (both parts): HTML on the clipboard, and the selection made by a mouse drag.
- `scenarioPalette`: palette on top of the frame, tall editor scrolled, Bold there, Done in place of one Escape.
- `scenarioSlashMenu`: commands listed before the query.

</details>

## Autonomous decisions

- The walk bench keeps each plain edit as its own undo step. The plan was to merge successive ones, but VS Code does not, and a bench that did would have hidden the bug fixed here.

## Blast radius

Grade: 2

The edit path of every block editor autosave goes through the changed write. A `git revert` restores the previous behaviour.

## Test plan

- [x] New or changed tests: 33 walks and the added acceptances; each walk was seen failing with its path broken in `src/`; the CRLF undo scenario failed before the fix
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at dea2ff0; at 8b1b9ce its steps passed, run in parts
- [x] Review at e35a284 plus the last changes, committed as 8b1b9ce
- [x] CI green at 8b1b9ce

## Known gaps

- With no text editor showing the document (opened with "Open With" only), each autosave is still its own undo step.
- The walk bench only models VS Code's undo, and does not merge successive plain edits; the real VS Code tests are what prove undo.
- The walks' check that the copied HTML holds no Studio button cannot fail: the selected text holds none.
- If the text editor is hidden between a save being prepared and written, that save is kept but is its own undo step.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
