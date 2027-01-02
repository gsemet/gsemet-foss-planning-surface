CB = "src/page/features/checkboxes.ts"
BS = "src/page/features/blockSelectionView.ts"
TC = "src/page/features/tableCellEditor.ts"
SEL = ["page/runtimeBlockSelectionScenarios.test.ts"]
BREAKS = [
    ("001#S6 patch with no toggle", CB, "clearPending: () => pendingToggles.clear(),", "clearPending: () => { if (!pendingToggles.size) throw new Error(\"nothing pending\"); pendingToggles.clear(); },", ["page/runtimeContentPatch.test.ts"]),
    ("004#S2 a run collapses on the free end", BS, "for (let next = free + delta;", "for (let next = blockSelection.startIndex! + delta;", ["page/runtimeBlockSelection.test.ts"]),
    ("004#S4 cell Escape selects no block", TC, "        cancelTableCellEdit(edit);\n      } else if (event.key === \"Enter\") {", "        cancelTableCellEdit(edit);\n        rt.selection.selectBlocksNow(undefined, 0, false);\n      } else if (event.key === \"Enter\") {", SEL),
    ("004#S4 cell Ctrl+Enter selects no block", TC, "        blockEditor.saveBlockEdit();\n      }\n    });", "        blockEditor.saveBlockEdit();\n        rt.selection.selectBlocksNow(undefined, 0, false);\n      }\n    });", SEL),
    ("004#S2 open editor deletes nothing", BS, "        const keyed = plainKeyTarget(event);\n        if (!keyed || (!blockSelection.isActive() && !rt.blankLines.selected())) return;\n", "        if (state.activeBlockEdit) { postDelete(syncSelectionModel(), 0, { line: 1, endLine: 1 }); return; }\n        const keyed = plainKeyTarget(event);\n        if (!keyed || (!blockSelection.isActive() && !rt.blankLines.selected())) return;\n", ["page/runtimeBlockDelete.test.ts"]),
]
