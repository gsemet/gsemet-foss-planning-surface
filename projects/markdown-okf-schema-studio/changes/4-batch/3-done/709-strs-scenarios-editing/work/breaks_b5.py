BREAKS = [
 ("016 S3 visual line ignored", "src/page/features/textControls.ts", "return !line || line[edge] !== false;", "return true;", ["page/runtimeBlockEditor.test.ts"]),
 ("016 S8 no resume on new page", "src/page/features/contentPatch.ts", "      rt.editMode.resumePendingBlockNavigation();\n      rt.blockMoves.resumeBlockMove();", "      rt.blockMoves.resumeBlockMove();", ["page/runtimeEditorScenarios.test.ts"]),
]
