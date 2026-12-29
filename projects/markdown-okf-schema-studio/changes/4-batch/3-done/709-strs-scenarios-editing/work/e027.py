M = "// @tests_req SwRS-MDOKFSTUDIO-EDIT-"
T = "test/page/modules/tocAction.test.ts"
S = "test/page/modules/slashMenu.test.ts"
EDITS = [
    (T, 'test("the action is a block-scope palette button', M + '074#S2\ntest("the action is a block-scope palette button'),
    (T, '  assert.equal(registry.byId.get("toc")!.scopes.includes("cell"), false);\n',
        '  assert.equal(registry.byId.get("toc")!.scopes.includes("cell"), false);\n'
        '  assert.equal(action.group, "block");\n'
        '  assert.equal(PALETTE_ACTION_IDS.indexOf("toc"), PALETTE_ACTION_IDS.indexOf("rule") + 1, "after Horizontal rule");\n'),
    (S, M + "115#S1\n", M + """074#S2
test("the slash menu finds Table of contents by each of its names, and not in a table cell", () => {
  for (const mode of ["strict", "gfm", "myst"] as const) {
    const menu = setup(mode);
    for (const query of ["toc", "contents", "table of contents", "outline", "summary"]) {
      assert.equal(menu.slash.match(query, menu.palette.menuEntries())[0]?.key, "toc", mode + " " + query);
    }
  }
  const cell = setup("myst", "", "cell");
  assert.equal(cell.palette.menuEntries().some((entry) => entry.id === "toc"), false);
});

""" + M + "115#S1\n"),
]
