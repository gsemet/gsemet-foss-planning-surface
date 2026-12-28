T = ["page/runtimeBlockSelection.test.ts", "page/runtimeBlockSelectionScenarios.test.ts"]
BREAKS = [
    ("detachKeepBoth", "src/page/features/detachedSave.ts", "blockEditor.clearPendingBlockNavigation();\n      state.pendingBlockSelection = undefined;\n      // A paragraph", "blockEditor.clearPendingBlockNavigation();\n      // A paragraph", T),
    ("cancelSelects", "src/page/features/blockSelectionView.ts", "const waiting = state.activeBlockEdit === edit\n", "const waiting = true\n", T),
]
