M = "// @tests_req SwRS-MDOKFSTUDIO-EDIT-"
P = "test/page/modules/editPalette.test.ts"
R = "test/page/runtimeEditPalette.test.ts"
A = "test/page/runtimePaletteActions.test.ts"
EDITS = [
    (R, 'test("T24: one click on a grid cell inserts', M + '087#S3\ntest("T24: one click on a grid cell inserts'),
    (P, 'test("T24: a click that is not on a cell inserts', M + '087#S5\ntest("T24: a click that is not on a cell inserts'),
    (P, """  menu.dispatch("click", { ...click, target: menu });
  assert.equal(h.edits.length, 0);
  assert.ok(popover(h.root));
});
""", """  menu.dispatch("click", { ...click, target: menu });
  assert.equal(h.edits.length, 0);
  assert.ok(popover(h.root));
  const label = menu.all().find((e) => e.className === "sphinx-preview-edit-grid-label")!;
  menu.dispatch("click", { ...click, target: label });
  assert.equal(h.edits.length, 0, "the label is no cell");
  assert.ok(popover(h.root), "the grid stays open");
});
"""),
    (P, 'test("T24: hovering a cell lights the rectangle', M + '087#S6\ntest("T24: hovering a cell lights the rectangle'),
    (P, """  menu.dispatch("mouseover", { target: menu });
  assert.equal(lit(menu), 1, "a hover outside the cells changes nothing");
});
""", """  menu.dispatch("mouseover", { target: menu });
  assert.equal(lit(menu), 1, "a hover outside the cells changes nothing");
  menu.dispatch("mouseover", { target: cell(menu, 3, 4) });
  menu.dispatch("mouseover", { target: label });
  assert.equal(lit(menu), 12, "the label leaves the lit rectangle");
});
"""),
    (P, 'test("T24: arrows move the highlight from the text box', M + '087#S5\n' + M + '087#S6\ntest("T24: arrows move the highlight from the text box'),
    (P, """  key("ArrowUp"); key("ArrowUp");
  assert.equal(lit(menu), 1, "never below 1 x 1");
""", """  key("ArrowUp"); key("ArrowUp");
  assert.equal(lit(menu), 1, "never below 1 x 1");
  for (let i = 0; i < 12; i += 1) key("ArrowDown");
  assert.equal(lit(menu), 9, "rows stop at 9: 9 x 1");
  for (let i = 0; i < 12; i += 1) key("ArrowUp");
"""),
    (A, 'test("the cell formatting group holds the buttons', M + '087#S6\ntest("the cell formatting group holds the buttons'),
    (R, """function litCells(menu: RuntimeElement): number {
  return allDescendants(menu).filter((e) => e.getAttribute("data-grid-on") === "true").length;
}
""", """function litCells(menu: RuntimeElement): number {
  return allDescendants(menu).filter((e) => e.getAttribute("data-grid-on") === "true").length;
}

""" + M + """087#S4
test("T24: the arrows typed in the text box light the grid and Enter inserts a table of that size", () => {
  const harness = createRuntimeHarness();
  const textarea = openBlockEditorWithSource(harness);
  stubExecCommand(harness, textarea);
  textarea.value = "Intro";
  textarea.setSelectionRange(5, 5);
  paletteButton(harness, "table").dispatch("click", { preventDefault: () => undefined });
  const menu = paletteMenu(harness)!;
  assert.equal(litCells(menu), 0);
  const press = (key: string): boolean => {
    let prevented = false;
    textarea.dispatch("keydown", { key, preventDefault: () => { prevented = true; }, stopPropagation: () => undefined });
    return prevented;
  };
  assert.equal(press("ArrowRight"), true);
  assert.equal(litCells(menu), 1, "1 by 1");
  press("ArrowRight");
  press("ArrowDown");
  assert.equal(litCells(menu), 4, "2 by 2");
  press("Enter");
  assert.equal(textarea.value, "Intro\\n\\n| Column 1 | Column 2 |\\n| --- | --- |\\n|  |  |");
  assert.equal(paletteMenu(harness), undefined);
});
"""),
]
