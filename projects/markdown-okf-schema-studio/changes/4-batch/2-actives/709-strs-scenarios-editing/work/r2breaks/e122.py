M = "src/page/modules/pasteUrl.ts"
C = "src/page/features/tableCellEditor.ts"
B = "src/page/features/blockSourceEditor.ts"
U = ["page/modules/pasteUrl.test.js"]
BREAKS = [
    ("122-s1 no autosave", B, '''textControls.applyTextEdit(textarea, urlEdit, () => {
          resizeTextarea();
          blockEditor.autosaveBlockEdit();''', '''textControls.applyTextEdit(textarea, urlEdit, () => {
          resizeTextarea();''', ["page/blockEditorInChromium.test.js"]),
    ("122-s1 not a native edit", B, "textControls.applyTextEdit(textarea, urlEdit, () => {", "textarea.value = textarea.value.slice(0, urlEdit.start) + urlEdit.text + textarea.value.slice(urlEdit.end); textarea.setSelectionRange(urlEdit.selectionStart, urlEdit.selectionEnd); (() => {})(() => {", ["page/blockEditorInChromium.test.js"]),
    ("122-s3 cell takes the paste", C, '''      if (!grid || edit.finishing) return;''', '''      if (!grid || edit.finishing) { event.preventDefault(); return; }''', ["page/runtimePaletteActions.test.js"]),
    ("122-s3 cmd shift v ignored", M, "(event.metaKey || event.ctrlKey)", "event.ctrlKey", U),
    ("122-s3 mark never cleared", M, '''        plainNext = false;
      }''', '''      }''', U),
    ("122-s3 modifier clears", M, '["Shift", "Meta", "Control", "Alt"]', '["Alt"]', U),
    ("122-s3 closing bracket allowed", M, "/[\\n[\\]]/u.test(selected)", "/[\\n[]/u.test(selected)", U),
    ("122-s3 opening bracket allowed", M, "/[\\n[\\]]/u.test(selected)", "/[\\n\\]]/u.test(selected)", U),
    ("122-s3 2047 limit", M, "MAX_URL_LENGTH = 2048", "MAX_URL_LENGTH = 2047", U),
]
