R = "src/page/runtime.ts"
BREAKS = [
 ("chromium-rename", R, 'editInFlight(state) || state.activeFrontmatterEdit\n      ? "Save or cancel the open edit before renaming', 'editInFlight(state)\n      ? "Save or cancel the open edit before renaming', ["page/blockEditorInChromium.test.ts"]),
 ("chromium-thread", R, 'editInFlight(state) || state.activeFrontmatterEdit\n      ? "Save or cancel the open edit before changing', 'editInFlight(state)\n      ? "Save or cancel the open edit before changing', ["page/blockEditorInChromium.test.ts"]),
 ("second-editor", "src/page/features/blockEditor.ts", "    if (state.activeBlockEdit) return;\n    // A save left in flight", "    // A save left in flight", ["page/blockReq.requirements.test.ts"]),
 ("shift-arrow-field", "src/page/features/blockSelectionView.ts", "if (editInFlight(state) || state.activeFrontmatterEdit) return;\n        const target = event.target;\n        if (ownsKeys", "if (editInFlight(state)) return;\n        const target = event.target;\n        if (ownsKeys", ["page/runtimeBlockSelection.test.ts"]),
 ("shift-arrow-in-box", "src/page/features/blockSelectionView.ts", "        if (ownsKeys(target, \"[data-sphinx-preview-block-editor], [data-okf-properties], [data-okf-frontmatter-editor]\", true)) return;\n", "", ["page/runtimeBlockSelection.test.ts"]),
 ("host-reply", "src/session/features/sourceEdits.ts", "if (preview.edits.active) return fail(", "if (preview.edits.active && action !== \"reply\") return fail(", ["session/reviewReqThreads.requirements.test.ts"]),
 ("thread-delete", "src/page/modules/inlineThread.ts", "      if (blocked) {\n        status.textContent", "      if (blocked && type === \"previewThreadReply\") {\n        status.textContent", ["page/modules/inlineThread.test.ts"]),
 ("rename-reason", "src/page/modules/labelRename.ts", "      say(reason);\n", "      say(\"Save or cancel first.\");\n", ["page/modules/labelRename.test.ts"]),
 ("replacement-cancel", "src/page/features/contentPatch.ts", "if (!blankRunEdit) rt.blockEditor.closeBlockEdit(false);", "if (!blankRunEdit) rt.blockEditor.closeBlockEdit(true);", ["page/runtimeEditInFlight.test.ts"]),
 ("click-closes-first", "src/page/features/editMode.ts", "      if (!edit.finishing && !rt.blockEditor.postBlockEditSave(true)) {", "      rt.blockEditor.closeBlockEdit(false);\n      if (!edit.finishing && !rt.blockEditor.postBlockEditSave(true)) {", ["page/runtimeContentPatch.test.ts"]),
 ("plus-no-wait", "src/page/features/blockEditor.ts", "if (rt.detachedSaves.deferOpen(target, selectedCell, initialCaretPosition)) return;", "void rt.detachedSaves;", ["page/fmtableReqFrontmatter.requirements.test.ts"]),
]
