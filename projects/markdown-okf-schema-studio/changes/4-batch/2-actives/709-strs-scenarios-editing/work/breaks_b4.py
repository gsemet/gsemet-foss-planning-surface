BREAKS = [
 ("013 S5 render forced on completion", "src/session/features/blockEdits.ts", "this.releaseActiveBlockEdit(preview, refreshes);", "this.releaseActiveBlockEdit(preview, refreshes); if (!refreshes && preview.document) void this.manager.rendering.refreshPreviewDocument(preview, preview.document, { immediate: true });", ["session/blockReq.requirements.test.ts"]),
 ("013 S7 no changed check", "src/session/features/blockEdits.ts", "if (!source || source.document.getText().slice(source.start, source.end) !== edit.lastSavedText) {", "if (!source) {", ["session/blockReq.requirements.test.ts"]),
]
