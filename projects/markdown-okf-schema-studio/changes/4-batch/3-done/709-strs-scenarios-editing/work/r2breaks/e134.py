BREAKS = [
    ("S1 no padding", "src/core/preview/styles/contentBlockStyles.ts", "  padding: 12px 0;\n  border: 0;", "  padding: 1px 0;\n  border: 0;",
     ["page/blockEditorInChromium.test.js"]),
    ("S2 padding not taken from margin", "src/core/preview/styles/contentBlockStyles.ts", "margin: calc(2em - 12px) 0;", "margin: 2em 0;",
     ["page/blockEditorInChromium.test.js"]),
]
