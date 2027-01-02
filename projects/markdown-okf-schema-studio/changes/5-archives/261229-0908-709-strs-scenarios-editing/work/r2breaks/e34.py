BREAKS=[
 ("clear-text","src/page/features/blockSourceEditor.ts","      edit.status.textContent = message.error;\n      edit.hintReplaced","      edit.status.textContent = message.error;\n      if (edit.textarea) edit.textarea.value = \"\";\n      if (edit.tableInput) edit.tableInput.value = \"\";\n      edit.hintReplaced",["page/runtimeSaveEnds.test.ts"]),
 ("outside-write","src/session/features/blockEdits.ts","    this.releaseHostEditKeepingEditor(preview);\n    this.manager.edits.deferWhileEditing(preview, \"render\"","    void this.manager.host.documents.applyEdits(preview.document as never, []);\n    this.releaseHostEditKeepingEditor(preview);\n    this.manager.edits.deferWhileEditing(preview, \"render\"",["session/detachedSave.test.ts"]),
]
