T = "src/page/features/textControls.ts"
M = "src/page/modules/editPalette.ts"
H = "src/page/modules/editActionHelpers.ts"
B = "src/page/features/blockSourceEditor.ts"
R = "page/runtimeEditRefusals.test.js"
BREAKS = [
  ("no splice fallback", T, "    if (!done) {\n      const value", "    if (false) {\n      const value", [R]),
  ("fallback no input reaction", T, "      onFallbackInput();\n    }\n    control.setSelectionRange(edit.selectionStart", "    }\n    control.setSelectionRange(edit.selectionStart", [R]),
  ("refusal loses focus", M, "      control.focus({ preventScroll: true });\n      explainRefusal", "      explainRefusal", ["page/modules/editPalette.test.js"]),
  ("status not written", B, "finishing) edit.status.textContent = text;", "finishing) void text;", ["page/runtimeEditRefusals.test.js"]),
  ("empty reason written", M, "    if (reason) deps.notify?.(reason);\n  }", "    deps.notify?.(reason ?? \"\");\n  }", [R]),
  ("any selection valid", H, "    ctx.selectionStart >= 0 &&\n    ctx.selectionEnd <= ctx.value.length &&\n    ctx.selectionStart <= ctx.selectionEnd", "    true", ["page/modules/inlineMarkerRefusals.test.js"]),
]
