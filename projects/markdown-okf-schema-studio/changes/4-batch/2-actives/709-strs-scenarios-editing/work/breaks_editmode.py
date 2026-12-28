M = "src/page/features/editMode.ts"
T = ["page/runtimeEditModeScenarios.test.ts"]
BREAKS = [
    ("001 S3 upper X", "src/core/render/checkboxMarkers.ts", r"/^\[([ xX])\]/u.exec(lineText.slice(column, column + 3))", r"/^\[([ x])\]/u.exec(lineText.slice(column, column + 3))", ["core/edits/sourceEdits.test.ts"]),
    ("002 S4 editor kept", M, "        rt.blockEditor.closeBlockEdit(false);\n      }\n    }\n    // @implements_req SwRS-MDOKFSTUDIO-EDIT-138", "      }\n    }\n    // @implements_req SwRS-MDOKFSTUDIO-EDIT-138", T),
    ("002 S6 status made", "src/page/features/blockSelectionView.ts", "    if (!selectionStatus && count === 0) return;\n", "", T),
    ("002 S6 status made 2", "src/page/features/blockSelectionView.ts", "    if (!blockSelection.isActive() && selectionElements.length === 0 && !hadBlank) return;\n    blockSelection.clear();\n    renderBlockSelection([]);", "    blockSelection.clear();\n    selectionElements = [];\n    ensureSelectionStatus();", T),
    ("006 S3 focusout", M, '      document.addEventListener("focusout", () => setEditHover(undefined));\n', "", ["page/runtimeBlockEditor.test.ts"]),
]
