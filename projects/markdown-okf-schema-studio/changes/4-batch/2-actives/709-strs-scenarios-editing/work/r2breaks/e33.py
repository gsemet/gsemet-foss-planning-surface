BREAKS=[
 ("no-wait-switch","src/session/previewManager.ts","      .then(() => this.edits.flushPageEdits(session))\n      .catch((error: unknown) => this.host.logger.error(\"Failed to flush the open editor before the switch.\"","      .then(() => { void this.edits.flushPageEdits(session); })\n      .catch((error: unknown) => this.host.logger.error(\"Failed to flush the open editor before the switch.\"",["session/blockReq.requirements.test.ts"]),
 ("no-settle","src/session/features/editWaits.ts","      preview.edits.flushWaiters.delete(flushId);\n    }\n    await this.settleHostEdits(preview);","      preview.edits.flushWaiters.delete(flushId);\n    }",["session/blockReq.requirements.test.ts"]),
 ("cell-sync","src/page/features/hostHandlers.ts",'  hostMessages.on("previewFlushEdit", (message) => {','  hostMessages.on("previewFlushEdit", (message) => {\n    return;',["page/runtimeEditorFlush.test.ts"]),
]
