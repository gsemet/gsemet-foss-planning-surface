CB = "src/page/features/checkboxes.ts"
BS = "src/page/features/blockSelectionView.ts"
PC = ["page/runtimePageControls.test.ts"]
SEL = ["page/runtimeBlockSelection.test.ts", "page/runtimeBlockSelectionScenarios.test.ts", "page/runtimeBlankLines.test.ts", "page/runtimeBlockDelete.test.ts"]
BREAKS = [
    ("001#S4 double click", CB, "if (!valid || busy) {", "if (!valid) {", PC),
    ("001#S4 invalid attributes", CB, "line >= 1 && Number.isSafeInteger(column) && column >= 0", "line >= 0 && Number.isSafeInteger(column) && column >= -1 || line === 50", PC),
    ("001#S5 second refusal replaces the note", CB, "      previous.note.remove();\n", "", PC),
    ("001#S6 patch with no toggle", CB, "clearPending: () => pendingToggles.clear(),", "clearPending: () => { pendingToggles.clear(); document.querySelectorAll(CHECKBOX_SELECTOR).forEach((box) => box.setAttribute(\"aria-busy\", \"true\")); },", ["page/runtimeContentPatch.test.ts"]),
    ("004#S2 Up on the first block stays", BS, "      target = free;\n", "      target = delta < 0 && free === 0 ? blocks.length - 1 : free;\n", SEL),
    ("004#S2 a run collapses on the free end", BS, "      target = free;\n", "      target = blockSelection.startIndex!;\n", SEL),
    ("004#S2 included neighbour skipped", BS, "        if (!rt.blocks.isIncludedBlock(blocks[next])) {\n          target = next;", "        if (true) {\n          target = next;", SEL),
    ("004#S2 Enter opens the free end", BS, "const free = blockSelection.startIndex === blockSelection.anchorIndex ? blockSelection.endIndex : blockSelection.startIndex;\n        const block = blocks[free!];\n        if (!block) return;\n        event.preventDefault", "const free = blockSelection.startIndex;\n        const block = blocks[free!];\n        if (!block) return;\n        event.preventDefault", SEL),
    ("004#S2 Delete without a selection", BS, "        const keyed = plainKeyTarget(event);\n        if (!keyed || (!blockSelection.isActive() && !rt.blankLines.selected())) return;\n", "        const under = event.target instanceof Element ? event.target.closest<HTMLElement>(\"[data-sphinx-source-line]\") : null;\n        if (under && !blockSelection.isActive()) { requestDeleteBlock(under); return; }\n        const keyed = plainKeyTarget(event);\n        if (!keyed || (!blockSelection.isActive() && !rt.blankLines.selected())) return;\n", ["page/runtimeBlockDelete.test.ts"]),
    ("004#S3 the block gets the focus", BS, "    block.focus?.({ preventScroll: true });\n  }\n\n  // Shift+click", "  }\n\n  // Shift+click", SEL),
    ("004#S4 cell editor selects nothing", BS, "edit && !edit.selectedCell && edit.insertAfterLine", "edit && edit.insertAfterLine", SEL),
    ("004#S1 changed block count", BS, "    if (count !== pending.count) return;\n", "", SEL),
    ("004#S5 blank-line blocks are stops", BS, "if (!skipBlank || !all[index].blank) return all[index];", "if (!all[index].blank) return all[index];", SEL),
]
