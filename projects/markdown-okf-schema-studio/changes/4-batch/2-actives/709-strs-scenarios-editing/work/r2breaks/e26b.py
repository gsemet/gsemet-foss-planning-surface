T = ["page/runtimeBlockSelection.test.ts", "page/runtimeBlockSelectionScenarios.test.ts"]
BREAKS = [
    ("detachKeep", "src/page/features/detachedSave.ts", "blockEditor.clearPendingBlockNavigation();\n      state.pendingBlockSelection = undefined;\n      // A paragraph", "blockEditor.clearPendingBlockNavigation();\n      // A paragraph", T),
]
