C = "src/page/features/editorChrome.ts"
BREAKS = [
    ("125-s1 no footer field", C, '{ name: "footer", label: "Footer", value: "" },', "", ["page/runtimePaletteActions.test.js"]),
    ("125-s1 panel after the text", C, "edit.element.insertBefore(panel.element, control);", "edit.element.appendChild(panel.element);", ["page/runtimePaletteActions.test.js"]),
]
