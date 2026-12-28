V = "src/page/features/blockSelectionView.ts"
BREAKS = [
  ("delete-selects-first", V, "anchor: undefined, targetIndex: startIndex, count: blocks.length, quiet: true", "anchor: undefined, targetIndex: 0, count: blocks.length, quiet: true", ["page/runtimeBlockDelete.test.ts"]),
  ("delete-below-top", V, "if (!blockSelection.isActive() || structural.isBelowTopLevel()) return false;", "if (!blockSelection.isActive()) return false;", ["page/runtimeBlockDelete.test.ts"]),
]
