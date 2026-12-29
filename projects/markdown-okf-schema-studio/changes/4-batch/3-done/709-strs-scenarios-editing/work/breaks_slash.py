M = "page/modules/slashMenu.test"
F = "page/runtimeEditorFlush.test"
S = "src/page/modules/slashMenu.ts"
P = "src/page/modules/editPalette.ts"
R = "src/core/palette/paletteActions.ts"
BREAKS = [
    ("115S2 whitespace", S, "    if (index > 0 && !isSpace(value.charAt(index - 1))) return false;\n", "", [M]),
    ("115S3 selection", S, "      if (control.selectionStart !== control.selectionEnd) return;\n", "", [M]),
    ("115S3 input type", S, '      if (event.inputType !== undefined && event.inputType !== "insertText") return;\n', "", [M]),
    ("116S2 headings", S, "heading.textContent = GROUP_LABELS[entry.group] ?? entry.group;", "heading.textContent = entry.group;", [M]),
    ("116S3 variant arg", P, "        ...(entry.arg === undefined ? {} : { arg: entry.arg }),\n      });\n      if (!edit) {", "      });\n      if (!edit) {", [M]),
    ("116S3/117S3 preferred group", "src/page/features/blockSourceEditor.ts", 'preferGroup: () => (state.paletteMode === "myst" ? "myst" : state.paletteMode === "full" ? "full" : undefined),', "preferGroup: () => undefined,", [F]),
    ("116S6 disabled row", S, 'none.setAttribute("aria-disabled", "true");', 'none.setAttribute("aria-disabled", "false");', [M]),
    ("116S8 inline code label", R, 'label: "Inline code",', 'label: "Inline span",', ["page/modules/inlineCodeAction.test"]),
    ("117S4 highlight reset", S, "    setActive(0, false);\n", "    setActive(active, false);\n", [M]),
    ("118S6 widen", S, "    if (typed !== query) {", "    if (typed.length > query.length) {", [M]),
    ("118S7 editor finishes", "src/page/features/blockEditor.ts", "    edit.slashMenu?.destroy();\n", "", [F]),
    ("118S7 blur text", "src/page/features/blockSourceEditor.ts", 'textarea.addEventListener("blur", () => edit.slashMenu?.close());', 'textarea.addEventListener("blur", () => { textarea.value = ""; edit.slashMenu?.close(); });', [F]),
    ("118S8 chord", S, '        if (!["Meta", "Control", "Alt", "AltGraph", "Shift"].includes(key)) close();\n', "", [M, F]),
    ("118S8 modifier alone", S, 'if (!["Meta", "Control", "Alt", "AltGraph", "Shift"].includes(key)) close();', "close();", [M]),
    ("118S8 comment chord", R, 'shortcut: { codes: ["Slash"], keys: ["/"], anyShift: true, modifier: "any" },', 'shortcut: { codes: ["Period"], keys: ["."], anyShift: true, modifier: "any" },', [F]),
    ("119S1 name", S, 'list.setAttribute("aria-label", "Commands");', 'list.setAttribute("aria-label", "Command");', [M]),
    ("119S2 attributes", S, '    control.removeAttribute("aria-controls");\n', "", [M]),
    ("119S4 markup", S, "label.textContent = entry.label;", "label.innerHTML = entry.label;", [M]),
    ("120S1 max height", S, "const MAX_HEIGHT = 320;", "const MAX_HEIGHT = 400;", [M]),
    ("121S3 bonus", S, "if (preferGroup !== undefined && entry.group === preferGroup", 'if (preferGroup === "none" && entry.group === preferGroup', [M]),
    ("121S4 scope", P, "      && action.scopes.includes(scope)\n", "", [M]),
    ("121S4 availability", P, "      if (action.available && !action.available(ctx)) continue;\n", "", [M]),
    ("121S5 dialog", P, "const plain = !action.popover && !action.panel && !action.panelWhenInside && !action.hostDialog;", "const plain = !action.popover && !action.panel && !action.panelWhenInside;", [M]),
]
