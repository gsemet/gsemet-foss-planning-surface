BREAKS = [
  ("range-takes-blank-lines", "src/page/features/blockSelectionView.ts",
   'selectionElements.forEach((element) => element.setAttribute("data-sphinx-preview-block-selected", "true"));',
   'selectionElements.forEach((element) => element.setAttribute("data-sphinx-preview-block-selected", "true"));\n    if (selectionElements.length > 1) rt.blankLines.blocks().forEach((block) => block.setAttribute("data-sphinx-preview-block-selected", "true"));',
   ["page/runtimeBlankLines.test.ts"]),
]
