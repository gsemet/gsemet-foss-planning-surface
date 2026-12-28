R = "src/core/palette/paletteActions.ts"
H = "src/page/modules/blockEditActions.ts"
E = "src/page/modules/editActions.ts"
C = "src/page/modules/colourEditActions.ts"
P = "src/page/modules/editPalettePopovers.ts"
EP = "page/modules/editPalette.test.js"
BREAKS = [
  ("heading tooltip", R, 'title: "Heading level",', 'title: "Heading",', ["page/runtimeEditPalette.test.js"]),
  ("six signs not a heading", H, "/^(#{1,6})(?:[ \\t]+|$)/u", "/^(#{1,5})(?:[ \\t]+|$)/u", ["page/modules/inlineCodeAction.test.js"]),
  ("languages keep duplicates", E, "...Array.from(new Set(languages))", "...Array.from(languages)", ["page/modules/inlineCodeAction.test.js"]),
  ("no colour in cells", R, 'title: "Colour the text or its background",\n    icon: "color",\n    group: "inline",\n    modes: ["strict"],\n    scopes: ["block", "cell"],', 'title: "Colour the text or its background",\n    icon: "color",\n    group: "inline",\n    modes: ["strict"],\n    scopes: ["block"],', ["page/runtimePaletteActions.test.js"]),
  ("colour refused in a cell", C, "  function applyColour(ctx: EditActionContext): TextEdit | undefined {\n", "  function applyColour(ctx: EditActionContext): TextEdit | undefined {\n    if (ctx.scope === \"cell\") return undefined;\n", ["page/modules/editActionsColour.test.js"]),
  ("field has no name", P, 'field.setAttribute("aria-label", "Colour code");', 'field.setAttribute("aria-label", "Code");', [EP]),
  ("swatch without title", P, 'swatch.setAttribute("title", colour);', 'void 0;', [EP]),
  ("invalid code not marked on Enter", P, '        apply(String(field.value).trim());\n      } else {\n        field.setAttribute("aria-invalid", "true");', '        apply(String(field.value).trim());\n      } else {\n        void 0;', [EP]),
]
