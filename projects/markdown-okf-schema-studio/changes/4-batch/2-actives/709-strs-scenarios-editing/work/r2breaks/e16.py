BREAKS = [
 ("up-caret-start", "src/page/features/textControls.ts", "return { step: -1, caretPosition: \"end\" };\n    }\n    if (event.key === \"ArrowRight\"", "return { step: -1, caretPosition: \"end\" };\n    }\n    if (event.key === \"ArrowUp\" && position === 0) return { step: -1, caretPosition: \"start\" };\n    if (event.key === \"ArrowRight\"", ["page/runtimeEditorScenarios.test.ts"]),
 ("no-block-id", "src/page/features/blockEditor.ts", "blockId: target.getAttribute(\"data-sphinx-preview-block\") || undefined,", "blockId: undefined,", ["page/runtimeEditorScenarios.test.ts"]),
 ("wrap-around", "src/page/features/blockEditor.ts", "const target = adjacentMappedBlock(edit, navigation.step);\n", "const target = adjacentMappedBlock(edit, navigation.step) ?? rt.blocks.topLevelMappedBlocks()[0];\n", ["page/runtimeEditorScenarios.test.ts", "page/fmtableReqFrontmatter.requirements.test.ts"]),
]
