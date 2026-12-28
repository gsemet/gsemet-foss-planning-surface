T = ["page/runtimeBlockSelectionScenarios.test.ts"]
BREAKS = [
    ("detach-and-flight", "src/page/features/detachedSave.ts",
     ["blockEditor.clearPendingBlockNavigation();\n      state.pendingBlockSelection = undefined;\n      // A paragraph",
      ], ["blockEditor.clearPendingBlockNavigation();\n      // A paragraph"], T),
]
