BE = "src/page/features/blockEditor.ts"
SE = "src/page/features/blockSourceEditor.ts"
CH = ["page/blockEditorInChromium.test.ts"]
BREAKS = [
    ("008#S2 New block", BE, '? "New block"', '? "Block"', ["page/runtimeBlockMoves.test.ts"]),
    ("008#S9 attributes", SE, '    textarea.setAttribute("autocomplete", "off");\n', "", ["page/runtimeBlockMoves.test.ts", "page/runtimeBlockEditor.test.ts"]),
    ("008#S3 linux done key", BE, '(applePlatform ? "⌘↩" : "Ctrl+Enter")', '"⌘↩"', ["page/runtimeCardOptionEnter.test.ts"]),
    ("008#S4 order", BE, "buttons.appendChild(doneButton);\n    buttons.appendChild(cancelButton);", "buttons.appendChild(cancelButton);\n    buttons.appendChild(doneButton);", ["page/runtimeBlockEditor.test.ts"]),
    ("008#S5 keep focus", BE, "event.preventDefault?.();\n    doneButton", "undefined;\n    doneButton", CH),
    ("008#S10 hidden", "src/core/preview/styles/editModeStyles.ts", '`[data-sphinx-preview-editing="true"] {\n  display: none !important;', '`[data-sphinx-preview-editing="true"] {\n  display: block;', CH),
]
