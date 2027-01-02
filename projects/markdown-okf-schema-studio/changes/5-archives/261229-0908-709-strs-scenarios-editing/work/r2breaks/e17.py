BREAKS = [
 ("pre-inside", "src/page/features/insertPoints.ts", "place(block.closest?.(\"pre\") || block, endLine", "place(block, endLine", ["page/blockEditorInChromium.test.ts"]),
 ("placeholder-always", "src/page/features/blockSourceEditor.ts", "if (edit.insertAfterLine !== undefined) {\n      textarea.setAttribute(\"placeholder\"", "if (true) {\n      textarea.setAttribute(\"placeholder\"", ["page/blockEditorInChromium.test.ts"]),
 ("status-line", "src/page/features/blockEditor.ts", "? \"New block\"", "? \"Line \" + edit.line", ["page/blockEditorInChromium.test.ts"]),
 ("bars-rebuilt", "src/page/features/insertPoints.ts", "let point = reusablePoint(anchor, label, standalone, move, previousPoints);", "let point = undefined as HTMLElement | undefined;", ["page/contentPatchDeltaInChromium.test.ts"]),
]
