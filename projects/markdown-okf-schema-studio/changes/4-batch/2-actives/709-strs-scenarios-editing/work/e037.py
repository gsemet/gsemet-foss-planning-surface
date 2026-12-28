M = "// @tests_req SwRS-MDOKFSTUDIO-EDIT-"
A = "test/page/modules/editActions.test.ts"
P = "test/page/modules/editPalette.test.ts"
Q = "test/page/runtimePaletteActions.test.ts"
EDITS = [
    # 093
    (A, M + '093#S3\ntest("T25: alert on an empty line', M + '093#S1\ntest("T25: alert on an empty line'),
    (A, 'test("T25: with the caret in an alert the action changes', M + '093#S2\ntest("T25: with the caret in an alert the action changes'),
    (P, 'test("T25: choosing a type changes the head', M + '093#S2\ntest("T25: choosing a type changes the head'),
    (P, """  assert.equal(h.textbox.value, "> [!WARNING]\\n> Mind the gap");
  assert.equal(h.edits.length, 2);
""", """  assert.equal(h.textbox.value, "> [!WARNING]\\n> Mind the gap");
  assert.equal(h.edits.length, 2);
  assert.equal(h.textbox.selectionStart, "> [!WARNING]\\n> Mind".length, "the caret stays at its place in the text");
"""),
    (P, 'test("T25: the dropdown acts on the live selection', M + '093#S2\ntest("T25: the dropdown acts on the live selection'),
    (P, 'test("T25: the list opens at the caret, in the bar', M + '093#S4\ntest("T25: the list opens at the caret, in the bar'),
    (P, """  assert.equal(menu.styles.get("inset-block-start"), "92px", "140 - 50 + 2");
});
""", """  assert.equal(menu.styles.get("inset-block-start"), "92px", "140 - 50 + 2");
  // A list that would leave the frame is pulled back inside it.
  const narrow = openGfm("x", 1, { left: 340, top: 120, bottom: 140 });
  narrow.root.clientWidth = 200;
  button(narrow.root, "alert").dispatch("click", click);
  assert.equal(popover(narrow.root)!.styles.get("inset-inline-start"), "200px");
});
"""),
    (P, 'test("T25: without a caret position the list opens', M + '093#S4\ntest("T25: without a caret position the list opens'),
    (P, """  const h = openGfm("x", 1);
  button(h.root, "alert").dispatch("click", click);
  const menu = popover(h.root)!;
  assert.equal(menu.getAttribute("data-edit-popover-at"), null);
""", """  const h = openGfm("x", 1);
  button(h.root, "alert").offsetLeft = 55;
  button(h.root, "alert").dispatch("click", click);
  const menu = popover(h.root)!;
  assert.equal(menu.getAttribute("data-edit-popover-at"), null);
  assert.equal(menu.styles.get("inset-inline-start"), "55px", "under the Alert button");
"""),
    # 095
    (A, 'test("T26: footnote with named labels counts only numbers', M + '095#S2\ntest("T26: footnote with named labels counts only numbers'),
    (A, """  assert.equal(out.value.startsWith("see [^note][^1] word"), true);
""", """  assert.equal(out.value.startsWith("see [^note][^1] word"), true);
  const defined = applyTo("footnote", "a[^abc] b\\n\\n[^abc]: named\\n", [0, 0])!;
  assert.equal(defined.value.startsWith("[^1]a[^abc] b"), true, "a named definition is not counted");
"""),
    # 096
    (P, 'test("T25: without a caret position the list opens', M + """096#S1
test("T28: the Admonition menu lists the eleven types in order", () => {
  const h = openGfm("x", 1, undefined, "myst");
  button(h.root, "admonition").dispatch("click", click);
  const entries = options(popover(h.root)!);
  assert.deepEqual(entries.map((e) => e.textContent), ["Note", "Tip", "Important", "Warning", "Caution", "Danger",
    "Attention", "Error", "Hint", "See also", "Custom\\u2026"]);
  assert.deepEqual(entries.map((e) => e.getAttribute("data-edit-option")), ["note", "tip", "important", "warning",
    "caution", "danger", "attention", "error", "hint", "seealso", "custom"]);
});

""" + M + """098#S1
test("T28: the Math menu offers inline, display and aligned", () => {
  const h = openGfm("x", 1, undefined, "myst");
  assert.equal(button(h.root, "math").getAttribute("title"), "Math (choose inline, display or aligned)");
  button(h.root, "math").dispatch("click", click);
  assert.deepEqual(options(popover(h.root)!).map((e) => e.getAttribute("data-edit-option")),
    ["inline", "display", "aligned"]);
});

test("T25: without a caret position the list opens"""),
    (Q, 'test("T28: the MyST buttons show in MyST mode only"', M + '096#S2\ntest("T28: the MyST buttons show in MyST mode only"'),
    (A, 'test("T28: admonition uses one more colon than the longest fence', M + '096#S4\ntest("T28: admonition uses one more colon than the longest fence'),
    (A, """    "::::{tip}\\n:::{note}\\nx\\n:::\\n::::");
});
""", """    "::::{tip}\\n:::{note}\\nx\\n:::\\n::::");
  assert.equal(applyTo("admonition", "a ::::: b", [0, 9], "note")!.value, ":::{note}\\na ::::: b\\n:::",
    "colons inside a line are no fence");
});
"""),
    (A, 'test("T28: admonition keeps list items together', M + '096#S5\ntest("T28: admonition keeps list items together'),
    # 097, 098, 099
    (A, M + '097#S1\n' + M + '097#S3\n', M + '097#S1\n' + M + '097#S2\n' + M + '097#S3\n'),
    (A, M + '098#S2\ntest("T28: math inline', M + '098#S2\n' + M + '098#S3\n' + M + '098#S4\n' + M + '098#S5\ntest("T28: math inline'),
    (A, M + '099#S2\ntest("T28: label inserts', M + '099#S2\n' + M + '099#S3\ntest("T28: label inserts'),
    (A, """  assert.equal(applyTo("label", "(x)=\\nPara", [0, 0]), undefined, "already labelled");
""", """  assert.equal(applyTo("label", "(x)=\\nPara", [0, 0]), undefined, "already labelled");
  assert.equal(applyTo("label", "\\n\\nPara", [0, 0])!.value, "\\n\\n(label-name)=\\nPara", "leading blank lines are skipped");
"""),
]
