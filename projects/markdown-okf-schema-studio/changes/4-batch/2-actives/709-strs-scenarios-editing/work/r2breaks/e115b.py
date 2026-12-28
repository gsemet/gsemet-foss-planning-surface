R = ["page/runtimeEditorFlush.test.js"]
BREAKS = [
    ("115-s1 table cell editor has no menu", "src/page/features/tableCellEditor.ts", "edit.cellSlash = createSlashMenu(document, window, {", "if (Math.random() > 2) edit.cellSlash = createSlashMenu(document, window, {", R),
    ("115-s1 block editors have no menu", "src/page/features/blockSourceEditor.ts", "edit.slashMenu = createSlashMenu(document, window, {", "if (Math.random() > 2) edit.slashMenu = createSlashMenu(document, window, {", R),
]
