### Existing editing markers read and corrected

Markers read: 2185 editing `@tests_req` marker lines in 225 test files, the count at the start of the reading. Requirement ids below are `SwRS-MDOKFSTUDIO-EDIT-NNN#Sn`, shortened.


| Marker | Change | File / test |
| --- | --- | --- |
| 001#S7 | removed (test proves S4 only) | runtimePageControls "clicking a checkbox posts a source toggle..." |
| 001#S7 | removed (S5 only) | runtimePageControls "a rejected checkbox toggle reverts..." |
| 004#S5 | -> 004#S2 | runtimeBlockSelection "plain Up collapses a block run..." |
| 004#S5 | removed; 004#S4 added | runtimeBlockSelection "Escape closes the editor..." |
| 004#S1,S2 | -> 004#S1,S3 | runtimeBlockSelection focused content root |
| 004#S1,S2 | -> 004#S4 | runtimeBlockSelection Shift+Down on the root |
| 004#S3 | removed (keeps S4) | runtimeBlockSelection "window coming back selects nothing outside edit mode..." |
| 004#S2 | removed (window switch keys, not this) | integration/windowSwitchKeys (comment only) |
| 005#S4,S6 | -> 005#S3 | core/render/includeMapping |
| 005#S4,S5 / S2,S4 / S5 / S5,S6 / S5,S7 | -> 005#S4 (link rows) | blockReq (2 tests), linkEditModeClick (link click, Enter, Space, Cmd/Ctrl, reading, card), visual/linkEditModeScenarios |
| 005#S5,S7 | -> 005#S5 | linkEditModeClick tooltip tests (2) |
| 005#S6 | removed | blockReq "a list item is outlined...", "a refused open..."; runtimeContentPatch "a click on the first item..." |
| 005#S2 | -> 005#S3 | runtimeStructuralNavigation "Right walks a list..." |
| 005#S2,S7 | -> 005#S1,S8 | runtimeBlockEditor "edit mode loads raw Markdown..." |
| 005#S3 | removed (no scenario outcome) | imageFramesShownInChromium |
| 005#S3,S4 | -> 005#S3 | session/listItemEditOpen (item shapes) |
| 005#S6,S8 / S5,S8 | -> 005#S3 | visual/capture_list_numbers, scenarioDefinitions2 |
| 002#S1,S2 | -> 002#S5 | blockReq "turning edit mode off closes the label rename field..." |
| 002#S2 | removed (keeps S1) | runtimePageControls "T38: toggling edit mode posts..." |
| 002#S5 | added | runtimeBlockEditor "edit mode hover marks the list item..." |
| 003#S1 | -> 003#S2 | session/editCommands "previewEditing context is on while..." |
| 003#S2 | added | package-contract key bindings, selectAllKey "stops at the document", fmtableReqFrontmatter field undo, runtimeBlockEditor previewEditCommand, editCommandKey "other keys", textEditing last-line delete |
| 007#S1 | removed from the list row (the caret is found without skipping the marker) -> list marker across lines | textEditing caretCases |
| 008#S5 | -> 008#S3 (keys of the status line, not the buttons) | runtimeCardOptionEnter one-line paragraph/heading |
| 008#S4,S5 | -> 008#S2,S9 (insertion editor status and attributes) | runtimeBlockMoves T28 |
| 008#S9 | removed (asserts no attribute) -> added on the repeated-spaces test | blockReq region names; runtimeBlockEditor |
| 008#S8 / 008#S4 | added (ordinary cell name; no Save/Cancel Markdown button) | fmtableReqTable TABLE-001 test; runtimeBlockEditor raw load test |
| 009#S4 -> S1 | refusal of an option click, not the Refresh command | integration/radioChoice |
| 009#S3,S4 -> S1,S2 | Refresh button disabled then enabled | page/blockReq (Refresh button); S1,S2 added to 'a refresh asked from the page...' |
| 009#S3 -> S1,S7 | refusal of other field editors | fmtableReqFrontmatter 'an open field editor blocks the key editor...' |
| 009#S3,S8 -> S1,S3 | refused value then block click: not a detached save | fmtableReqFrontmatter two refused-value tests; runtimeFrontmatterEditor 'refused value save' -> S1 |
| 009#S3,S6 -> S6 | link click saves first | linkEditModeClick |
| 009#S1,S6 -> S1 | inlineThread blocked test; S2 on 'Delete thread asks the host' | modules/inlineThread |
| 009#S2,S3 -> S1 | blocked rename; S2 on 'Enter posts one rename' | modules/labelRename |
| 009#S2,S3 -> S1 | Shift+click with property editor open | runtimeBlockSelection |
| 009#S3,S6 -> S6 | click on another block with changed text | runtimeContentPatch; S6 added on blockReq 'a click inside the editor frame' |
| 009#S2,S4 -> S2,S7 | replace gesture refused while in flight | runtimeEditInFlight |
| 009#S3,S6 -> S1 | checkbox and radio refusals | runtimePageControls, runtimeRadioGroups ; S2 on the fmtable checkbox test |
| 009#S3,S7 -> S1,S2; S6,S8 -> S1; S2,S4 -> S1,S2 | host refusals | session/blockReq second open, renderReq.labelRename, reviewReqThreads |
| added | S1,S2 | fmtable Refresh, checkbox, Edit figure tests; session/blockReq block move and copy/cut/paste; S1 session/radioChoice race refusal |
| added | S7 runtimeDetachedSave; S8 three tests of runtimeDetachedSaveEnds | page |
| SwRS row | 'second editor (click, insert point or key) ignored' contradicted S6: now insert point and pre-source click ignored; click or Enter on a block saves first | SwRS-EDIT-009 S1 table; checkbox host row lost '(untested)' |
| 011#S5,S6 -> S4,S5 | click outside saves; palette and select keep it open | integration/gridCardEditorBlur |
| 011#S2,S7 -> S1,S2 | status line and refusal, no second save attempted | page/blockReq status test |
| 011#S1,S2 -> S1 | no refusal in it | runtimeBlockEditor Done test |
| 011#S5 -> S4,S5 | blur to nowhere commits | runtimeEditPalette T25 |
| 011#S3 / S2,S3 -> S4 | Cmd/Ctrl+F leaves the text box (not Ctrl+Enter) | runtimeFindFromBlockEditor two tests |
| 011#S2,S6 / S6 -> S4 | click outside with typed text | runtimeGridCardEditorBlur two tests |
| 011#S4 -> S4,S5; S5 -> S4; S5,S7 -> S5 | palette press; window blur; file dialog | runtimeGridCardEditorBlur |
| added 011#S5 | link panel (two T22 tests), figure form (T32), list request (hostRequests) | page |
| 012: removed S1 (Cancel is not the Escape of S1); S6/S2 -> S4 | navigation dropped / click waits after a Cancel, not IME or autosave | runtimeDetachedSaveEnds (5 tests) |
| 012#S5 -> S4 | page side of a detached save; S5 rows are host side | runtimeDetachedSave (4 tests), runtimeDetachedSaveEnds field test |
| 012#S4,S5 -> 011#S1, nothing, 011#S2, 009#S6 | no Cancel in these tests | runtimeSaveEnds (4 tests) |
| 012#S5 removed (S4 kept or nothing) | page gesture tests | runtimeEditInFlight |
| 012#S2/S4,S5 -> S4; added S4 on the text-stays test | held open and newer editor | session/detachedSave |
| 013#S3,S4 -> S1 | a visible editor and one undo restores; not the no-editor path, no render count | integration/checkboxToggle |
| 013#S1 -> removed (S3 kept); +S3 on the join test; +S1 on the own-step test | workspace edit is the no-editor path | host-vscode/documents |
| added 013#S1 | unmarked one-text-edit frontmatter test | host/fmtableReq |
| 013#S8 moved: read-only save -> block-changed test (its unchanged part) | read-only is not an unchanged block | session/blockReq |
| EDIT-015#S1 -> #S3 (test/integration/realInput/textEditing.ts scenarioShortcuts) | it types no marker key; it undoes each palette shortcut | |
| EDIT-015#S1,S6 -> #S8 / #S10 (test/page/modules/selectAllKey.test.ts, 2 tests; #S8 added on 2 more) | select-all is S8 and S10, not wrap or undo | |
| added 015#S8/#S10 on editorKeys tests, #S5 on the Shift+Home/End test, #S6 on the block, table and raw YAML undo/redo tests and realInput scenarioUndoStaysInEditor, #S8 on the block and table key tests, #S10 on runtimeEditorScenarios Ctrl+Tab test | proving tests were unmarked | |
| EDIT-016#S1 removed (test/integration/realInput/blockKeys.ts scenarioArrowNavigation) | it presses ArrowDown only (S2) | |
| EDIT-016#S7 -> removed (test/page/runtimeBlockEditor.test.ts list item arrows test) | it never reads pendingBlockNavigation; new S7 test | |
| EDIT-017#S8 removed (test/page/runtimeBlockMoves.test.ts insertion point test) | its page has no figure, image or pre | |
| added 017#S8 on visual edit-insert-after-final-figure and -image, #S2 on the delta bar test | proving checks were unmarked | |
| integration/previewEditing stepTableAndInsert 018#S2,S3 -> none | inserts after a table at the end of the document, never after line 0 nor after a figure or image | comment only |
| core/mapping/insertion: + 018#S2 (glued next block), #S3 (empty/heading, frontmatter), #S4 (LF, CRLF two lines), #S8 (out of range) | tests that prove the rows were unmarked | assert added for the heading row |
| 019#S3 'first-class' test -> 'editor opened from Start writing' test | the first test clicks a filled block, not Start writing | page/runtimeEmptyDocument |
| runtimeBlockEditor first-block and empty-document tests -> new test/page/runtimeEmptyDocument.test.ts | file at 1497 of 1500 lines; moved unchanged, then asserts added | split |
| core/preview/blockReq.requirements 'hovered block yields' 020#S3 -> removed | a CSS selection rule, nothing about the bars without arrows | |
| integration/blockActionsFollowSelection 020#S4 -> removed (S9 kept) | checks actions opacity, not the Delete block button | comment only |
| + 020#S3, #S4 on runtimeBlockDelete tests; #S5,#S7 on the unmarked 'disabled button posts nothing' test; #S5 on the delete-hidden CSS test | tests that prove the rows | |
| runtimeBlockDelete 'properties bar' test: empty harness got previewStatus success | without it the Start writing bar was never built, the loop checked nothing | strengthened |
| 022#S3 off "refuses overlapping..." (blockMove.test.ts), now on "refuses blocks in the frontmatter and a move across it" and "a span next to the frontmatter cannot cross it" | the old test had no frontmatter | |
| 022#S3 -> S4 on "spanText refuses bad ranges and the frontmatter" (blockRange.test.ts) | spanText is the copy path | |
| 023#S8 -> S2 on "detects the line that opens an include directive" (blockMove.test.ts) | it is the move's detection, no paste | |
| 023#S8 removed from integration/blockMove.test.ts | the suite pastes nothing | comment only |
| 023#S6 -> S1 on "a block move is refused for an included block" (sourceEdits.test.ts) | it deletes nothing; a move of a {note} block was added | |
| 023#S1 removed from "the bar of an included block has no Delete block button" | no S1 row is about delete | |
| 025#S8 -> removed (no mousedown) | test/page/modules/blockSelection.test.ts `extendTo selects from the anchor` | |
| 025#S8 -> removed (dispatches click only) | test/page/runtimeBlockSelection.test.ts `Shift+click on two blocks` | |
| added 025#S8 | test/page/runtimeBlockSelection.test.ts `Shift+mousedown inside a link` | |
| added 026#S2 | runtimeBlockSelection `an open editor with changes is saved first` (unmarked, proves it) | |
| 026#S2 -> 026#S3 | runtimeBlockSelection `a save that changes the number of blocks` | |
| 026#S2 -> removed | runtimeBlockSelection `a pending selection does not survive its editor closing` | |
| added 026#S4 | runtimeBlockSelection `Shift+click while the property editor is open` | |
| 027#S2 -> removed (keys, not arrows) | runtimeBlockSelection `Alt+ArrowDown with a two-block selection` | |
| added 027#S1, #S5, #S2, #S3 | unmarked tests `Alt+ArrowUp with a selection`, `at either end`, `arrows of the last selected block`, `without a selection Alt+Arrow`; 027#S2 on the labels test; 027#S7 on `a span keeps CRLF` | |
| 027#S3 -> removed | core/mapping/blockMove `a span of blocks moves past one block` | |
| 027#S1,#S2 -> removed; 027#S7 added on runUndo | integration/blockMove.test.ts (run -> runUndo, comment only) | |
| 027#S2,#S5 -> 027#S1,#S4 | integration/realInput/blockKeys.ts scenarioBlockMoveSelection (comment only) | |
| 028#S1 -> 028#S2 (host planning, not the page chord) | test/core/edits/sourceEdits.test.ts two list copy tests | |
| 028#S1,#S4 -> 028#S2 | sourceEdits `a selection ending on a no-break-space line is refused` | |
| 028#S1 -> removed | test/core/mapping/blockRange.test.ts `spanText returns the exact lines` | |
| added 028#S1 (with preventDefault assert) | runtimeBlockSelection `on macOS the chord is Cmd` | |
| added 028#S4 | runtimeBlockSelection `a copy answer says so` | |
| 029#S4 removed from 'copy and cut of a list in the middle', S3 added; 029#S6,S7 -> S2,S3 on the last-block cut, -> S2 on the two other cut tests, removed from the no-break-space refusal | no pin, no clearing, no refusal there | test/core/edits/sourceEdits.test.ts |
| 029#S6,S7 -> S6 on 'a copy answer says so'; S7 moved to the held-key refusal test; S6 added to the paste test | T40 has no refusal | test/page/runtimeBlockSelection.test.ts |
| 029#S5,S7 -> S5 | host test, no page selection | test/session/blockReq.requirements.test.ts |
| 029#S6,S7 removed from helper selectListFollowedByBlankLines; 029#S1,S2 on scenarioCutCopyListBeforeBlankLines | helper checks neither | test/integration/realInput/blockKeys.ts |
| 030#S5 -> S3 on the integration blockClipboard run | it pastes a padded clipboard at the body start, not after a list | test/integration/blockClipboard.test.ts |
| 030#S5 moved from helper selectListFollowedByBlankLines to scenarioPasteAfterListBeforeBlankLines | the helper pastes nothing | test/integration/realInput/blockKeys.ts |
| 031#S4,S10 removed, S3,S5 on the watch-once test; 031#S5 removed from the table undo test | the test sends the close itself; undo is no close | test/host/previewTiming.test.ts |
| 031#S3 removed from the STAB-03 page test | the watch is a host request | test/page/runtimeBlockEditor.test.ts |
| 031#S6 -> S2 on 'reloads are deferred while held' | release(), no ready report | test/core/state/editLock.test.ts |
| SwRS row S10 'previewReady that reports none ... released' | product () keeps a detached edit through any ready report; only a replaced page or a document switch releases it | requirements EDIT-031 |
| 032#S2 -> S8 on the three cell/prose editor tests, S8 added to the undo-in-table test | they keep a render waiting, none closes an editor | test/host/previewTiming.test.ts |
| 032#S6 -> S1,S2 on the watch-once test | no field editor | test/host/previewTiming.test.ts |
| 032#S2,S4 -> S1 on the page-editor defer test | no field editor | test/core/state/editLock.test.ts |
| 032#S6,S8 -> S4 on T30 | it is the deferred properties update | test/page/runtimeFrontmatterFields.test.ts |
| 032#S6,S7 removed from T39 | selection clearing, no editor | test/page/runtimeBlockSelection.test.ts |
| 033#S2,S3 -> S5 | real input link click shows the save before the link, not the flush request | test/integration/realInput/flushBeforeNavigate.ts |
| 033#S2,S5 -> S6 | the host applies the save posted before Back | test/integration/previewHistory.test.ts |
| 033#S5,S7 removed from the generic waitForSettled test | no 1.5 s and no typing there | test/core/preview/flushWait.test.ts |
| 033#S3 added next to S4 on the block flush test | it is the S3 outcome | test/page/runtimeEditorFlush.test.ts |
| 034#S3 removed from the dropped-navigation test | not a refused open | test/page/runtimeDetachedSaveEnds.test.ts |
| 034#S4,S5 -> S6,S9 | the open editor keeps text and error, never closes | test/page/runtimeSaveEnds.test.ts |
| 034#S5 removed from the detached-answer filter test | it is S8 only | test/core/protocol/hostToPage.test.ts |
| 034#S6 removed / S6 -> S8 on the reopened-editor, detached and session-refusal tests; block-gone and unknown-edit tests -> S10 | S6 is an editor never closed; S8/S10 are the reopen paths | test/page/runtimeDetachedSave*.test.ts, test/session/detachedSave.test.ts |
| 034#S4 -> S10 on the dismissed warning; S3,S4 removed from the held-open-refused test; S9 removed from the retry and early-close tests | wrong scenario | test/session/detachedSave.test.ts |
| 034#S9 added to the outside-change host test (was 135#S4 only) | it is the S9 outcome | test/session/detachedSave.test.ts |
| 034#S9 removed from the dropped-clicks and reopen tests | the save is not in flight in an open editor | test/page/runtimeDetachedSaveEnds/Kinds |
| 035#S8 -> S6 | the visual check measures the scroll on opening, not on closing | test/visual/scenarioDefinitions2.ts |
| 035#S1, #S6 removed (kept #S2) | the real-window scenario reads neither the pin message nor the opening | test/integration/realInput/editorWidgets.ts |
| 035#S1, #S5 removed (kept #S2) | a field save is no block pin; S5 is the host's handling | test/page/fmtableReqFrontmatter.requirements.test.ts |
| 036#S1,S3 -> S2 (core matchLineEndings mixed/LF tests, session 715, lineEndingSave last block) | they are paragraphs, not tables; they show block line endings | test/core/edits/matchLineEndings.test.ts, test/session/blockReq.requirements.test.ts, test/session/lineEndingSave.test.ts |
| 036#S1,S2 (session host tests) -> S2; #S3 -> S4 | a host write shows no posted text; the fixture save keeps every other byte | test/session/blockReq.requirements.test.ts, test/session/lineEndingSave.test.ts, test/core/edits/sourceEdits.test.ts |
| 036#S3 removed (qa210 CRLF alert, runtimeBlockEditorLineEndings mixed) | no table there | test/integration/realInput/qa210Replays.ts, test/page/runtimeBlockEditorLineEndings.test.ts |
| 036#S4 -> S1 | the page test checks the posted text, not the written file | test/page/runtimeBlockEditorLineEndings.test.ts |
| 036#S3 (textEdit) removed, #S5 kept | line splitting is no table | test/core/edits/textEdit.test.ts |
| 037#S2 removed from the Enter targets test (kept #S1) | it presses Enter only | test/page/runtimeEmptyDocumentStart.test.ts |
| 037#S1,S2 -> S3 | a document with blocks is the S3 row | test/page/runtimeEmptyDocumentStart.test.ts |
| EDIT-038#S1 -> #S3 ('Right walks a list down to its items...') | walks a list, not S1 | test/page/runtimeStructuralNavigation.test.ts |
| none -> EDIT-038#S2 ('Enter on a selected cell opens the cell editor like a click') | test checked S2 without a marker | test/page/runtimeStructuralNavigation.test.ts |
| 040: blockRange core S3 -> S2; 'shifted heading' open +S2; past-end open S1 -> none(S2 only); 'ends on a blank line' S1 -> none(S4 only); CRLF and all-kinds S1,S2 -> S3,S4 | markers named scenarios the test does not prove | test/core/mapping/blockRange.test.ts, test/session/blockRangeGuard.test.ts |
| 040#S3 removed from 'a save on the right lines still writes'; 040#S1,S4 removed from 'copy and cut still accept...' | neither opens a block editor nor refuses | test/session/blockRangeGuard.test.ts |
| 041#S3 removed from the card text box min-width test | it is about cards, S3 is about outside cards | test/core/preview/gridCardEditStyles.test.ts |
| 042#S4 removed from 'edit messages accept ... at their cap' | caps are no S4 outcome | test/core/protocol/pageStateMessages.test.ts |
| 042#S6 removed from 'STAB-03: previewEditClosed...' (S11 stays) | the test holds no cancel message | test/core/protocol/pageToHost.test.ts |
| none -> 042#S1 on the edit-message, block-move, clipboard, flushed and closed tests | S1 lists those messages' accept cases | test/core/protocol/pageToHost.test.ts |
| EDIT-043#S1,#S5 on the file header -> EDIT-043#S1 on the three title tests (lines 8 numbered, literal text, plain) | a header marker names no test | test/core/render/gridCardTitleSourceLine.test.ts |
| none -> EDIT-043#S3 on the two linked-title tests | they prove the linked title maps to the directive line | gridCardTitleSourceLine.test.ts |
| EDIT-043#S1 removed from 'a linked card title is marked single-line' (S4 kept) | a linked card is S3, and single-line is S4 | gridCardTitleSourceLine.test.ts |
| EDIT-043#S1,#S3 -> #S5,#S6 on the quoted and list-item card loop | S5 is the quote, S6 the list item | gridCardTitleSourceLine.test.ts |
| EDIT-043#S6, #S4 removed from the two tab-panel tests | no grid card in them | gridCardTitleSourceLine.test.ts |
| EDIT-043#S6 removed from the title-line assertion | fixture 73 has no list item | test/visual/gridCardEditingScenarios.ts |
| EDIT-044#S2 removed from the card-part tests (S1 kept); EDIT-044#S1 removed from the paragraph/heading test | card parts prove S1, the other one-line editors S2 | test/page/runtimeCardOptionEnter.test.ts |
| none -> EDIT-044#S2 on 'a linked card title is marked single-line' | S2 names it | test/core/render/gridCardTitleSourceLine.test.ts |
| #S1 -> #S5 (handle position, pushed block CSS) | handles left of the outermost box are S5 | test/core/preview/listItemHandleStyles.test.ts |
| #S1 -> #S1,#S4 (sub-list drag); #S7 -> #S1 (drop over another list); #S1,#S2 -> #S2 (keys) | drop elsewhere is an S1 row; keys are S2 | test/integration/listItemMoves.ts |
| #S2,#S7 -> #S4 (task items); #S1 -> #S4 (tight/loose, ordered); #S7 -> #S4 (CRLF); #S2,#S7 -> #S7 (refused source) | S4 is nesting, numbering and markers | test/page/modules/listItemMove.test.ts |
| #S1 -> #S7 (one-item/included list); #S1,#S5 -> #S5; #S1 -> #S1,#S6; #S7 -> #S1 (drop in place); #S1 -> #S1,#S4 (nested); #S1,#S2 -> #S2,#S7; #S2,#S7 -> #S7 | each row is in that scenario | test/page/runtimeListItemMove.test.ts |
| #S1 removed from 'a click on a handle opens no editor' and 'placing the handles reads the box once' | no scenario names a handle click or a read count | runtimeListItemMove.test.ts |
| none -> #S2 on the list-item and admonition chord tests | S2 names both chords | test/page/runtimeBlockMoves.test.ts |
| EDIT-046#S1 removed from 'a cancel after an autosave gets no done' (S2 kept) | a cancel answer is an S2 row | test/session/blockReq.requirements.test.ts |
| none -> EDIT-046#S1 on the typed-then-deleted, CR LF real edit and move chord tests; #S3 on the mixed tests; #S2 on the CR LF real change host test; #S3 on the mixed no-change host test | they prove those rows | test/page/runtimeBlockEditorLineEndings.test.ts, test/core/edits/matchLineEndings.test.ts, test/host/editLineEndings.test.ts |
| 047#S4 -> 047#S2 (list items, blank tail) | the test proves the edges of the deletion | core/edits/blocksDelete |
| 047#S4 removed from the autosave-or-not removal plan test | it deletes; S4 is the no-deletion cases | core/edits/blocksDelete |
| 047#S2 removed, 047#S4 kept (no deleteWhenEmpty, placeholder written) | not an edge of deletion | session/emptiedBlockDelete |
| 047#S2 -> 047#S4 (autosave never carries deleteWhenEmpty); 047#S2 removed from the non-empty-text test (proves no scenario); list row 047#S2, admonition row 047#S4 | page/runtimeBlockDelete |
| 048#S3,S5 -> 048#S1 (planBlocksDelete separator and blank-tail tests) | host delete is S1 | core/edits/blocksDelete |
| 048#S1 removed from the CSS test | it proves the button placement (S2) | core/preview/blockReq.requirements |
| 048#S4 -> 048#S1 (real VS Code previewBlocksDelete and undo) | integration/emptyBlocks |
| page: bar S2+S4 -> S2; click S2 -> S1; selection button S3+S4 -> S1; editor open S1+S5 -> S2; keys S3+S4 -> S1; no-selection S3+S4 -> S3; reselect S3+S4 -> S1+S4; last S3+S4 -> S4; only S2+S3 -> S4; cursor S4+S5 -> S3; bar focused S2 -> S3 | page/runtimeBlockDelete |
| 048#S2 added to the included-block test (unmarked) | page/runtimeBlockDelete |
| session: S5 -> S1; S4+S5 -> S4 (twice) | session/emptiedBlockDelete |
| 048#S4 removed from the v43 capture row and its check | it shows a refused move, not a refused delete | visual/deleteBlockBarScenarios, capture_delete_block_bar.py |
| 049#S5 -> 049#S1, 049#S6, 050#S1, 050#S3 (by test); 049#S2 -> 049#S6, 049#S1, 049#S5, 050; 049#S1,S2 on walk/selection tests -> 050#S1 or 050#S3; 049#S6 on Alt+Arrow -> 050#S3 | old numbering | test/page/runtimeBlankLines.test.ts |
| 049#S1,S2,S5 -> 049#S4 on container runs; 049#S4,S6 -> 049#S6 where nothing shows; 050#S2,S3 -> 050#S1 (quote walk) | containers are S4, nothing-shown is S6 | test/page/runtimeBlankLinesContainers.test.ts |
| 049#S2/S3/S4/S5 -> 049#S1/S2/S3/S4 per case; blankRunAround 049#S2,S4 -> 051#S6 | scenario the assertions prove | test/core/mapping/blankRuns.test.ts, quoteBlankRuns.test.ts |
| 049#S5 -> 049#S1; 049#S1,S3 -> 049#S6 (fence); 049#S1/S2 -> 049#S4 (containers) | same | test/core/render/blankRunsList.test.ts |
| 049#S2,S5 -> 049#S6; 049#S1,S4 removed (export drops definition/footnote lines, no 049 row says it) | same | test/core/export/htmlExport.test.ts |
| 049#S2 removed (writes and deletes, no 049 row) | same | test/integration/blankLines.test.ts |
| v44 049#S3 removed; v46/v49/v52 -> 049#S6; v47 -> 049#S5,S6; v51 -> 049#S4; v54 -> 049#S2; capture functions likewise | scenario of the fixture | test/visual/blankLinesBlockScenarios.ts, capture_blank_lines_*.py |
| SwRS-EDIT-049 S4 retitled and widened to containers; S6 no longer says a quote, alert, admonition or list they hold shows nothing (the product shows blocks there); S6 names code/math directives, grid alone, tab set, footnote in a quote, closed dropdown | stale row contradicting the product and S4/S5 | requirements/tiers/swrs/editing/SwRS-MDOKFSTUDIO-EDIT-049.md |
| 051#S6 removed where nothing is refused: plain run (-> S1), quote blank copy (-> S7), click/Enter/range Enter (S1 only), integration writes (-> S1,S2,S5,S7), end-of-body insertion (-> S2), quote writes (-> S7) | wrong scenario | core/edits/blankRunContainerWrite, core/mapping/*, page/runtimeBlankLines, integration/blankLines |
| 051#S1 -> S6 (checkBlankLine, frontmatter line), -> S5 (tab/second marker, leading blanks of an item line), -> S7 (quote runs, containers), -> S3 (paste, Ctrl+V) | wrong scenario | core/mapping, page, session blankRun* |
| 051#S4/S6 -> S3 for empty Done, erased block, cancel after autosave; 051#S5 -> S7 for container fences, definition, footnote | wrong scenario | session/blankRunHost, blankRunInContainerHost, blankRunInListHost |
| 051#S1,S5 rows of fixtures v50 -> S5, v53 -> S7; capture functions likewise | wrong scenario | test/visual/blankLinesBlockScenarios.ts, capture_blank_lines_block.py, capture_blank_lines_containers.py |
| 049#S2 -> 051#S7 (container line of a message) | wrong SwRS | test/core/protocol/pageToHost.test.ts |
| 052#S1,S2 removed from the two focused-only tests (050#S3 covers them) | a focused block is not `a selected blank-line block` | test/page/runtimeBlankLines.test.ts |
| 052#S1/S2/S3 -> S4 on checkBlankLine, missing-line removal and held/failed refusal; -> S5 on end-of-text and quote removals; -> S3 on list removals; -> S1/S2 by test elsewhere | wrong scenario | core/mapping/blockRange, quoteBlankRuns, blankRunInList, session blankRun*, page, visual, capture |
| integration 052#S2 -> S1, S3, S5 | deletes and one undo, no key press | test/integration/blankLines.test.ts |
| 053 markers on page Escape tests -> S3 (and `patch alone does not end a detached save` -> S2) | Escape/closing behaviour | test/page/runtimeDetachedSaveEnds.test.ts |
| 053 -> S3 on the unchanged-save test; removed from the in-flight control test and the saved-then-patch test | prove FM-028, not 053 | test/page/runtimeFrontmatterSaveEnds.test.ts |
| 053 markers -> Escape cell tests S3, patch/answer closes S1, error loop S2 | rows | test/page/runtimeSaveEnds.test.ts |
| 053 markers re-numbered per row (S1,S2,S3) | rows | test/session/detachedSave.test.ts, test/page/runtimeDetachedSave.test.ts |
| 054#S1 -> 055#S1 on the raw-copy-takes-over test | it proves the raw copy, not the host posting | test/page/runtimeRawCopy.test.ts |
| 054#S1 -> 054#S2 (another render, content patch) | the page holds no usable text | test/page/runtimeRawCopy.test.ts |
| added 055#S2 (the scenarios already assert native copies) | rows | test/integration/realInput/rawCopy.ts, test/visual/capture_raw_copy.py |
| added 059#S1/S2 (visual side-by-side raw copy) | asserts old-side text out of the HTML, old-side edge native | test/visual/capture_raw_copy.py |
| added 060#S1 | checks both clipboard formats without chrome | test/page/rawCopyChromeInChromium.test.ts |
| 061#S2/S3 -> add S1 on the setting test (off, absent, not a boolean) | rows | test/page/runtimeRawCopy.test.ts |
| 061#S2/S3 -> 058#S1 on 'a copy of the whole document is still the whole source' | proves Select all, no 061 row | test/page/runtimeRawCopy.test.ts |
| 061#S2/S3 -> S1 (host writes false) and S1/S2 -> S1 (page defaults) | no setting-on outcome | test/core/configuration/settingsRegistry.test.ts |
| 061#S1 -> S3 on the balanced drag from a bold word | setting on | test/integration/realInput/rawCopy.ts |
| 062: inline bold test +S1,S2; link test S3,S4 -> S3; code/role S1,S4 -> S1,S3; math test 062#S2 -> 056#S1; base seam 062#S2 -> S1,S3 | rows did not match the edges crossed | rawCopyBalanceInline, rawCopyBalanceContainers |
| 063: admonition A start S3,S4 -> S1,S3; end S3,S4 -> S4; blockquote/alert S3 -> S1,S2,S3; nested S2 -> S2,S3,S4; unclosed S2,S4 -> S2; base seam +S3 | rows did not match | rawCopyBalanceContainers |
| 063: tab set S3,S4 -> S1,S2,S3; CR LF +S3; whole document 063#S1,S2 -> 058#S1; clean edges 063#S2 -> 056#S1; nesting grid +S1,S2 | rows did not match | rawCopyBalanceBlocks, rawCopyBalanceNesting |
| 064: indented code S2 -> S1,S3; 065: admonition table S3,S4 -> S3; 067: ATX test +S1, S4 -> none, setext S3,S4 -> S4, base seam S1,S4 -> S1,S3 | rows did not match | rawCopyBalanceBlocks, rawCopyBalanceContainers |
| 066: nested-crossed/parent/column-3/blockquote tests -> S1,S3; ordered/admonition lists -> S3 (S2,S4 removed where the cut crosses the item end) | rows did not match | rawCopyBalanceLists, rawCopyBalanceNesting |
| visual: balanced 062 S2,S3,S4 and 063 S2,S3,S4; nesting grid 063#S1 and 066#S1 (setting on only) -> 063/066 S2,S3,S4; blocks 067#S4, 065#S4 removed; lists 066#S4 removed | checked cases only | capture_raw_copy_balanced.py |
| SwRS EDIT-067 S2 row (from l to o of `## Hello`) -> `llo` of `## Hello world`, both edges before the heading end | product copies `## llo` when the end is at the heading end (an edge at the end of a block counts as leaving it, asserted by the base seam case); intended behaviour, not changed | SwRS-EDIT-067 |
| SwRS EDIT-071 S1 GIVEN also a frontmatter key editor over its cap | the normative covers field names and two marked tests prove it | SwRS-EDIT-071 |
| 072: registry order S1,S3 -> S3; chart actions S3 -> S9; inline code tests S1 -> S3; tabs/plantuml slash S1,S9 -> S9; T21 S1,S7 -> S2,S3; S1,S10 -> S10; T28 S2,S7 -> S2; P6 S2,S7 -> S2,S9; editPalette select S1 -> S1,S10 | rows did not match what the tests check | editPalette, paletteActions, inlineCodeAction, slashSyntaxCoverage, runtimeEditPalette, runtimePaletteActions |
| SwRS EDIT-072 S2 table rows: strict adds Table of contents, gfm has nine GitHub buttons (Option), myst adds Card, Grid, Content tabs, Code-block (MyST), full adds PlantUML diagram | product and T21 show them | SwRS-EDIT-072 |
| (added) editingConfiguration fallback +072#S7; palette colour code/list table tests +072#S2; pageToHost mode +072#S10 | proves a row | editingConfiguration, editPalette, pageToHost |
| SwRS EDIT-071 S1 GIVEN: adds the frontmatter key or value editor over its cap | rows the tests check | SwRS-MDOKFSTUDIO-EDIT-071.md |
| EDIT-073#S1 removed (T21c "the rule button is three dashes") | proves no S1 outcome | runtimeEditPalette.test.ts |
| SwRS EDIT-073 S1: "within 100 ms" -> "over 120 ms" | contradicts PREVIEW-063 and the product (shared 120 ms slide) | SwRS-MDOKFSTUDIO-EDIT-073.md |
| integration dropFiles: +075#S2 | drops image and headless file | integration/dropFiles.test.ts |


Corrections found later, by requirement:

- 077#S1,S3 : -> 077#S8 : previewStylesGutter "the frame reserves..."
- 077#S3 : -> 077#S8 : integration/editToolbarCover
- 077#S4 : -> 077#S5 : integration/tallBlockScroll
- 077#S3,S8 : removed (tests of a test helper) : page/escapeClose (2)
- 077#S3 / S6 : -> 137#S3 / 137#S1 : page/figureEditButtonClearance (Edit figure button)
- 077#S1,S6 : -> 077#S5 (all four tests of the reveal delta) : modules/caretReveal
- 077#S3,S6 : removed (132 behaviour) : session/toolbarReq "the page does not follow..."
- 077#S1,S6 : -> 077#S8 : capture_edit_checks check_edit_palette_clearance, visual v27
- 077#S2,S6 : -> 077#S8 : visual v28
- 077#S3,S4 : -> 077#S3,S8 / 077#S3,S5 : capture_edit_checks check_tall_block_scrolled / edit-palette-tall-light
- 077#S3 : -> 077#S8 : runtimeEditPalette "P4: the clearance reserve..."
- 077 S2 no palette / removal / cell and frontmatter rows unmarked : 077#S2 on three existing tests : - (tests read)
- 077 S4 static palette: no scroll padding, checked again on scroll; CSS row unmarked : P4 asserts + 077#S4 on two tests : scroll listener not syncing
- 078#S3 figure form Escape : assert the text box takes the focus; add the Cancel case (focus, nothing written, editor open)
- 078#S3 emoji picker "an emoji" : Escape pressed on an emoji button (was: filter only)
- 078#S3 heading list Escape : assert no message is posted
- 078#S3 link panel Cancel, typing, mouse press : assert the editor stays open and no save/cancel is posted
- 078#S5 marker on the figure Escape test : removed (S5 is the emoji filter)
- 078#S1 alert list (visual) : check_edit_palette also asserts the right edge stays in the frame (v01, v16, v17 pass)
- 080#S1 one undo restores : marker added to visual check_edit_palette
- 080#S2 marker on runtimeEditPalette T21 (stubs execCommand) : removed
- 080#S2 : new test/page/runtimeEditRefusals.test.ts: command absent or declining, splice, autosave as after input, selection
- 080#S3 : new editPalette test: refused colour keeps text and focus, valid selection applies
- 080#S4 rows : status line: List table lossy refusal in the running page, slash command without reason; slash refusal unit test marked
- 080#S5 : new inlineMarkerRefusals test (four rows); wrong 080#S5 marker removed from editActions "selection cutting into a marker run"
- 081#S1 Heading 2 : marker on the ["2","a : bc","## a : bc"] row
- 081#S2 tooltip Heading level : assert added to T21b (tooltips)
- 081#S4 one to six signs : new inlineCodeAction test (level 1 on 1..6 signs)
- 081#S5 level 2 on level 2, level 9 : marker on the editActions test that had none
- 083#S2 duplicates : new inlineCodeAction test (was marked on a test with no duplicate)
- 084#S1 picker contents, cell editor : contents test re-marked S1 (was S2,S3) with title/name/placeholder/Remove asserts; new cell-editor test
- 084#S2/S3 swatch, hex field : markers on the two tests that apply and refuse
- 084#S4 update rows and cell rows : markers on the update test; two cell rows added (had no test)
- 084#S5 : markers moved to nest/balanced/update tests, removed from the wrap test
- 085#S3/S4 : markers corrected (S4 was on two tests with no invalid code); S3 on the runtime hex test
- 085#S4 field aria-invalid : new editPalette test on the in-place picker
- 086 : S3 click closes/replaces unmarked by a clicking test (1) : 086#S3 on a never-clicking emoji-contents test : editPalette T24 tests
- 092#S1 : "dated now" not asserted : date checked between test start and now
- 092#S3 : control characters not tested (only "\n") : control-character and empty-after-cleaning rows
- 092#S5 : "ends with an HTML block" row missing : passage added
- 092#S8 : preview.showComments off row unmarked : marker on REVIEW-050#S2 test
- 093#S1 : "no type lit", empty-line row with list open; multi-line and quote rows unmarked : asserts + 2 markers
- 093#S3 : wrong marker on insertion test; list-open rows, TIP on TIP, INFO untested/unmarked : marker removed; markers on 2 UI tests and 2 action tests; TIP and INFO asserts
- 093#S4 : wrong marker on admonition menu test; not-measurable row unmarked : moved
- 093#S5 : modified arrows, Shift+Enter, ArrowRight/Home/End/PageUp/PageDown, typing, second Escape untested : new test "the type list takes only its own keys" + runtime steps
- 094#S1 : "after the paragraph, set apart" only tested at end of text : row with text after
- 094#S2 : two selected lines never tested : assert
- 094#S1 : row contradicts product: the block is inserted at the caret, so a caret inside a paragraph splits it (shared by every sample insertion) : GIVEN corrected to "at the end of a paragraph"; reported as doubtful
- 095#S1 : labels [^1] [^2] -> [^3] not tested : assert
- 096#S3 : end-of-line selection, no-selection test and list test unmarked : assert, 2 markers
- 096#S4 : three-colon "hint" row : assert
- 096#S5 : ten types not each tried; "Only the ten types and custom are accepted" false (version types of EDIT-116) : asserts, statement corrected
- 096#S3 : wrong marker on the dropdown test : removed
- 098#S2 : "with b selected" not asserted : assert
- 100#S1 : filter names, data-choice-filter, Citation row, detail after em dash, unavailable note untested : new test in paletteReq.requirements
- 100#S2 : wrong marker on truncated-note test; every word, ignoring case, emptied, label not matched untested : moved; new filter test
- 100#S4 : both empty-list notes, host error, late answer untested : new test
- 102#S2 : native dialog options and answer path untested; restricted-read test marked S1, page test marked S2, runtime test marked S2 : asserts on pickFile options and path; markers moved
- 102#S3 : answer ok true cancelled true; blur saves again after cancel untested : session and runtime asserts, markers
- 102#S5 : marker on core docReference test (host side) instead of the page role test; angle bracket path : marker moved; assert
- 104 : S1/S2 markers swapped; S3 path row (space, no angle brackets) unchecked; S5 rows "inside figure / lone image" and "nested" unmarked; realWindowGaps carried S7 for S6; refused-Browse test carried S7 : markers moved; assert added (editActions); lone-image test asserts no dialog; locateFigure test marked
- 105 : S5 caption text selected unchecked; S7 rows only on a YAML test (wrong); locateFigure and Edit-figure tests unmarked; "first figure" undistinguished; S9 valid-values row unmarked : selected assert; YAML marker removed; second figure in locateFigure and Edit-figure tests; markers added
- 106 : S1 range of the edit unchecked; S4 fence/spacing/width-only tests unmarked; S5 emptied width/alt unchecked; S6 caption+legend both edited unchecked : asserts and markers added
- 107 : S3 rows 120 chars, other labels before heading, inner blanks, 101 chars, leading blanks unchecked; S4 carried by a real-window test with no size check, cap test unmarked : new S3 test; cap test marked S4; integration marker S4 -> S1
- 108 : S2 folder list unchecked; S3 search cancel unchecked, timeout test unmarked, integration S3 wrong; S4 clip and order unchecked; S5 doubtful marker on 2 MiB test, first-file-wins and cap unmarked; S6 answer shape of citations unchecked : asserts added, markers moved, new session test for the answer
- 109 : S1 dialog options at the session bench, S2 ok true, S3 reasons of outside-workspace, not-image, non-local, unusable name, stale, not-a-file, failed dialog unchecked; S1/S4 on the standalone test and S1 on the Windows-path test wrong : 2 session tests; markers moved (S3, S4)
- 110 : S1 jpeg/gif/webp/case at the handler; S2 partial name, 5-attempt cap, other rename error; S3 failed delete, 9-char suffix; S4 handler refusal; S5 type/size/bytes/order cases and unmarked tests; S6 failed-write test unmarked; S7 gif, webp, long edit id : tests in pasteImageWrite and paletteReq; markers
- S9 empty result reaches the page : unmarked : 112 empty-answer test also marked 113#S9
- S2 the attributes that are read : only the dropped ones under a 114 marker : case reading all of them
- S5 composition while open closes, letter keeps it : no marker : slashMenu test marked, letter assert
- S6 // stays plain text; space or any whitespace keeps slash and space : no marker on the unit test, wrong one on the real-window scenario; text not asserted : marked, moved, box value asserted for space and tab
- S1 caret in a pipe or list table : no 116 marker : marked (editPalette)
- S5 Key commands in MyST and GFM : only a real-window marker on a scenario that never types /kbd : runtimeEditorFlush test; marker replaced by 115#S1, 116#S1 (what the scenario checks)
- S5 Escape, then Escape cancels : no unit marker (real window uses another query, does not check cancel) : runtimeEditorFlush test marked
- S5 Tab left to text, Shift+Enter : not asserted under a 117 marker : asserted
- S3 one match, no match : formula assert only; "No command" not under a 119 marker : explicit asserts
- S3 the TODO action unwraps TODO comments : tests not marked : marker added on the todo cases loop
- markers : untouched round trip was S1,S2; changed-values S4; new option S4; Apply without change S1; two tests missed S3 : moved to S3 (6 blocks) : -
- S1 table : its rows ran in a test not marked S1 : S1 marker added : -
- S10 bare backtick : PRODUCT BUG: beside a bare backtick Inline code wrapped the word and merged the runs into broken markdown, where the row says no edit : fixed in inlineEditActions.ts toggleInlineCode (2 lines, has EDIT-129 implements marker); test in inlineMarkerRefusals : break fails
- markers : todo toggle test marked S4,S5; quote S3; checkbox S5; bullet S5; numbered S1; slash choose S4; option tests S3,S4,S1 : moved or removed (10 blocks); todo toggle now 123#S3 : -
- S4 rows : five checkbox tests (remove, caret, several lines, empty line, own inverse) had no marker : marked S4 : -
- S1 editor open, caret, page : only the integration test (unmarked for 132) : marker on tallBlockScroll; runtime test of the page autosave : break fails
- 135 S1 rows 2, 3 : tests unmarked : markers on blockRange tests : -
- 135 S1 integration marker : wrong: checks a mismatched originalText : marker removed : -
- 135 S2 rows : marker on a test with no conflict; conflict tests unmarked : markers moved; session + page tests of message, kept text, free lock : r2breaks/e135.py
- S1 alert or admonition pushed : test unmarked for 136 : marker on nested admonitions test : r2breaks/e136.py
- S1 open editor and form : test unmarked : marker on runtime form test : -
- S2 "a scroll: hidden" : contradicts the product (button follows) : SwRS row corrected; marker of clearance scroll test S1 -> S2 : r2breaks/e137.py
- S2 integration marker : wrong : removed : -
- S2 visual marker : wrong (checks S3) : moved to S3 : -
- S1 marker on work growth test : wrong (checks 139) : removed : -
- S1 marker on footnote neighbour test : wrong (checks the neighbour a move sends) : moved to 020#S6 : -

Corrections of the specification's section 3 that the lists above leave out:

| Test | Marker change |
| --- | --- |
| `test/core/protocol/pageToHost.test.ts`, block move | 020 S4, S5 and 042 S10 removed (042 S7 kept) |
| same file, block clipboard | 042 S7, S9 -> S8, S9, S10 |
| same file, properties save | 042 S4, S5 removed |
| `test/core/mapping/insertion.test.ts`, lone CR | 018 S2 -> S4 |
| same file, leading blank lines | 018 S5 -> S6 |
| `test/session/blockReq.requirements.test.ts`, first save for missing lines | 034 S6 -> S2 |
| same file, five-second pin | 035 S1 -> S4 (S5 kept) |
| `test/page/paletteReq.requirements.test.ts`, stale figure form | 105 S5 removed |
| `test/page/runtimeBlockEditor.test.ts`, find bar | 039 S3 -> S1 |
| `test/page/modules/editActions.test.ts`, keyboard role | 129 S6 removed (S7 kept) |
| same file, role selection | 129 S7 -> S6, S8 |
| `test/page/modules/inlineCodeAction.test.ts`, alert icon | 116 S2 -> S7 |
