VIEW = "src/page/features/blockSelectionView.ts"
NEW = ["page/runtimeBlockSelectionScenarios.test.ts"]
OLD = ["page/runtimeBlockSelection.test.ts"]
BREAKS = [
    ("025 S7 fields", VIEW, '        const target = event.target;\n        if (ownsKeys(target, "[data-sphinx-preview-block-editor], [data-okf-properties], [data-okf-frontmatter-editor]", true)) return;\n        const blank = blockSelection.isActive()', '        const target = event.target;\n        const blank = blockSelection.isActive()', NEW),
    ("028 S5 reading mode", VIEW, "if (!key || !state.editMode || editInFlight(state)", "if (!key || editInFlight(state)", NEW),
]
