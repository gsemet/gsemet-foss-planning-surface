BREAKS = [
  ("no-above", "src/page/features/blockSelectionView.ts",
   "const next = inRun.find(({ run }) => run.line === deleted.line) ?? inRun.find(({ run }) => run.line === deleted.line - 1);",
   "const next = inRun.find(({ run }) => run.line === deleted.line);", ["page/runtimeBlankLines.test.ts"]),
  ("no-same-place-in-list", "src/page/features/blockSelectionView.ts",
   "if (next) selectBlank(next.block, false);", "if (next && deleted.itemLine === undefined) selectBlank(next.block, false);",
   ["page/runtimeBlankLines.test.ts"]),
]
