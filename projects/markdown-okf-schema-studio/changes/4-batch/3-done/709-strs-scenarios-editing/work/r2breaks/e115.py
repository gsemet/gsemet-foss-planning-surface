M = "src/page/modules/slashMenu.ts"
U = ["page/modules/slashMenu.test.js"]
R = ["page/runtimeEditorFlush.test.js"]
BREAKS = [
    ("115-s1 no start of line", M, "!isSpace(value.charAt(index - 1))", 'value.charAt(index - 1) !== " "', U),
    ("115-s1 table cell editor has no menu", "src/page/features/tableCellEditor.ts", "edit.cellSlash = createSlashMenu(document, window, {", "edit.cellSlash = undefined && createSlashMenu(document, window, {", R),
    ("115-s1 block editors have no menu", "src/page/features/blockSourceEditor.ts", "edit.slashMenu = createSlashMenu(document, window, {", "edit.slashMenu = undefined && createSlashMenu(document, window, {", R),
    ("115-s2 any character before", M, "if (index > 0 && !isSpace(value.charAt(index - 1))) return false;", "", U),
    ("115-s3 selection", M, "if (control.selectionStart !== control.selectionEnd) return;", "", U),
    ("115-s3 any input type", M, 'if (event.inputType !== undefined && event.inputType !== "insertText") return;', "", U),
    ("115-s4 fence", M, "if (fences % 2 === 1) return false;", "", U),
    ("115-s4 info string", M, "if (/^\\s*(```|~~~)/u.test(value.slice(lineStart, index))) return false;", "", U),
    ("115-s4 code span", M, "return !inCodeSpan(value, index);", "return true;", U),
    ("115-s5 composition keeps the menu", M, "if (event.isComposing) {\n        close();\n        return;", "if (event.isComposing) {\n        return;", U),
    ("115-s6 space keeps the menu", M, "if (/[\\s/]/u.test(typed)", "if (/[/]/u.test(typed)", U),
    ("115-s6 slash keeps the menu", M, "if (/[\\s/]/u.test(typed)", "if (/[\\s]/u.test(typed)", U),
]
