B = "src/page/modules/blockEditActions.ts"
EA = ["page/modules/editActions.test.js"]
BREAKS = [
  ("only blank wraps", B, "/[\\s()]/u.test(picked)", "/\\s/u.test(picked)", EA),
  ("closing paren not wrapped", B, "/[\\s()]/u.test(picked)", "/[\\s(]/u.test(picked)", EA),
  ("empty stem kept", B, 'return stem === "" ? "image" : stem;', "return stem;", EA),
  ("empty alt kept", B, 'existing && existing.alt !== "" ?', "existing ?", EA),
  ("title dropped", B, '(existing?.title === undefined ? "" : " " + existing.title) + ")"', '")"', EA),
  ("cancel does not focus", "src/page/modules/editPalette.ts", "if (value === undefined) deps.getControl().focus({ preventScroll: true });", "if (value === undefined) void 0;", ["page/runtimePaletteActions.test.js"]),
  ("refusal reason hidden", "src/page/features/blockSourceEditor.ts", "            edit.status.textContent = result.reason;", "            void 0;", ["page/runtimePaletteActions.test.js"]),
]
