D = "requirements/tiers/swrs/editing/SwRS-MDOKFSTUDIO-EDIT-"
def f(n): return D + n + ".md"
M = "test/integration/realInput/markers.ts"
R = "test/integration/realInput/"

EDITS = [
    # Notes that name a file that no longer exists.
    (f("009"), M + " (scenario scenarioParagraphBlurCommit", R + "blockKeys.ts (scenario scenarioParagraphBlurCommit"),
    (f("009"), "asserts only that the first editor closed; scenario scenarioTypingUndoGrouping", "asserts only that the first editor closed) and " + R + "textEditing.ts (scenario scenarioTypingUndoGrouping"),
    (f("009"), "frontmatterFields.ts, marked in " + M + " (scenario", "frontmatterFields.ts (scenario"),
    (f("011"), M + " (scenarioCtrlEnterCommit", R + "blockKeys.ts (scenarioCtrlEnterCommit"),
    (f("014"), M + " (scenarioTabIndents", R + "editorWidgets.ts (scenarioTabIndents"),
    (f("015"), M + " (real-input scenario scenarioUndoStaysInEditor", R + "textEditing.ts and " + R + "editorWidgets.ts (real-input scenario scenarioUndoStaysInEditor"),
    (f("016"), M + " (real-input scenario scenarioArrowNavigation", R + "blockKeys.ts (real-input scenario scenarioArrowNavigation"),
    (f("017"), M + " and test/visual/", R + "renderPatching.ts and test/visual/"),
    (f("017"), "screenshots r17 and r18 in " + R + "renderPatching.ts)", "screenshots r17 and r18)"),
    (f("024"), M + ": real-input scenario", R + "blockKeys.ts: real-input scenario"),
    (f("027"), M + ", real-input scenario", R + "blockKeys.ts, real-input scenario"),
    (f("033"), "flushBeforeNavigate.ts with the markers in " + M + " (host", "flushBeforeNavigate.ts (host"),
    (f("035"), "editorWidgets.ts with the markers in " + M + ": real-input", "editorWidgets.ts: real-input"),
    (f("078"), "(scenarioFigureEditor, via " + M + ": Escape", "(scenarioFigureEditor: Escape"),
    (f("105"), "(scenarioFigureEditor, with its markers in " + M + "; checks", "(scenarioFigureEditor; checks"),
    (f("116"), M + " and the real-window scenario", "the real-window scenario"),
    (f("118"), "(real-window scenario scenarioSlashMenu, markers in " + M + ")", "(real-window scenario scenarioSlashMenu)"),
    # Notes that stopped being true.
    (f("002"), "No unit test covers the editor that is still waiting for its source.", "test/page/runtimeEditModeScenarios.test.ts covers the editor that is still waiting for its source."),
    (f("008"), "The cell that cannot be parsed is not asserted here.", "The same test checks the raw names of a cell whose source is no pipe table."),
    (f("012"), "The unit-level path of handleEditCancel has no test.", "test/session/blockReq.requirements.test.ts covers the unit-level path of handleEditCancel."),
    (f("018"), "trailing line breaks, out of range lines); the stale message has no assertion", "trailing line breaks, out of range lines); test/session/blockReq.requirements.test.ts (the final save of a new block of only whitespace); the stale message has no assertion"),
    (f("024"), "it asserts only that the second chord posts a second message, so the focus and the missing reason are untested", "the block has the focus, the reason shows and the second chord posts again"),
    (f("028"), "(refusal shown, held key; the five-second timer is not asserted)", "(refusal shown, held key)"),
    (f("028"), "(keys stay with the browser).", "(keys stay with the browser); test/page/runtimeBlockSelectionScenarios.test.ts (the five-second timer)."),
    (f("033"), "the posting path of the warning has no test.", "test/session/blockReq.requirements.test.ts covers the warning the host shows after a refused flushed save."),
    (f("034"), "saves and cancels of mismatching edits); the message texts of these two rows have no assertion.", "saves and cancels of mismatching edits); test/session/blockReq.requirements.test.ts asserts their message texts (`a save or a cancel that does not name the held edit is refused and changes nothing`)."),
    (f("035"), "the hidden-element fallback of the table row is read from pinFields and has no table-specific test; the page at the top case has no test of its own.", "the hidden-element fallback of the table row is read from pinFields; test/page/runtimeEditPinScenarios.test.ts covers it and the out of range values, and test/page/blockReq.requirements.test.ts the page at the top (`opening an editor on a page at its very top does not scroll it`)."),
    # Rows corrected to the product.
    (f("014"), "| Enter with Alt, Ctrl or Cmd, with a non-collapsed selection or during an IME composition | The page leaves the key to the text box |", "| Enter with Alt, with a non-collapsed selection or during an IME composition (Enter with Ctrl or Cmd is Done, see SwRS-MDOKFSTUDIO-EDIT-011) | The page leaves the key to the text box |"),
    (f("015"), "| The text holds exactly those characters, the focus and the caret stay at the end and the autosave carries the exact text with its newline |", "| The text holds the six spaces and the word exactly, Enter continues the list on the next line with its indentation and marker (SwRS-MDOKFSTUDIO-EDIT-014), the focus and the caret stay at the end and the autosave carries the exact text with its newline |"),
    (f("034"), "| A previewEditSave with another editId, document, range, original text or revision than the held edit |", "| A previewEditSave with another editId, range, original text or revision than the held edit |"),
    (f("034"), "| A previewEditCancel with another editId, document, range, original text or revision than the held edit | The answer carries \"The preview block edit is stale. Reopen the block before cancelling.\" and nothing changes |", "| A previewEditCancel with another editId, range or revision than the held edit | The answer carries \"The preview block edit is stale. Reopen the block before cancelling.\" and nothing changes |\n| A previewEditSave or a previewEditCancel that names another document than the preview | The message is dropped without an answer and nothing changes |"),
    (f("034"), "and every field of the held edit is compared;", "a save compares every field of the held edit, and a cancel its edit id, document, revision, request id, range and blank run;"),
]
