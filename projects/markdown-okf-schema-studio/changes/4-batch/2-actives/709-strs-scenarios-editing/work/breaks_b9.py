BREAKS = [
    ("039S2", "src/page/features/detachedSaveState.ts",
     "return state.activeBlockEdit !== undefined || state.detachedSave !== undefined;",
     "return state.detachedSave !== undefined;",
     ["page/runtimeEditorScenarios.test"]),
    ("042S5", "src/core/protocol/pageToHost.ts",
     "|| (BLOCK_EDIT_TYPES.includes(type)\n        && Number.isSafeInteger(message.insertAfterLine)", "|| (true\n        && Number.isSafeInteger(message.insertAfterLine)", ["core/protocol/pageToHost.test"]),
]
