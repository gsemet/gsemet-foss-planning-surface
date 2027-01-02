M = "src/page/modules/slashMenu.ts"
P = "src/page/modules/editPalette.ts"
U = ["page/modules/slashMenu.test.js"]
R = ["page/runtimeEditorFlush.test.js"]
BREAKS = [
    ("118-s4 picker keeps the query", P, '// Popover, panel or dialog: remove the query, then do what the button does.\n    deps.applyTextEdit({ start, end, text: "", selectionStart: start, selectionEnd: start });', '// Popover, panel or dialog: remove the query, then do what the button does.', U),
    ("118-s5 escape keeps the menu", M, "swallow();\n        close();\n        return true;", "swallow();\n        return true;", R),
    ("118-s5 escape also reaches the editor", M, "swallow();\n        close();\n        return true;", "close();\n        return false;", R),
    ("118-s7 block editor forgets caret moves", "src/page/features/blockSourceEditor.ts", "edit.slashMenu?.sync();", "", R),
    ("118-s7 cell editor forgets caret moves", "src/page/features/tableCellEditor.ts", "edit.cellSlash?.sync();", "", R),
]
