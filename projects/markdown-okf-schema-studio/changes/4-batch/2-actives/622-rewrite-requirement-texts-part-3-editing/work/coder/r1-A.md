# Round 1, part A: SwRS-MDOKFSTUDIO-EDIT-001 .. 045

## Checklist
- [x] EDIT-001..045 rewritten (title, one-SHALL EARS description, scenario kinds and capitalised titles, section order, template comment removed, Verification notes filled from the cited tests): done, 45 of 45.
- [x] Rationale of EDIT-011 removed, decision recorded below: done.
- [x] Retired ids cited in scenario text replaced (EDIT-004, 038, 039): done.
- [x] Wording script on my range: no warning. okfreq validate: 697 requirements, 0 errors, 40 warnings (all outside my range, broken cross-link warnings of placeholders such as url, name, a.md).
- [ ] Moving the Rationale text of EDIT-011 to StRS-MDOKFSTUDIO-EDIT-004: open, for the StRS coder.
- [ ] Split candidates below: open, for the owner of the split decision.

## Uncovered scenarios
None added: no scenario was created, every behaviour described is already carried by an existing scenario. Ids kept, no new id used.

## Meaning corrected
None. Descriptions were shortened; every detail removed from a description is carried by a scenario or a Verification note (EDIT-033 notes the two 1.5 second waits; EDIT-042 notes the ten message names, fields in S1). Reference fixes only:
- EDIT-004, EDIT-038, EDIT-039: scenario text cited the retired ids BLOCK-140, BLOCK-156, BLOCK-004, BLOCK-014; replaced by their new ids per requirements/id-mapping-2026-12.csv (EDIT-025, EDIT-027, EDIT-004, EDIT-005). Reference fix only, no behaviour change.

## Known issues
Kept as they were, none added or removed: EDIT-004 (CR 152), EDIT-018 (lone-CR frontmatter), EDIT-022 (CR-514, two issues), EDIT-032 (a content patch closes an open field editor and loses its typed text).

## Requirements in the wrong scope
- EDIT-019 S5 (first-block editor frame mark, margin specified by PREVIEW-018/019): may belong to scope preview (layout).
- EDIT-041 (palette and card width layout): borderline preview/layout, kept in editing as its trigger is an open editor.

## Rationale to move
- EDIT-011 (old SwRS-BLOCK-047) Rationale removed, to move to "Rationale and constraints" of StRS-MDOKFSTUDIO-EDIT-004 (old StRS-BLOCK-006, the parent its use case bounds; the other old parent StRS-PALETTE-013 is StRS-MDOKFSTUDIO-EDIT-014). Exact text: "Owner decision (2026-10-29): when the whole window loses the focus (the writer switches to another application), the open editor commits and closes, by design. The row \"The browser window loses the focus with no related target\" is intended behavior, not a defect: the edit is saved, never lost, and the writer comes back to the rendered block." The Verification notes of EDIT-011 already hold the one line citing StRS-MDOKFSTUDIO-EDIT-004.

## Every SwRS read: split / one behaviour + reason
- EDIT-001: one behaviour: invalid-message clause is scenarios S7 and S8
- EDIT-002: one behaviour: tidy-up on exit is part of leaving edit mode (S3..S6)
- EDIT-003: one behaviour: four commands, one mechanism
- EDIT-004: reworded to keyboard selection; split candidate for the window-return restore (S3 second half)
- EDIT-005: one behaviour reworded to opening the editor; split candidate for the horizontal rule hit area (S10, S11)
- EDIT-006: one behaviour: outline and cursor both tell what a click edits (S1..S8)
- EDIT-007: one behaviour
- EDIT-008: one behaviour: the frame of the block editor; names, attributes and styling are scenarios S7, S9..S12
- EDIT-009: one behaviour: refusals S1, S6..S8; refresh override S4, S5 is a boundary of the same rule
- EDIT-010: one behaviour: autosave of typing as a minimal replacement (page timer S1, S2; host diff S3..S5)
- EDIT-011: one behaviour: committing the open editor; Rationale section removed
- EDIT-012: one behaviour: cancelling an editor; the detached save answer S5 is its host side
- EDIT-013: one behaviour: how the host writes any preview edit (undo, one render, failure report)
- EDIT-014: one behaviour
- EDIT-015: grab bag of text-box keys; kept as one with all scenarios, split candidate recorded
- EDIT-016: one behaviour
- EDIT-017: one behaviour
- EDIT-018: one behaviour: the host side of an insertion; refusals are scenarios S5 and S8
- EDIT-019: one behaviour reworded; split candidate for the first-block editor mark (S5)
- EDIT-020: one behaviour: the arrows and their result handling (S10..S12)
- EDIT-021: one behaviour: the swap edit
- EDIT-022: one behaviour: refusals of one validation family; S6 is its nominal counterpart
- EDIT-023: one behaviour: no gesture touches an included block; page side (arrow disabled, selection ended, notice) and host side are scenarios S2..S9
- EDIT-024: one behaviour reworded to the move chord; split candidate for the text-box chord (S6, S7, S8)
- EDIT-025: one behaviour: building a block selection; S8 is the mousedown half of the gesture
- EDIT-026: one behaviour: patch handling of the selection; the properties table rule is scenario S5
- EDIT-027: one behaviour: moving a selection (page request S1..S6, host swap S7, S8)
- EDIT-028: one behaviour: copy of a selection; page and host halves are scenarios
- EDIT-029: one behaviour: cut; page answer handling (S6, S7) is the page half of the same gesture
- EDIT-030: one behaviour: paste; line-break, padding and list-separator details are scenarios S3..S5
- EDIT-031: one behaviour reworded; split candidate: lock lifetime (S1..S6) versus outside-change conflict (S7..S9) versus detached final save (S10, S11)
- EDIT-032: one behaviour reworded; patch-closes-editor scenarios S5, S6 are the page side of it
- EDIT-033: one behaviour: save open editors before the page goes away; flush, link, Back and edit-mode-off are triggers
- EDIT-034: one behaviour: refusal of open or save with the text kept (S8..S10 are the failure-after-cancel cases)
- EDIT-035: one behaviour: reading position; page scroll on open and close, pin carried by the save and restored by the host
- EDIT-036: one behaviour: line endings
- EDIT-037: one behaviour: keyboard selection of the Start writing button of an empty document
- EDIT-038: one behaviour: structural keyboard navigation (table cells S2, lists S3, admonitions S5 are the structure walked)
- EDIT-039: one behaviour: block and cell editors share the focus rule (S1, S2 block; S3 cell)
- EDIT-041: one behaviour: layout of an editor in a card
- EDIT-042: one behaviour: validation of block-editing messages
- EDIT-043: one behaviour: one-line card parts; the renderer marking (S4) and quote, list and admonition contexts (S5..S7) are scenarios
- EDIT-044: one behaviour: Enter and Tab in a one-line editor
- EDIT-045: one behaviour: move of a list item; split candidate for handle placement (S3)
- EDIT-040: one behaviour: first-line-blank refusal; S3, S4 are the accepted counterparts

## Split candidates
- EDIT-004: behaviour A = keyboard selection (ArrowUp/Down, Enter, Escape, Cmd/Ctrl+Enter; S1, S2, S4, S5), behaviour B = restoring the block selection when the window or tab comes back (S3, second half). The old description joined them with a second SHALL; the rewritten description keeps A and S3 still carries B, so nothing is lost. Tests: test/integration/windowSwitchKeys.test.ts and unit tests "CR 129: the window coming back ..." in test/page/runtimeBlockSelection.test.ts; marker file src/page/features/blockSelectionView.ts.
- EDIT-005: behaviour A = opening the editor on a click, Enter or Space and showing the source or the error (S1..S9), behaviour B = the horizontal rule hit area, a 25 px box so a click within 12 px of the line opens the rule editor (S10, S11). The old description joined them with one SHALL; the rewritten description keeps A and S10/S11 still carry B. Tests: test/core/preview/previewStyles.test.ts (hr padding) and visual scenarios palette-slash/v23, v24 for B; the rest for A. Marker files: look for the rule style in src/core/preview/styles (not read here).
- EDIT-015: the text-box key rules join several behaviours, kept as one description for now: A = a marker key wraps a selection (S1, S2, S4), B = Home, End and their Shift forms (S5), C = undo and redo stay in the text box (S6, S3), D = repeated spaces and Enter typed as they are (S7), E = Enter in the alt text of an image validates it (S9), F = handled keys stop at the document and other keys reach VS Code (S8, S10). Tests: test/page/modules/textEditing.test.ts, test/page/runtimeBlockEditor.test.ts, test/page/blockReq.requirements.test.ts (Home and End), test/page/modules/editorKeys.test.ts and selectAllKey.test.ts (F), real-input scenarios in test/integration/realInput/markers.ts. Marker files to read for the split: src/page/modules/textEditing.ts, src/page/features/textControls.ts.
- EDIT-019: behaviour A = the Start writing button of an empty body (S1..S4), behaviour B = the first-block editor frame carries a mark whose margin PREVIEW-018/019 specify, for any first-block editor, not only Start writing (S5). Tests for B: the six "top spacing" cases in test/page/runtimeBlockEditor.test.ts. B may belong to scope preview (layout).
- EDIT-024: behaviour A = Alt+Arrow on a focused body block or insert point button (S1..S5), behaviour B = the move chord (Cmd+Alt or Ctrl+Alt+Arrow) in the text box of a block editor, saving and reopening the editor, also inside an admonition or an alert (S6, S7, S8). The old description joined them with one SHALL; the rewrite keeps both in one sentence. Tests: test/page/runtimeBlockMoves.test.ts (T37 cases), test/page/blockReq.requirements.test.ts (five seconds), test/session/boxBlockSourceLines.test.ts (admonition moves), test/integration/realInput/markers.ts scenarioBlockMoveKeys.
- EDIT-027: behaviour A = page requests the move of the selection and reselects it (S1..S6), behaviour B = host swaps a span with the neighbouring block and refuses spans that cannot move (S7, S8; overlaps EDIT-021/022). Tests: test/page/runtimeBlockSelection.test.ts (T41), test/core/mapping/blockMove.test.ts.
- EDIT-031: behaviour A = the host edit lock held from the first save and released by final save, close report or reload (S1..S6); behaviour B = conflict detection when the document changes outside the preview, offset shift and error with typed text (S7, S8, S9, S11); behaviour C = the detached edit when the page closed the editor during its final save (S10). Tests: test/core/state/editLock.test.ts, test/core/state/blockRange.test.ts, test/host/previewTiming.test.ts, test/session/editLockReadyRace.test.ts, test/session/detachedSave.test.ts.
- EDIT-045: behaviour A = moving a list item by drag or Alt+Up/Down with one source edit and numbering (S1, S2, S4, S6, S7); behaviour B = placement of the handles beside the items, pushing blocks right and re-placing on resize (S3, S5). Tests: test/page/modules/listItemMove.test.ts, test/page/runtimeListItemMove.test.ts, test/core/preview/listItemHandleStyles.test.ts.

## Old title -> new title (identical when kept)
| id | old title | new title |
| --- | --- | --- |
| EDIT-001 | Clicking a checkbox toggles one source character | Clicking a checkbox toggles one source character |
| EDIT-002 | The Edit button turns edit mode on and off and tidies up on exit | The Edit button turns edit mode on and off and tidies up on exit |
| EDIT-003 | Edit-mode text box follows VS Code undo, redo, select-all and delete-line key bindings | Edit-mode text boxes follow the VS Code editing key bindings |
| EDIT-004 | Arrow keys, Enter and Escape drive block editing without the mouse | Arrow keys, Enter and Escape drive block editing without the mouse |
| EDIT-005 | A click or Enter on a mapped block opens its editor | A click or Enter on a mapped block opens its editor |
| EDIT-006 | The hover outline shows what a click would edit | The hover outline shows what a click would edit |
| EDIT-007 | The editor opens with the caret at the clicked word | The editor opens with the caret at the clicked word |
| EDIT-008 | The status line shows the lines and keys, with Done and Cancel beside it | The editor frame shows lines and keys, with Done and Cancel beside it |
| EDIT-009 | One edit at a time: an open editor blocks other edits, opens and refreshes | One edit at a time: an open editor blocks competing actions |
| EDIT-010 | Typing is autosaved as the smallest single replacement | Typing is autosaved as the smallest single replacement |
| EDIT-011 | Done, Cmd/Ctrl+Enter or leaving the text box commits the edit | Done, Cmd/Ctrl+Enter or leaving the text box commits the edit |
| EDIT-012 | Cancel and Escape restore the saved text, or close the editor during a final save | Cancel and Escape close the editor and restore the saved text |
| EDIT-013 | Every host source edit is one undo step, renders once and reports a failed apply | A source edit made for the preview is one undo step and renders once |
| EDIT-014 | Tab, Shift+Tab and Enter indent and continue lists, quotes and fences | Tab, Shift+Tab and Enter indent and continue lists, quotes and fences |
| EDIT-015 | Marker keys wrap a selection; Home, End, select-all and undo stay in the text box | Keys in the editor text box wrap, move the caret and undo natively |
| EDIT-016 | Arrow keys at the edges open the previous or next block | Arrow keys at the edges open the previous or next block |
| EDIT-017 | Edit mode places an insert point with a plus button after every body block | Edit mode places a plus-button insert point after every body block |
| EDIT-018 | The host inserts a new block with clean blank lines | The host inserts a new block with clean blank lines |
| EDIT-019 | An empty body offers one Start writing button | An empty body offers one Start writing button |
| EDIT-020 | The up and down arrows of an insert point move its block | The up and down arrows of an insert point move its block |
| EDIT-021 | The host swaps two blocks in one edit and keeps their separators | The host swaps two blocks in one edit and keeps their separators |
| EDIT-022 | Moves and clipboard edits are refused for ranges that do not match the document | The host refuses moves and clipboard edits for mismatched ranges |
| EDIT-023 | An included block is never moved, cut, copied, selected or pasted after | An included block is refused by moves, clipboard edits and selection |
| EDIT-024 | Alt+Up and Alt+Down move the focused block, also from the text box | Alt+Up and Alt+Down move the focused block, also from the text box |
| EDIT-025 | Shift+click and Shift+Arrow select a run of blocks | Shift+click and Shift+Arrow select a run of body blocks |
| EDIT-026 | A block selection survives saves and is cleared by patches | A block selection survives saves and is cleared by patches |
| EDIT-027 | A block selection moves as a whole | A block selection moves as a whole |
| EDIT-028 | Cmd/Ctrl+C copies the exact Markdown of the selected blocks | Cmd/Ctrl+C copies the exact Markdown of the selected blocks |
| EDIT-029 | Cut removes the selected blocks with one blank separator | Cut removes the selected blocks and leaves one blank separator |
| EDIT-030 | Paste inserts the clipboard as new blocks after the selection or insert point | Paste inserts clipboard blocks after the selection or insert point |
| EDIT-031 | The host holds an open block edit and ends it when the block changes | The host holds an open block edit and ends it when the block changes |
| EDIT-032 | Page updates wait while an inline editor is open | Page updates wait while an inline editor is open |
| EDIT-033 | Open editors are saved before the page hides or leaves the document | Open editors are saved before the page hides or leaves the document |
| EDIT-034 | A refused open or save keeps the typed text and says why | A refused open or save keeps the typed text and says why |
| EDIT-035 | Opening, saving and closing an editor keep the reading position | Opening, saving and closing an editor keep the reading position |
| EDIT-036 | Preview edits keep the line endings of the document | Preview edits keep the line endings of the document |
| EDIT-037 | Start writing is the keyboard selection of an empty document | Start writing is the keyboard selection of an empty document |
| EDIT-038 | Right and Left move the block selection down and up the structure | Right and Left move the block selection down and up the structure |
| EDIT-039 | A block editor that opens late leaves the focus in a field that took it | A late-opening editor leaves the focus in the field that took it |
| EDIT-041 | A block editor in a grid card widens the card and keeps the palette above a readable text box | A block editor in a card keeps the card wide enough for its text box |
| EDIT-042 | The host ignores a malformed block-editing message and changes nothing | The host ignores a malformed block-editing message and changes nothing |
| EDIT-043 | A card title or option opens on its own line | A card title or option opens on its own line |
| EDIT-044 | A one-line editor commits on Enter and ignores Tab | A one-line editor commits on Enter and ignores Tab |
| EDIT-045 | List item handle reorders an item among its siblings in edit mode | List item handle reorders an item among its siblings in edit mode |
| EDIT-040 | The host refuses a block edit whose first line is blank | The host refuses a block edit whose first line is blank |

## Gate results
- `uv run --no-sync --group requirements python scripts/check_requirement_wording.py requirements`, filtered on EDIT-001..045: no warning.
- `uv run --no-sync --group requirements okfreq validate requirements --project-root .`: pass, 697 requirements, 0 errors, 40 warnings outside my range.
- Greps on my range: no title or description with a message name or setting key; every description holds "Markdown OKF Studio SHALL", "the page SHALL" or "the host SHALL"; no Rationale or Use case diagram; no scenario without a kind; Verification notes before Known issues and Related requirements.
