M="src/page/features/blockMoves.ts"
E="src/page/features/blockEditor.ts"
T=["page/runtimeBlockMoves.test.ts"]
BREAKS=[
("properties", M, ['target.closest("[data-sphinx-preview-block-editor], [data-okf-properties]")) return;', 'const block = rt.insertPoints.blockOfTarget(target);\n        const owner'], ['target.closest("[data-sphinx-preview-block-editor]")) return;', 'const block = rt.insertPoints.blockOfTarget(target) ?? rt.blocks.selectableBlocks()[0];\n        const owner'], T),
("reading", M, ['!direction || !state.editMode || editInFlight(state)', 'if (!state.editMode || editInFlight(state) || state.activeFrontmatterEdit) return false;'], ['!direction || editInFlight(state)', 'if (editInFlight(state) || state.activeFrontmatterEdit) return false;'], T),
("open-editor", M, ['!direction || !state.editMode || editInFlight(state) ||', 'if (!state.editMode || editInFlight(state) || state.activeFrontmatterEdit) return false;'], ['!direction || !state.editMode ||', 'if (!state.editMode || state.activeFrontmatterEdit) return false;'], T),
("insertion", E, 'if (!direction) return false;\n    event.preventDefault?.();', 'if (!direction) return false;\n    if (state.activeBlockEdit?.insertAfterLine === undefined) event.preventDefault?.();', T),
("last-block", E, 'if (!target || !rt.blockMoves.moveNeighbour(target, direction)) return true;', 'if (!target) return true;', T),
]
