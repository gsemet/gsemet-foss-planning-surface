BREAKS=[
 ("table-final-break", "src/page/modules/markdownTable.ts", "      return lines.join(model.lineEnding) + (model.trailingLineEnding ? model.lineEnding : \"\");", "      return lines.join(model.lineEnding) + model.lineEnding;", ["page/modules/markdownTable.test.ts"]),
 ("table-final-break2", "src/page/modules/markdownTable.ts", "    }\n    return lines.join(model.lineEnding) + (model.trailingLineEnding ? model.lineEnding : \"\");", "    }\n    return lines.join(model.lineEnding) + model.lineEnding;", ["page/modules/markdownTable.test.ts"]),
 ("page-no-trailing", "src/page/features/blockEditor.ts", "(textarea.value) + (edit.trailingLineEnding || \"\");", "(textarea.value);", ["page/runtimeBlockEditorLineEndings.test.ts"]),
 ("lines-no-cr", "src/core/edits/textEdit.ts", "text.matchAll(/\\r\\n|\\n|\\r/gu)", "text.matchAll(/\\r\\n|\\n/gu)", ["core/edits/textEdit.test.ts", "session/blockReq.requirements.test.ts"]),
]
