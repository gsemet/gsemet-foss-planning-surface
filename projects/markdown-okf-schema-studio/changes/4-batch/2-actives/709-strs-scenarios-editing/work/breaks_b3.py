BREAKS = [
 ("013 S5 always renders", "src/session/features/blockEdits.ts", "this.releaseActiveBlockEdit(preview, refreshes);", "this.releaseActiveBlockEdit(preview, true);", ["session/blockReq.requirements.test.ts"]),
 ("013 S7 no changed check", "src/session/features/blockEdits.ts", "if (!source || source.document.getText().slice(source.start, source.end) !== edit.lastSavedText) {", "if (!source) {", ["session/blockReq.requirements.test.ts"]),
 ("014 S4 no quote continuation", "src/page/modules/textEditing.ts", "if (quote.length > 0) return insertion(quote);", "", ["page/modules/textEditing.test.ts"]),
 ("014 S7 Tab modifiers", "src/page/features/blockSourceEditor.ts", """        event.key === "Tab"
        && !event.altKey && !event.metaKey && !event.ctrlKey""", """        event.key === "Tab"
        && !event.ctrlKey""", ["page/runtimeEditorScenarios.test.ts"]),
 ("015 S3 no native edit", "src/page/features/textControls.ts", "if (typeof document.execCommand === \"function\") {", "if (false) {", ["page/blockEditorInChromium.test.ts"]),
 ("014 S6 fence ignored", "src/page/modules/textEditing.ts", "if (fences % 2 === 1) {", "if (false) {", ["page/modules/textEditing.test.ts"]),
 ("015 S2 alt wraps", "src/page/features/textControls.ts", "if (!altGraph && (event.ctrlKey || event.altKey)) return false;", "if (!altGraph && event.ctrlKey) return false;", ["page/runtimeBlockEditor.test.ts"]),
]
