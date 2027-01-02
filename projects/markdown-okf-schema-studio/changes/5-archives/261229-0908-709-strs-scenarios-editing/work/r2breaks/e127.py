import sys
P = "src/core/palette/paletteActions.ts"
_s = open(sys.argv[1] + "/" + P, "rb").read().decode("utf-8").replace("\r\n", "\n")
_a = _s.index("  roleKbd: {")
_b = _s.index("  // @implements_req SwRS-MDOKFSTUDIO-EDIT-127", _a)
_c = _s.index("  // @implements_req SwRS-MDOKFSTUDIO-EDIT-131", _b)
_kbd, _code = _s[_a:_b], _s[_b:_c]
C = "src/page/modules/codeBlockDirective.ts"
CH = "src/page/features/editorChrome.ts"
T = ["page/modules/codeBlockDirective.test.js", "page/runtimeCodeBlockPanel.test.js"]
BREAKS = [
    ("S3 a changed directive loses its indent", C,
     "position === 0 || line !== \"\" ? model.indent + line : line",
     "position === 0 || line !== \"\" ? line : line", T),
    ("S3 an emptied value keeps an empty line", C,
     "value.trim(), value.trim() !== \"\");", "value.trim(), true);", T),
    ("S2 no caret placement insert label", "src/page/modules/codeBlockPanel.ts",
     "deps.mode === \"new\" ? \"Insert\" : \"Apply\"", "\"Apply\"", T),
    ("S4 YAML directive opens a form", CH,
     "edit.status.textContent = \"This code-block uses a YAML option block: edit it in the text box.\";",
     "edit.status.textContent = \"YAML\";", T),
    ("S4 Cancel does nothing", "src/page/modules/codeBlockPanel.ts",
     "cancel.addEventListener(\"click\", press(() => {", "cancel.addEventListener(\"nothing\", press(() => {", T),
    ("S1 button moved before Key", P, _kbd + _code, _code + _kbd, T),
    ("S2 caret not on the code line", C,
     "const caret = lastEnd + 2 + caretIn;", "const caret = lastEnd + 2;", T),
]
