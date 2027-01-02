BREAKS = [
    ("S1 no guard at the start of the autosave", "src/session/features/blockEdits.ts",
     "preview.scroll.ownEditUntil = Infinity;", "", ["session/blockReq.requirements.test.js"]),
    ("S1 autosave moves the caret", "src/page/features/blockEditor.ts",
     "edit.autosaveTimer = undefined;\n      postBlockEditSave(false);",
     "edit.autosaveTimer = undefined;\n      postBlockEditSave(false);\n      edit.textarea?.setSelectionRange(0, 0);",
     ["page/runtimeEditorScenarios.test.js"]),
]
