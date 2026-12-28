BREAKS=[
 ("pin", "src/page/features/blockSelectionView.ts", "const anchorBlock = range ? blocks[blockSelection.endIndex!] : move?.block;", "const anchorBlock = range ? blocks[blockSelection.startIndex!] : move?.block;", ["page/runtimeBlockSelection.test.ts"]),
 ("line0", "src/page/features/blockSelectionView.ts", "if (!Number.isSafeInteger(afterLine) || afterLine < 0) return;", "if (!Number.isSafeInteger(afterLine) || afterLine <= 0) return;", ["page/runtimeBlockSelection.test.ts"]),
 ("crlf", "src/core/mapping/insertion.ts", ".replace(/\\r\\n|\\n|\\r/gu, plan.lineEnding)", ".replace(/\\r\\n|\\n|\\r/gu, \"\\n\")", ["core/mapping/blockRange.test.ts"]),
]
