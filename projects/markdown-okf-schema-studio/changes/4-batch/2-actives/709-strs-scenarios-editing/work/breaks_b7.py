S = "session/blockReq.requirements.test.ts"
EW = "src/session/features/editWaits.ts"
BE = "src/session/features/blockEdits.ts"
SC = "src/page/features/scrollCore.ts"
BREAKS = [
 ("033S4-ready", EW, "if (!preview.disposed && stage && preview.page.readyRequestId !== undefined) {", "if (stage) {", [S]),
 ("033S4-done", "src/page/features/blockEditor.ts", "...(state.flushingEditors ? { flush: true } : {}),", "flush: true,", ["page/runtimeEditorFlush.test.ts"]),
 ("033S8", BE, "if (message.flush === true) {", "if (message.flush === undefined) {", [S]),
 ("034S2-save", BE, "|| message.editId !== edit.editId\n      || message.documentId", "|| message.documentId", [S]),
 ("034S2-first", BE, "if (originalText !== message.originalText) {", "if (originalText === \"\") {", [S]),
 ("035S2-fallback", SC, "rect = fallback?.getBoundingClientRect?.();", "", ["page/runtimeEditPinScenarios.test.ts"]),
 ("035S2-add", "src/page/features/frontmatterEditor.ts", "      ...rt.scroll.frontmatterPinFields(edit.valueCell),\n", "", ["page/runtimeFrontmatterEditor.test.ts"]),
 ("035S3", SC, "|| !Number.isFinite(top) || Math.abs(top) > 100000) {", ") {", ["page/runtimeEditPinScenarios.test.ts"]),
 ("035S4", "src/session/features/scrollSync.ts", "if (renderedVersion < pin.minVersion) {", "if (renderedVersion < 0) {", [S]),
 ("035S7", "src/page/features/editorChrome.ts", "if (window.scrollY > 0) {", "if (window.scrollY >= 0) {", ["page/blockReq.requirements.test.ts"]),
]
