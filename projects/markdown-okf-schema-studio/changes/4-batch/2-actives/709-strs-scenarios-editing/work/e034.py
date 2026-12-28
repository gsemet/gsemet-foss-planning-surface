EDITS = [
    ("test/page/modules/editPalette.test.ts", """  for (let i = 0; i < 12; i += 1) key("ArrowDown");
  assert.equal(lit(menu), 9, "rows stop at 9: 9 x 1");
  for (let i = 0; i < 12; i += 1) key("ArrowUp");
""", """  const size = (): string | null => menu.all().find((e) => e.className === "sphinx-preview-edit-grid-label")!.textContent;
  for (let i = 0; i < 12; i += 1) key("ArrowDown");
  assert.equal(size(), "9 \\u00d7 1", "rows stop at 9");
  for (let i = 0; i < 12; i += 1) key("ArrowRight");
  assert.equal(size(), "9 \\u00d7 9", "columns stop at 9");
  for (let i = 0; i < 12; i += 1) key("ArrowLeft");
  for (let i = 0; i < 12; i += 1) key("ArrowUp");
"""),
]
