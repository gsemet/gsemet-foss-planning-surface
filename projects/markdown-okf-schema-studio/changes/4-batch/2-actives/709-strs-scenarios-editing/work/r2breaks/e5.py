PI = "src/page/features/pageInput.ts"
LE = "src/page/features/linkEditing.ts"
LN = "src/page/modules/linkNavigation.ts"
LR = "src/page/modules/labelRename.ts"
CP = "src/page/features/contentPatch.ts"
BE = "src/page/features/blockEditor.ts"
BSE = "src/page/features/blockSourceEditor.ts"
HE = "src/session/features/blockEdits.ts"
L = ["page/linkEditModeClick.test.ts"]
BR = ["page/blockReq.requirements.test.ts"]
SE = ["page/runtimeSaveEnds.test.ts"]
BREAKS = [
    ("005#S1 click on the picture", PI, "        const linkEdits = linkActivationEdits(state.editMode, event);\n", "        if (event.target instanceof Element && event.target.tagName === \"IMG\") return;\n        const linkEdits = linkActivationEdits(state.editMode, event);\n", BR),
    ("005#S1 block not hidden", BE, "      renderedTarget.setAttribute(\"data-sphinx-preview-editing\", \"true\");\n", "", ["page/runtimeBlockEditor.test.ts"]),
    ("005#S7 reading click opens", PI, "        if (state.editMode) {\n          event.preventDefault?.();\n          const eventTarget", "        if (state.editMode || event.type === \"click\") {\n          event.preventDefault?.();\n          const eventTarget", BR),
    ("005#S6 value link opens by key", PI, "        if (element && element.closest('a[data-sphinx-preview-navigation^=\"okf-link:\"]')) return;\n", "        if (element && element.closest('a[data-sphinx-preview-navigation^=\"okf-link:\"]')) { rt.editMode.openMappedEditor(element.closest<HTMLElement>(MAPPINGS_SELECTOR)!, element); return; }\n", BR + L),
    ("005#S6 thread link edits", LE, "    || element.closest(\".okf-comment-body\")\n", "", L),
    ("005#S6 label icon opens the block", LR, "    event.stopImmediatePropagation();\n    const name", "    const name", L),
    ("005#S4 reading Space does nothing", LN, "if (event.key === \"Enter\" || event.key === \" \") activate(event);", "if (event.key === \"Enter\") activate(event);", L),
    ("005#S4 link block not reopened", CP, "      rt.editMode.resumePendingBlockNavigation();\n", "", L),
    ("005#S8 CR ending forgotten", BSE, ": originalText.endsWith(String.fromCharCode(13))\n          ? String.fromCharCode(13)", ": originalText.endsWith(String.fromCharCode(13))\n          ? \"\"", ["page/runtimeBlockEditorLineEndings.test.ts"]),
    ("005#S8 insertion answer loses insertAfterLine", HE, "        originalText: \"\",\n        insertAfterLine: message.insertAfterLine,\n", "        originalText: \"\",\n", ["session/blockReq.requirements.test.ts"]),
    ("005#S8 answer loses its lines", HE, "      endLine: message.endLine,\n      originalText,\n", "      originalText,\n", ["session/blockReq.requirements.test.ts"]),
    ("005#S9 pending move kept", BSE, "      blockEditor.clearPendingBlockNavigation();\n      state.pendingBlockSelection = undefined;\n      edit.finishing = false;\n", "      state.pendingBlockSelection = undefined;\n      edit.finishing = false;\n", SE),
    ("005#S9 pending selection kept", BSE, "      blockEditor.clearPendingBlockNavigation();\n      state.pendingBlockSelection = undefined;\n      edit.finishing = false;\n", "      blockEditor.clearPendingBlockNavigation();\n      edit.finishing = false;\n", SE),
    ("005#S9 input not taken again", BSE, "      edit.finishing = false;\n      edit.lastPostedText = undefined;\n", "      edit.lastPostedText = undefined;\n", SE),
    ("005#S9 another edit id answers", BSE, "if (!edit || message.editId !== edit.editId) return;", "if (!edit) return;", SE),
    ("005#S9 second text replaces the box", BSE, "if (typeof message.originalText !== \"string\" || edit.textarea || edit.tableInput) return;", "if (typeof message.originalText !== \"string\") return;", SE),
]
