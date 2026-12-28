T = ["page/runtimeEmptyDocument.test.ts", "page/runtimeBlockMoves.test.ts"]
BREAKS = [
 ("start-class", "src/page/features/insertPoints.ts", "+ (standalone ? \" sphinx-preview-insert-point--start\" : \"\")", "+ \"\"", T),
 ("props-ignored", "src/page/features/insertPoints.ts", "if (properties) {\n        place(properties, 0, \"Start writing\"", "if (false) {\n        place(properties!, 0, \"Start writing\"", T),
 ("pending-offered", "src/page/features/mappedBlocks.ts", "return status === \"success\" || status === \"recovery\";", "return status !== \"error\";", T),
 ("no-first-class", "src/page/features/blockEditor.ts", "element.className += \" sphinx-preview-block-editor--first\";", "element.className += \"\";", T),
 ("first-below-props", "src/page/features/blockEditor.ts", "if (!selectedCell && !rt.blocks.propertiesSection()", "if (!selectedCell", T),
 ("no-focus", "src/page/features/blockSourceEditor.ts", "textControls.focusTextControlAtLastContent(textarea, edit.initialCaretPosition);", "void 0;", T),
 ("no-ctrl-enter", "src/page/features/blockSourceEditor.ts", "(event.metaKey || event.ctrlKey)) {\n        event.preventDefault?.();", "event.metaKey) {\n        event.preventDefault?.();", T),
]
