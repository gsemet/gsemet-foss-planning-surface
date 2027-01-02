L = "src/page/modules/linkEditActions.ts"
P = "src/page/modules/linkPanel.ts"
C = "src/page/features/editorChrome.ts"
R = "page/runtimeEditPalette.test"
Q = "page/runtimePaletteActions.test"
A = "page/modules/editActions.test"
BREAKS = [
    ("089S2 URL field typed url", P, 'input.setAttribute("type", "text");', 'input.setAttribute("type", name === "url" ? "url" : "text");', [R]),
    ("089S2 cell panel before the buttons", C, "if (inCell) edit.tableMenu!.appendChild(panel.element);",
     "if (inCell) edit.tableMenu!.insertBefore(panel.element, edit.tableMenu!.firstChild);", [Q]),
    ("089S5 Enter dead after a composition", P, "      if (event.isComposing) return;\n",
     "      if (event.isComposing) { closed = true; return; }\n", [R]),
    ("090S2 blank text kept", L, 'const label = (text.trim() === "" ? target : text.trim())', 'const label = (text === "" ? target : text.trim())', [A]),
    ("090S4 title dropped", L, 'text: prefix + written + (draft.title === undefined ? "" : " " + draft.title) + ")",', 'text: prefix + written + ")",', [Q]),
    ("090S5 collapsed reference unread", L, "const label = match[2] === undefined || match[2] === \"\" ? match[1] : match[2];",
     "const label = match[2] === undefined ? match[1] : match[2];", [Q]),
    ("091S5 opening bracket accepted", "src/page/modules/blockEditActions.ts", 'picked === "" || /[<>\\r\\n]/u.test(picked)', 'picked === "" || /[>\\r\\n]/u.test(picked)', [A]),
]
