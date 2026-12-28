M = "// @tests_req SwRS-MDOKFSTUDIO-EDIT-"
E = "test/page/runtimeEditPalette.test.ts"
S = "test/visual/scenarioDefinitions1.ts"
EDITS = [
    (E, 'test("T22: the panel is removed with the editor"', M + """079#S5
test("closing the link panel by Insert, Cancel, Escape or typing posts no save of its own and keeps the text", () => {
  for (const path of ["insert", "cancel", "escape", "typing"] as const) {
    const { harness, textarea } = linkHarness();
    openLinkPanel(harness, textarea, [4, 7]);
    const url = linkField(harness, "url");
    url.value = "u";
    const before = harness.messages.length;
    if (path === "typing") textarea.dispatch("input");
    else if (path === "escape") url.dispatch("keydown", { key: "Escape", preventDefault: () => undefined });
    else linkButton(harness, path).dispatch("click", { preventDefault: () => undefined });
    assert.equal(linkPanelOf(harness), undefined, path);
    url.dispatch("blur", { relatedTarget: null });
    assert.equal(harness.messages.slice(before).some((message) => message.final === true), false, path);
    assert.equal(textarea.value, path === "insert" ? "say [foo](u) now" : "say foo now", path);
    assert.equal(harness.mappings[1].getAttribute("data-sphinx-preview-editing"), "true", path);
  }
});

test("T22: the panel is removed with the editor\""""),
    (E, 'test("T21: opening one popover closes the other and a second click closes it"', M + """078#S2
test("T21: opening one popover closes the other and a second click closes it\""""),
    (E, """  paletteButton(harness, "codeFence").dispatch("click", { preventDefault: () => undefined });
  assert.equal(paletteMenu(harness), undefined);
});

// @tests_req SwRS-MDOKFSTUDIO-EDIT-083#S2""", """  paletteButton(harness, "codeFence").dispatch("click", { preventDefault: () => undefined });
  assert.equal(paletteMenu(harness), undefined);
  const expanded = () => ["heading", "emoji"].map((id) => paletteButton(harness, id).getAttribute("aria-expanded"));
  const menus = () => harness.createdElements.filter((element) =>
    element.className.includes("sphinx-preview-edit-palette-menu") && element.parentElement !== undefined && !element.removed);
  paletteButton(harness, "heading").dispatch("click", { preventDefault: () => undefined });
  assert.equal(paletteButton(harness, "heading").getAttribute("aria-haspopup"), "menu");
  assert.equal(paletteButton(harness, "emoji").getAttribute("aria-haspopup"), "menu");
  assert.deepEqual(expanded(), ["true", "false"]);
  paletteButton(harness, "emoji").dispatch("click", { preventDefault: () => undefined });
  assert.deepEqual(expanded(), ["false", "true"], "the heading list is gone, the emoji picker is open");
  assert.equal(menus().length, 1);
  assert.equal(paletteMenu(harness)!.getAttribute("data-edit-popover"), "emoji");
  paletteButton(harness, "emoji").dispatch("click", { preventDefault: () => undefined });
  assert.deepEqual(expanded(), ["false", "false"]);
  assert.equal(menus().length, 0);
});

""" + M + """078#S4
test("Escape closes the colour or emoji picker without a cancel, and the next Escape cancels the editor", () => {
  const editing = (harness: RuntimeHarness) => harness.mappings[1].getAttribute("data-sphinx-preview-editing");
  for (const id of ["color", "emoji"]) {
    const harness = createRuntimeHarness();
    const textarea = openBlockEditorWithSource(harness);
    paletteButton(harness, id).dispatch("click", { preventDefault: () => undefined });
    assert.ok(paletteMenu(harness), id);
    const count = harness.messages.length;
    typeKey(textarea, "Escape");
    assert.equal(paletteMenu(harness), undefined, id);
    assert.equal(harness.messages.length, count, id + ": no cancel is posted");
    assert.equal(editing(harness), "true", id);
    typeKey(textarea, "Escape");
    assert.equal(editing(harness), null, id + ": the second Escape cancels the editor");
  }
  const bare = createRuntimeHarness();
  typeKey(openBlockEditorWithSource(bare), "Escape");
  assert.equal(editing(bare), null, "no popover: the editor is cancelled at once");
  const cell = createRuntimeHarness();
  const { input } = openTableCellEditorForTab(cell);
  const control = input();
  typeKey(control, "Escape");
  assert.equal(control.removed || control.parentElement === undefined, true, "a cell is cancelled");
});

// @tests_req SwRS-MDOKFSTUDIO-EDIT-083#S2"""),
    (S, '    id: "edit-palette-narrow-360",', '    // @tests_req SwRS-MDOKFSTUDIO-EDIT-077#S7\n    id: "edit-palette-narrow-360",'),
    (S, '    id: "palette-slash/v18-palette-sticky-tall-editor-light-460",', '    // @tests_req SwRS-MDOKFSTUDIO-EDIT-077#S7\n    id: "palette-slash/v18-palette-sticky-tall-editor-light-460",'),
]
