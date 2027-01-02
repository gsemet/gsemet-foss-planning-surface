BREAKS=[
 ("73 bubble above", "src/core/preview/styles/pageChromeStyles.ts", "inset-block-start: calc(100% + 8px);\n  inset-inline-start: 50%;", "inset-block-end: calc(100% + 8px);\n  inset-inline-start: 50%;", ["core/preview/previewStyles.test.ts"]),
 ("74 no slash toc", "src/page/modules/blockEditActions.ts", "const marker = \"[TOC]\";", "const marker = \"[toc]\";", ["page/modules/slashMenu.test.ts","page/runtimePaletteActions.test.ts"]),
 ("75 drag with editor", "src/page/features/fileDrop.ts", "&& !editInFlight(state) && !state.activeFrontmatterEdit", "", ["page/runtimeFileDrop.test.ts"]),
 ("75 scan all", "src/session/features/sourceEdits.ts", "bytes.subarray(0, MAX_HEADING_SCAN_BYTES)", "bytes", ["session/dropFiles.requirements.test.ts"]),
 ("75 next to include", "src/session/features/sourceEdits.ts", "const nextToInclude = checkBlocksPaste(document.getText(), message.insertAfterLine);", "const nextToInclude = undefined as ReturnType<typeof checkBlocksPaste>;", ["session/dropFiles.requirements.test.ts"]),
 ("75 no escape", "src/core/mapping/dropReferences.ts", r"return text.replace(/[\\[\]]/gu, \"\\$&\");", r"return text.replace(/[\[\]]/gu, \"\\$&\");", ["core/mapping/dropReferences.test.ts"]),
]
