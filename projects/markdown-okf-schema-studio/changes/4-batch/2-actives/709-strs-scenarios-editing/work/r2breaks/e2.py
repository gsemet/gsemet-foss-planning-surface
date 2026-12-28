EM = "src/page/features/editMode.ts"
BREAKS = [
    ("002#S1 tooltip", EM, 'const tooltip = enabled ? "Exit edit mode"', 'const tooltip = enabled ? "Leave edit mode"', ["page/runtimeEditModeScenarios.test.ts"]),
    ("002#S1/S3 order", EM, "        host.postMessage({\n          type: \"previewEditModeChanged\",", "        applyEditMode(nextEditMode);\n        host.postMessage({\n          type: \"previewEditModeChanged\",", ["page/runtimeEditModeScenarios.test.ts"]),
    ("002#S3 final", EM, "rt.blockEditor.postBlockEditSave(true);\n      } else {", "rt.blockEditor.postBlockEditSave(false);\n      } else {", ["page/runtimeEditModeScenarios.test.ts"]),
    ("002#S5 announcer", "src/page/features/blockSelectionView.ts", 'count === 0 ? "" : count', 'count === 0 ? "0" : count', ["page/runtimeBlockSelection.test.ts"]),
    ("002#S7 wrap", "src/core/preview/styles/editModeStyles.ts", 'html[data-sphinx-preview-edit-mode="on"] [data-sphinx-preview-edit-hover="true"] {', 'html[data-sphinx-preview-edit-mode="on"] p { white-space: pre-wrap; }\nhtml[data-sphinx-preview-edit-mode="on"] [data-sphinx-preview-edit-hover="true"] {', ["page/blockEditorInChromium.test.ts"]),
]
