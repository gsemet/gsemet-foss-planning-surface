F = "src/page/features/blockSelectionView.ts"
T = ["page/runtimeBlockSelection.test.ts", "page/runtimeBlockSelectionScenarios.test.ts"]
BREAKS = [
    ("ranges", F, "window.getSelection?.()?.removeAllRanges?.();", "", T),
    ("link", F, '|| target.closest("a")\n', "\n", T),
    ("props", F, '|| target.closest("[data-okf-properties], [data-sphinx-preview-block-editor], .sphinx-preview-insert-point")) return;', ") return;", T),
    ("nonblock", F, "if (!rt.insertPoints.blockOfTarget(target)) return;\n        event.preventDefault", "event.preventDefault", T),
    ("pre", F, '.map((block) => block.closest?.("pre") || block);', ".map((block) => block);", T),
    ("menu", F, '&& !target.closest(".sphinx-preview-insert-point")) return;', '&& !target.closest(".sphinx-preview-insert-point")) { /* */ }', T),
    ("chord", F, "if (!state.editMode || event.isComposing || !event.shiftKey || event.altKey || event.ctrlKey || event.metaKey) return;\n        if (event.key", "if (!state.editMode || event.isComposing || !event.shiftKey) return;\n        if (event.key", T),
    ("ring", "src/core/preview/styles/editModeStyles.ts", "outline: 2px solid var(--studio-focusBorder, Highlight);\n  outline-offset: 3px;\n}", "outline: 1px solid var(--studio-focusBorder, Highlight);\n  outline-offset: 3px;\n}", T),
]
