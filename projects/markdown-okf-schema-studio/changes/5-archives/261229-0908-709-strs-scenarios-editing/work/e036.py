M = "// @tests_req SwRS-MDOKFSTUDIO-EDIT-"
R = "test/page/runtimeEditPalette.test.ts"
P = "test/page/runtimePaletteActions.test.ts"
A = "test/page/modules/editActions.test.ts"
EDITS = [
    (R, 'test("T22: the panel has labelled fields', M + '089#S2\ntest("T22: the panel has labelled fields'),
    (R, """  assert.equal(linkField(harness, "text").getAttribute("aria-label"), "Text");
  assert.equal(linkField(harness, "url").getAttribute("aria-label"), "URL");
""", """  assert.equal(linkPanelOf(harness)!.getAttribute("role"), "dialog");
  assert.equal(linkPanelOf(harness)!.getAttribute("aria-label"), "Insert link");
  for (const name of ["text", "url"] as const) assert.equal(linkField(harness, name).getAttribute("type"), "text");
  assert.equal(linkField(harness, "text").getAttribute("aria-label"), "Text");
  assert.equal(linkField(harness, "url").getAttribute("aria-label"), "URL");
"""),
    (R, 'test("T22: an IME composition Enter does not insert"', M + '089#S5\ntest("T22: an IME composition Enter does not insert"'),
    (R, """  assert.equal(textarea.value, "say foo now");
  assert.ok(linkPanelOf(harness));
});

test("T22: a selection inside""", """  assert.equal(textarea.value, "say foo now");
  assert.ok(linkPanelOf(harness));
  // The composition has ended: the next Enter inserts.
  linkField(harness, "url").value = "u";
  linkField(harness, "url").dispatch("keydown", { key: "Enter", preventDefault: () => undefined });
  assert.equal(textarea.value, "say [foo](u) now");
  assert.equal(linkPanelOf(harness), undefined);
});

test("T22: a selection inside"""),
    (P, """  const panel = linkPanelOf(harness)!;
  assert.ok(panel);
  const doc = harness.document""", """  const panel = linkPanelOf(harness)!;
  assert.ok(panel);
  // It sits inside the table bar, under its buttons.
  const bar = cellBar(harness);
  assert.ok(allDescendants(bar).includes(panel), "inside the table bar");
  assert.equal(bar.childElements.at(-1), panel, "under the buttons");
  const doc = harness.document"""),
    (P, """// @tests_req SwRS-MDOKFSTUDIO-EDIT-089#S7
test("T35: the link panel opened from the cell""", """// @tests_req SwRS-MDOKFSTUDIO-EDIT-089#S2
// @tests_req SwRS-MDOKFSTUDIO-EDIT-089#S7
test("T35: the link panel opened from the cell"""),
    (A, """  ["x |y", "", "https://x.org", "x [https://x.org](https://x.org)|y"],
""", """  """ + M + """090#S2
  ["x |y", "", "https://x.org", "x [https://x.org](https://x.org)|y"],
  // A text of blanks only is no text: the address is the label too.
  """ + M + """090#S2
  ["x |y", "   ", "https://example.org", "x [https://example.org](https://example.org)|y"],
"""),
    (A, """  // O13: an empty URL keeps `[text]()` with the caret inside the parentheses.
  ["say [foo] now", "foo", "", "say [foo](|) now"],
""", """  // O13: an empty URL keeps `[text]()` with the caret inside the parentheses.
  """ + M + """090#S2
  ["say [foo] now", "foo", "", "say [foo](|) now"],
"""),
    (P, """test("T35: table operations keep the inline group""", M + """090#S4
test("the link panel of a link with a title keeps the title and replaces the whole link in one step", () => {
  const harness = createRuntimeHarness();
  const textarea = openBlockEditorWithSource(harness);
  const calls = stubExecCommand(harness, textarea);
  textarea.value = 'see [docs](https://example.org "Site") now';
  textarea.setSelectionRange(7, 7);
  paletteButton(harness, "link").dispatch("click", { preventDefault: () => undefined });
  assert.equal(linkField(harness, "text").value, "docs");
  assert.equal(linkField(harness, "url").value, "https://example.org");
  linkField(harness, "url").value = "https://new.org";
  linkField(harness, "url").dispatch("keydown", { key: "Enter", preventDefault: () => undefined });
  assert.equal(textarea.value, 'see [docs](https://new.org "Site") now');
  assert.equal(textarea.selectionStart, 'see [docs](https://new.org "Site")'.length, "the caret is after the link");
  assert.equal(textarea.selectionEnd, textarea.selectionStart);
  assert.equal(calls.length, 1, "one undo step restores it");
});

""" + M + """090#S5
test("a reference-style link of each form opens prefilled and becomes an inline link", () => {
  for (const [form, text] of [["[docs][d]", "docs"], ["[d][]", "d"], ["[d]", "d"]]) {
    const harness = createRuntimeHarness();
    const textarea = openBlockEditorWithSource(harness);
    stubExecCommand(harness, textarea);
    textarea.value = "see " + form + "\\n\\n[d]: https://example.org";
    textarea.setSelectionRange(6, 6);
    paletteButton(harness, "link").dispatch("click", { preventDefault: () => undefined });
    assert.equal(linkField(harness, "text").value, text, form);
    assert.equal(linkField(harness, "url").value, "https://example.org", form);
    linkButton.click(harness);
    assert.equal(textarea.value, "see [" + text + "](https://example.org)\\n\\n[d]: https://example.org", form);
  }
});

test("T35: table operations keep the inline group"""),
    (A, 'test("T31: image refuses a missing or unwritable path', M + '091#S5\ntest("T31: image refuses a missing or unwritable path'),
    (A, """  assert.equal(applyTo("image", "", [0, 0], "a\\nb.png"), undefined);
""", """  assert.equal(applyTo("image", "", [0, 0], "a\\nb.png"), undefined);
  assert.equal(applyTo("image", "", [0, 0], "a\\rb.png"), undefined);
  assert.equal(applyTo("image", "", [0, 0], "<a.png"), undefined, "an angle bracket");
  assert.equal(applyTo("image", "", [0, 0], ""), undefined, "an empty path");
  assert.equal(applyTo("figure", "", [0, 0], "a>b.png"), undefined, "the figure shares the check");
"""),
    (P, """    linkButton.click(harness);
""", """    const insert = allDescendants(linkPanelOf(harness)!).find((e) => e.getAttribute("data-link-action") === "insert")!;
    insert.dispatch("click", { preventDefault: () => undefined, stopPropagation: () => undefined });
"""),
]
