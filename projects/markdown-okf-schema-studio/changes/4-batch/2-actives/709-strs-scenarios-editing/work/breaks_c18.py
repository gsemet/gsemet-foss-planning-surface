B = "src/page/modules/blockEditActions.ts"
P = "src/page/modules/figurePanel.ts"
C = "src/page/features/editorChrome.ts"
D = "src/page/modules/figureDirective.ts"
R = "page/runtimePaletteActions.test"
F = "page/modules/figureDirective.test"
E = "page/modules/editActions.test"
Q = "page/paletteReq.requirements.test"
BREAKS = [
    ("104S3 longest", B, "if (fence) longest = Math.max(longest, fence[1].length);\n    }\n  }\n  const colons = \":\".repeat(longest + 1);\n  const head = colons + \"{figure} \"", "if (fence) longest = 3;\n    }\n  }\n  const colons = \":\".repeat(longest + 1);\n  const head = colons + \"{figure} \"", [E]),
    ("104S8 reason", C, "if (result.ok !== true && state.activeBlockEdit === edit && typeof result.reason === \"string\") {\n          edit.status.textContent = result.reason;", "if (result.ok !== true && state.activeBlockEdit === edit && typeof result.reason === \"string\") {\n          edit.status.textContent = \"\";", [R]),
    ("104S7 focus", P, "if (path !== undefined) source.value = path;\n      source.focus({ preventScroll: true });", "if (path !== undefined) source.value = path;", [R]),
    ("105S4 select", P, "if (target === source && typeof source.select === \"function\") source.select();", "if (target === source && typeof source.select !== \"function\") caption.focus();", [R]),
    ("105S4 label", P, "width.setAttribute(\"placeholder\", \"60% or 300px\");", "width.setAttribute(\"placeholder\", \"60%\");", [R]),
    ("105S6 focus", P, "const target = deps.mode === \"image\" ? apply : source;", "const target = source;", [R]),
    ("105S8 multi line", P, "const multiLine = stop === caption || stop === legend;", "const multiLine = stop === legend;", [R]),
    ("105S8 composing", P, "stop.addEventListener(\"keydown\", (event: KeyEventLike) => {\n      if (event.isComposing) return;", "stop.addEventListener(\"keydown\", (event: KeyEventLike) => {", [R]),
    ("105S8 meta", P, "if (event.key === \"Enter\" && (event.metaKey || event.ctrlKey) && !event.altKey) {", "if (event.key === \"Enter\" && event.ctrlKey && !event.altKey) {", [R]),
    ("105S9 first", P, "firstProblem = firstProblem ?? control;", "firstProblem = control;", [R]),
    ("105S9 message", D, "\"The path is one line.\"", "\"One line.\"", [F]),
    ("105S10 yaml", C, "if (!model) {\n      edit.status.textContent = \"This figure uses a YAML option block: edit it in the text box.\";", "if (!model) {\n      edit.status.textContent = \"\";", [Q]),
    ("105S10 none", C, "edit.status.textContent = \"No figure at the caret.\";", "edit.status.textContent = \"\";", [Q]),
    ("106S1 range", C, "end: location.end,\n          text: written,", "end: location.end - 1,\n          text: written,", [R]),
    ("106S3 selection", C, "if (written === slice) {\n          control.focus({ preventScroll: true });\n          control.setSelectionRange(selection.selectionStart, selection.selectionEnd);", "if (written === slice) {\n          control.focus({ preventScroll: true });", [R]),
    ("106S6 fence", D, "if (run >= 3 && run >= fence.length) fence = character.repeat(run + 1);", "if (run >= 3) fence = character.repeat(run + 1);", [F]),
]
