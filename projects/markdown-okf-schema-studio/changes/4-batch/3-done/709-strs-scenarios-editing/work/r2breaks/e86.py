PP = "src/page/modules/editPalettePopovers.ts"
T = "src/page/features/textControls.ts"
E = "src/page/modules/editActions.ts"
EP = "page/modules/editPalette.test.js"
BREAKS = [
  ("emoji click keeps the picker open", PP, "    if (!keepOpen) {\n      closePopover();\n      run(action, char);", "    if (!keepOpen) {\n      run(action, char);", [EP]),
  ("shift click closes the picker", PP, "        choose(entry.char, event.shiftKey === true);\n      });", "        choose(entry.char, false);\n      });", [EP]),
  ("grid label", PP, 'label.textContent = "Table size";\n', 'label.textContent = "Table";\n', [EP]),
  ("shortcut not stopped", T, "    event.preventDefault?.();\n    event.stopPropagation?.();\n    if (action.panel === \"link\") {", "    event.preventDefault?.();\n    if (action.panel === \"link\") {", ["page/runtimePaletteActions.test.js"]),
  ("bold renamed", "src/core/palette/paletteActions.ts", 'label: "Bold",', 'label: "Strong",', ["page/runtimeEditPalette.test.js"]),
  ("strikethrough renamed", "src/core/palette/paletteActions.ts", 'label: "Strikethrough",', 'label: "Strike",', ["page/runtimeEditPalette.test.js"]),
  ("alt accepted", E, "    if (event.altKey || event.getModifierState?.(\"AltGraph\") === true) return undefined;\n", "", ["page/modules/inlineCodeAction.test.js"]),
  ("shift accepted", E, "      if (event.shiftKey && !shortcut.anyShift) continue;\n", "", ["page/modules/inlineCodeAction.test.js"]),
  ("composition accepted", E, "    if (event.isComposing) return undefined;\n", "", ["page/modules/inlineCodeAction.test.js"]),
]
