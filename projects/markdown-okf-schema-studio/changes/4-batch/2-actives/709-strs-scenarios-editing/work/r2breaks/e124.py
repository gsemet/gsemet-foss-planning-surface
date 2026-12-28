P = "src/page/modules/editPalette.ts"
B = "src/page/modules/blockEditActions.ts"
S = "src/page/features/blockSourceEditor.ts"
U = ["page/modules/editPaletteTypePicker.test.js"]
R = ["page/runtimeEditPalette.test.js"]
BREAKS = [
    ("124-s1 first type lit at open", P, "if (action.popoverAtCaret) caretAction = action;", 'if (action.popoverAtCaret) { caretAction = action; caretOptions[0]?.setAttribute("data-active", "true"); }', U),
    ("124-s1 pick moves the caret", B, "selectionStart: move(ctx.selectionStart),", "selectionStart: 0,", U),
    ("124-s1 mouseup ignored", S, '["keyup", "mouseup", "select"]', '["keyup", "select"]', R),
    ("124-s1 keyup ignored", S, '["keyup", "mouseup", "select"]', '["mouseup", "select"]', R),
    ("124-s2 selection opens", P, "const collapsed = ctx.selectionStart === ctx.selectionEnd;", "const collapsed = ctx.selectionStart >= 0;", U),
    ("124-s2 stays open after leaving", P, "if (pickerFor >= 0) closePopover();", "", U),
    ("124-s2 title opens", B, "return ctx.selectionStart >= start && ctx.selectionStart <= end ?", "return ctx.selectionStart >= start ?", U),
    ("124-s2 never above", P, "above > barRect.bottom - barRect.top", "above > 100000", U),
]
