R = "test/page/runtimePaletteActions.test.ts"
EDITS = [
    (R, """  assert.equal(focus.focused.at(-1), textarea, "the focus is back in the text box");""",
        """  assert.ok(focus.focused.at(-1) === textarea, "the focus is back in the text box");"""),
    (R, """  assert.equal(focus.focused.at(-1), figureField(harness, "source"));
  assert.equal(focus.selected.at(-1), figureField(harness, "source"), "its text is selected");""",
        """  assert.ok(focus.focused.at(-1) === figureField(harness, "source"), "Source has the focus");
  assert.ok(focus.selected.at(-1) === figureField(harness, "source"), "its text is selected");"""),
    (R, """  assert.deepEqual(focus.focused, [figureField(harness, "source")], "the first invalid field");""",
        """  assert.deepEqual(focus.focused.map((element) => element.getAttribute("data-figure-field")), ["source"], "the first invalid field");"""),
    (R, """  assert.equal(focus.focused.at(-1), figureField(harness, "source"), "Source has the focus");""",
        """  assert.ok(focus.focused.at(-1) === figureField(harness, "source"), "Source has the focus");"""),
    (R, """  assert.equal(focus.focused.at(-1), figureAction(harness, "apply"), "the submit button has the focus");""",
        """  assert.ok(focus.focused.at(-1) === figureAction(harness, "apply"), "the submit button has the focus");"""),
]
