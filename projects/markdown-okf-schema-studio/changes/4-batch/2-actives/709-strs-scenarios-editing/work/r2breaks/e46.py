T=["page/runtimeBlockEditorLineEndings.test.ts"]
BREAKS=[
 ("raw-endings", "src/page/features/blockEditor.ts", 'return typeof edit.originalText === "string" ? matchLineEndings(text, edit.originalText) : text;', 'return text;', T),
 ("done-while-typing", "src/page/features/blockSourceEditor.ts", "if (edit.finishing) {\n        blockEditor.closeBlockEdit(false);", "if (edit) {\n        blockEditor.closeBlockEdit(false);", T),
 ("done-no-resume", "src/page/features/blockSourceEditor.ts", "blockEditor.closeBlockEdit(false);\n        rt.editMode.resumePendingBlockNavigation();\n      }\n      return;", "blockEditor.closeBlockEdit(false);\n      }\n      return;", T),
]
