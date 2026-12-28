S = "src/page/modules/colourEditActions.ts"
A = "page/modules/editActionsColour.test"
P = "page/modules/editPalette.test"
BREAKS = [
    ("084S6 remove drops every property", S,
     'const declarations: Array<[string, string]> = colour === "" ? kept :',
     'const declarations: Array<[string, string]> = colour === "" ? [] :', [A, P]),
    ("084S7 unmatched tag not checked", S,
     "      if (depth !== 0) return undefined;\n", "", [A]),
    ("084S7 control characters accepted", S,
     "&& !/[\\u0000-\\u001f\\u007f]/u.test(value)\n", "\n", [A]),
    ("085S2 character reference is a colour", S,
     '|| before === "&" ', "", [A]),
    ("085S5 picker stays when the caret leaves", "src/page/modules/editPalette.ts",
     "if (openButton === entry.button) closePopover();", "void closePopover;", [P]),
    ("085S6 picker closes on every update", "src/page/modules/editPalette.ts",
     "const colour = entry.action.current?.(ctx);",
     "if (openButton === entry.button) closePopover();\n        const colour = entry.action.current?.(ctx);", [P]),
]
