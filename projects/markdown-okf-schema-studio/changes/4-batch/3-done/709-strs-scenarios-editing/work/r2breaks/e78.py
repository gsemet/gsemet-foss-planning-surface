B = "src/page/features/blockSourceEditor.ts"
E = "src/page/modules/editPalettePopovers.ts"
F = "src/page/modules/figurePanel.ts"
C = "src/page/features/editorChrome.ts"
P = "page/runtimeEditPalette.test.js"
A = "page/runtimePaletteActions.test.js"
BREAKS = [
  ("emoji buttons ignore keys", E, 'for (const item of items) item.button.addEventListener("keydown", keysOf(item.button));', 'void keysOf;', [P]),
  ("figure Cancel writes", F, '    event.stopPropagation?.();\n    leave();\n  });\n  browse', '    event.stopPropagation?.();\n    submit();\n  });\n  browse', [A]),
  ("figure close keeps focus away", C, '      edit.closeFigurePanel = undefined;\n      panel.destroy();\n      if (restore) {', '      edit.closeFigurePanel = undefined;\n      panel.destroy();\n      if (!restore) {', [A]),
  ("popover Escape also saves", B, '    textarea.addEventListener("mousedown", () => {\n      palette.closePopover();', '    textarea.addEventListener("keydown", (event) => { if (event.key === "Escape") rt.blockEditor.saveBlockEdit(); });\n    textarea.addEventListener("mousedown", () => {\n      palette.closePopover();', [P]),
  ("a press in the text box closes the editor", B, '      edit.closeFigurePanel?.(false);\n      edit.closeCodeBlockPanel?.(false);\n    });', '      edit.closeFigurePanel?.(false);\n      edit.closeCodeBlockPanel?.(false);\n      rt.blockEditor.cancelBlockEdit();\n    });', [P]),
]
