BREAKS=[
 ("table-serialize-adds-break", "src/page/modules/markdownTable.ts", "    });\n    return lines.join(model.lineEnding) + (model.trailingLineEnding ? model.lineEnding : \"\");", "    });\n    return lines.join(model.lineEnding) + model.lineEnding;", ["page/modules/markdownTable.test.ts"]),
 ("page-no-trailing", "src/page/features/blockEditor.ts", "(textarea.value) + (edit.trailingLineEnding || \"\");", "(textarea.value);", ["page/runtimeBlockEditorLineEndings.test.ts"]),
]
