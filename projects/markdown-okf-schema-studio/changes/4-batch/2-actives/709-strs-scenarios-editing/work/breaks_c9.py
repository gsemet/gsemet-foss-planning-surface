S = "src/page/modules/editPalettePopovers.ts"
P = "page/modules/editPalette.test"
A = "page/modules/editActions.test"
BREAKS = [
    ("086S2 only the first word filters", S, "words.every((word) =>", "words.slice(0, 1).every((word) =>", [P]),
    ("086S2 headings stay", S, 'else section.heading.setAttribute("hidden", "true");', "", [P]),
    ("086S4 Shift ignored on Enter", S, "if (first) choose(first.char, event.shiftKey === true);", "if (first) choose(first.char, false);", [P]),
    ("086S4 seven to a row", S, "const columns = 8;", "const columns = 7;", [P]),
    ("086S4 walks hidden emoji too", S, "const at = shown.indexOf(self);", "const at = items.findIndex((item) => item.button === self);", [P]),
    ("086S4 Ctrl+Enter inserts", S, "if (event.metaKey || event.ctrlKey) {", "if (event.metaKey && event.ctrlKey) {", ["page/runtimePaletteActions.test"]),
    ("086S6 letters accepted", "src/page/modules/inlineEditActions.ts", "Extended_Pictographic}", "Extended_Pictographic}a-z", [A]),
]
