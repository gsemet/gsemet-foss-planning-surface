F = "src/page/features/blockSelectionView.ts"
M = "src/page/features/blockMoves.ts"
T = ["page/runtimeBlockSelection.test.ts", "page/runtimeBlockSelectionScenarios.test.ts"]
BREAKS = [
    ("count", F, "if (count !== pending.count) return;\n    selectBlocksNow", "selectBlocksNow", T),
    ("closeKeep", "src/page/features/blockEditor.ts", "if (!state.applyingContentPatch) state.pendingBlockSelection = undefined;", "", T),
    ("closeKeep2", "src/page/features/detachedSave.ts", "state.pendingBlockSelection = undefined;", "", T),
    ("nosave", F, "if (edit.finishing || rt.blockEditor.postBlockEditSave(true)) {", "if (edit.finishing) {", T),
    ("up", M, 'const step = direction === "up" ? -1 : 1;', "const step = 1;", T),
    ("mark", M, 'rt.insertPoints.points().forEach((point) => point.removeAttribute("data-sphinx-move-pending"));', "", T),
    ("owns", M, "return !block || blockSelection.indices().some((index) => blocks[index] === block);", "return true;", T),
    ("crlf", "src/core/mapping/blockMove.ts", "eol: match[0] });", 'eol: "\\n" });', ["core/mapping/blockMove.test.ts"]),
]
