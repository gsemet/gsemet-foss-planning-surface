T = ["page/runtimeBlockMoves.test.ts", "page/runtimeBlockDelete.test.ts"]
BREAKS = [
 ("never-disabled", "src/page/features/blockMoves.ts", "if (!neighbour || rt.blocks.isIncludedBlock(move.block) || rt.blocks.isIncludedBlock(neighbour)) {", "if (rt.blocks.isIncludedBlock(move.block)) {", T),
 ("field-guard", "src/page/features/blockMoves.ts", "if (!state.editMode || editInFlight(state) || state.activeFrontmatterEdit) return false;\n    const own", "if (!state.editMode || editInFlight(state)) return false;\n    const own", T),
 ("status-60s", "src/page/features/blockMoves.ts", "moveStatusTimer = window.setTimeout(() => status.remove(), 6000);", "moveStatusTimer = window.setTimeout(() => status.remove(), 60000);", T),
 ("flight-50s", "src/page/features/blockMoves.ts", "setPendingMoveSelection(undefined);\n      }, 5000),", "setPendingMoveSelection(undefined);\n      }, 50000),", T),
 ("owner-kept", "src/page/features/blockSelectionView.ts", "else root?.removeAttribute?.(\"data-sphinx-preview-actions-owner\");", "else void 0;", T),
]
