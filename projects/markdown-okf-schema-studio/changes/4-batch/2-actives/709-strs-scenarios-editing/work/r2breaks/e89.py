C = "src/page/features/editorChrome.ts"
P = "src/page/modules/linkPanel.ts"
L = "src/page/modules/linkEditActions.ts"
T = ["page/runtimeLinkPanel.test.js"]
BREAKS = [
  ("http is not an address", L, "(?:https?:\\/\\/|mailto:", "(?:https:\\/\\/|mailto:", ["page/modules/editActions.test.js"]),
  ("panel appended last", C, "else edit.element.insertBefore(panel.element, control);\n    const shift = inCell ? 0 : keepTextInPlace(edit, textTopBefore);\n    edit.linkPanelShift = shift;\n    if (shift > 0) edit.paletteShift = (edit.paletteShift ?? 0) + shift;\n    rt.scroll.applyAnchor();\n    panel.focusFirst();", "else edit.element.appendChild(panel.element);\n    const shift = inCell ? 0 : keepTextInPlace(edit, textTopBefore);\n    edit.linkPanelShift = shift;\n    if (shift > 0) edit.paletteShift = (edit.paletteShift ?? 0) + shift;\n    rt.scroll.applyAnchor();\n    panel.focusFirst();", T),
  ("both filled focus URL", P, 'urlInput.value === "" ? urlInput : textInput;', 'urlInput;', T),
  ("second press does not focus", C, "!palette) return;\n    if (edit.linkPanel) {\n      edit.linkPanel.focusFirst();", "!palette) return;\n    if (edit.linkPanel) {\n      void 0;", T),
  ("changed text still written", C, "          closePanel(false);\n          return;\n        }\n        closePanel();\n        rt.textControls.applyTextEdit(control, editActions.linkEdit(", "        }\n        closePanel();\n        rt.textControls.applyTextEdit(control, editActions.linkEdit(", T),
  ("inner shift tab wrapped", P, "if (!wrap) return;", "if (!wrap && !event.shiftKey) return;", T),
  ("Cmd+K not taken", P, "(event.metaKey || event.ctrlKey)", "event.ctrlKey", T),
  ("Ctrl+Shift+K taken", P, "&& !event.altKey && !event.shiftKey", "&& !event.altKey", T),
]
