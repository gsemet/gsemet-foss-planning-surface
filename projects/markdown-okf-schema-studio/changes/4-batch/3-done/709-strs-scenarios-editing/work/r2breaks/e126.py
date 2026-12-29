G = "src/page/modules/cardGridDirectives.ts"
C = "src/page/features/editorChrome.ts"
D = "src/page/modules/directivePanel.ts"
R = ["page/runtimePaletteActions.test.js"]
U = ["page/modules/cardGridDirectives.test.js"]
BREAKS = [
    ("126-s2 refusal not told", D, 'status.textContent = problem ?? "";', 'status.textContent = "";', R),
    ("126-s2 cancel keeps the form", C, "onCancel: () => closePanel(),", "onCancel: () => undefined,", R),
    ("126-s2 column zero", G, "Number(part) >= 1", "Number(part) >= 0", U),
    ("126-s2 gutter five refused", G, "Number(gutter) <= MAX_GUTTER", "Number(gutter) < MAX_GUTTER", U),
    ("126-s2 twelve columns refused", G, "Number(part) <= MAX_COLUMNS", "Number(part) < MAX_COLUMNS", U),
]
