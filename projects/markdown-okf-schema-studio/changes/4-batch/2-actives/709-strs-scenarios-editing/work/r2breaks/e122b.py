B = "src/page/features/blockSourceEditor.ts"
BREAKS = [
    ("122-s1 not a native edit", B, '''textControls.applyTextEdit(textarea, urlEdit, () => {
          resizeTextarea();
          blockEditor.autosaveBlockEdit();
        });''', '''textarea.value = textarea.value.slice(0, urlEdit.start) + urlEdit.text + textarea.value.slice(urlEdit.end);
        textarea.setSelectionRange(urlEdit.selectionStart, urlEdit.selectionEnd);
        blockEditor.autosaveBlockEdit();''', ["page/blockEditorInChromium.test.js"]),
]
