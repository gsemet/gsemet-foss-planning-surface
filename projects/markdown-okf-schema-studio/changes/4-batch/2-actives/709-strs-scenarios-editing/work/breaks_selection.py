VIEW = "src/page/features/blockSelectionView.ts"
NEW = ["page/runtimeBlockSelectionScenarios.test.ts"]
OLD = ["page/runtimeBlockSelection.test.ts"]
BREAKS = [
    ("025 S2 count check", VIEW, "anchor && anchor.count === blocks.length && ", "anchor && ", NEW),
    ("025 S3 focus", VIEW, "    block.focus?.({ preventScroll: true });\n  }\n\n  // Shift+click", "  }\n\n  // Shift+click", NEW),
    ("025 S5 escape", VIEW, 'if (ownsKeys(event.target, "[data-sphinx-preview-block-editor], [data-okf-frontmatter-editor]", false)) return;\n', "", NEW),
    ("025 S7 fields", VIEW, '        const target = event.target;\n        if (ownsKeys(target, "[data-sphinx-preview-block-editor], [data-okf-properties], [data-okf-frontmatter-editor]", true)) return;\n        const blank = blockSelection.isActive()', '        const target = event.target;\n        const blank = blockSelection.isActive()', NEW),
    ("004 S4 modifiers", VIEW, "event.isComposing || event.shiftKey || event.altKey || event.ctrlKey || event.metaKey) return undefined;", "event.isComposing) return undefined;", NEW),
    ("004 S4 controls", VIEW, '    if (!toggle && ownsKeys(target, "[data-sphinx-preview-block-editor], [data-okf-properties], [data-okf-frontmatter-editor]", true)) return undefined;\n', "", NEW),
    ("028 S5 reading mode", VIEW, "if (!key || !state.editMode || editInFlight(state)", "if (!key || editInFlight(state)", NEW),
    ("028 S5 fields", VIEW, '        if (ownsKeys(target, "[data-sphinx-preview-block-editor], [data-okf-properties], [data-okf-frontmatter-editor]", true)) return;\n        const blocks = syncSelectionModel();\n        const range', '        const blocks = syncSelectionModel();\n        const range', NEW),
    ("028 S6 timeout", VIEW, "blocksFlight = undefined; }, 5000)", "blocksFlight = undefined; }, 50000)", NEW),
    ("028 S3 notice", VIEW, "announceSelection(selectionElements.length), 4000)", "announceSelection(selectionElements.length), 40000)", OLD),
    ("027 S6 flight kept", "src/page/features/blockMoves.ts", "    blockMoveInFlight = undefined;\n", "", OLD),
    ("026 S5 properties selectable", "src/page/features/mappedBlocks.ts", 'return block.getAttribute("data-okf-properties") === null && block', "return block", OLD),
]
