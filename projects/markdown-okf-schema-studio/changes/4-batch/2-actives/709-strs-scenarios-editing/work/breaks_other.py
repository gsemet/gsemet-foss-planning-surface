PA = "src/core/palette/paletteActions.ts"
IN = "src/page/modules/inlineEditActions.ts"
BREAKS = [
 ("122S4 mailto image", "src/page/modules/pasteUrl.ts", '  if (!/^https?:/iu.test(url)) return false;\n', '', ["page/modules/pasteUrl.test"]),
 ("123S2 indentation", IN, 'return indent + open + line.slice(indent.length).trimEnd() + COMMENT_CLOSE;', 'return open + line.trim() + COMMENT_CLOSE + indent.slice(indent.length);', ["page/modules/commentToggle.test"]),
 ("123S4 cell scope", PA, '    scopes: ["block"],\n    shortcutOnly: true,', '    scopes: ["block", "cell"],\n    shortcutOnly: true,', ["page/runtimeBlockEditor.test"]),
 ("123S4 alt", "src/page/modules/editActions.ts", 'if (event.altKey || event.getModifierState?.("AltGraph") === true) return undefined;', '', ["page/runtimeBlockEditor.test"]),
 ("123S4 closing mark line", IN, 'commentLine.test(line) || !line.includes("-->")', 'commentLine.test(line) || line.length >= 0', ["page/modules/commentToggle.test"]),
 ("125S2 typing closes", "src/page/features/blockSourceEditor.ts", '      palette.closePopover();\n      edit.closeLinkPanel?.(false);\n      edit.closeFigurePanel?.(false);\n      edit.closeCodeBlockPanel?.(false);\n      palette.updateAvailability();', '      palette.closePopover();\n      edit.closeFigurePanel?.(false);\n      edit.closeCodeBlockPanel?.(false);\n      palette.updateAvailability();', ["page/runtimePaletteActions.test"]),
 ("125S2 cancel", "src/page/modules/directivePanel.ts", '  cancelButton.addEventListener("click", click(cancel));\n', '', ["page/runtimePaletteActions.test"]),
 ("131S4 vegaLite in myst", PA, '    group: "full",\n    modes: ["full"],\n    scopes: ["block"],\n  },\n  // @implements_req SwRS-MDOKFSTUDIO-EDIT-131\n  vega: {', '    group: "full",\n    modes: ["myst"],\n    scopes: ["block"],\n  },\n  // @implements_req SwRS-MDOKFSTUDIO-EDIT-131\n  vega: {', ["page/modules/slashMenu.test"]),
 ("129S2 italic between spaces", IN, '  const marker = "*".repeat(width);\n', '  const marker = "*".repeat(width);\n  if (width === 1 && selectionStart === selectionEnd && value.charAt(selectionStart - 1) === " " && value.charAt(selectionStart) === " ") return undefined;\n', ["page/modules/inlineMarkerRefusals.test"]),
 ("129S8 whole run", IN, '    while (value.charAt(contentStart) === "*") contentStart += 1;\n    while (value.charAt(contentEnd - 1) === "*") contentEnd -= 1;\n', '', ["page/modules/inlineMarkerRefusals.test"]),
 ("129S8 role refusal", IN, 'if (selected.includes("`") || selected.includes("\\n")) return undefined;\n  const open = "{" + role + "}`";', 'const open = "{" + role + "}`";', ["page/modules/inlineMarkerRefusals.test"]),
 ("129S6 removes role", IN, '  return wrapRole(ctx, "kbd");\n', '  if (ctx.value.slice(0, ctx.selectionStart).endsWith("{kbd}`")) {\n    const text = ctx.value.slice(ctx.selectionStart, ctx.selectionEnd);\n    return { start: ctx.selectionStart - 6, end: ctx.selectionEnd + 1, text, selectionStart: ctx.selectionStart - 6, selectionEnd: ctx.selectionEnd - 6 };\n  }\n  return wrapRole(ctx, "kbd");\n', ["page/modules/inlineMarkerRefusals.test"]),
]
