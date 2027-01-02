S = "test/page/modules/slashMenu.test.ts"
E = "test/page/modules/editActions.test.ts"
T = "test/page/modules/commentToggle.test.ts"
P = "test/page/modules/pasteUrl.test.ts"
C = "test/page/modules/cardGridDirectives.test.ts"
R = "test/page/runtimePaletteActions.test.ts"
B = "test/page/runtimeBlockEditor.test.ts"
TB = "test/session/toolbarReq.requirements.test.ts"
M = "// @tests_req SwRS-MDOKFSTUDIO-EDIT-"
EDITS = [
 (P, M + '''122#S1
// @tests_req SwRS-MDOKFSTUDIO-EDIT-122#S2
test("CR 145: an image URL makes an image''', M + '''122#S1
// @tests_req SwRS-MDOKFSTUDIO-EDIT-122#S2
// @tests_req SwRS-MDOKFSTUDIO-EDIT-122#S4
test("CR 145: an image URL makes an image'''),
 (P, '''  assert.equal(isImageUrl("mailto:a@b.co"), false);
''', '''  assert.equal(isImageUrl("mailto:a@b.co"), false);
  // The extension counts only for the path of a web address.
  assert.equal(apply("", 0, 0, "http://x.org/p.gif"), "![](http://x.org/p.gif)");
  assert.equal(apply("", 0, 0, "mailto:a@b.png"), "<mailto:a@b.png>");
  assert.equal(apply("", 0, 0, "https://x.org/page.html?img=a.png"), "<https://x.org/page.html?img=a.png>");
  assert.equal(apply("t", 0, 1, "https://x.org/a.png.html"), "[t](https://x.org/a.png.html)");
'''),
 (P, M + '''122#S1
test("CR 145: a destination with parentheses''', M + '''122#S1
// @tests_req SwRS-MDOKFSTUDIO-EDIT-122#S4
test("CR 145: a destination with parentheses'''),
 (T, '''  ["a|bc", "<!-- a|bc -->"],''', '''  // @tests_req SwRS-MDOKFSTUDIO-EDIT-123#S1
  ["a|bc", "<!-- a|bc -->"],'''),
 (T, '''  ["x\\n[a\\nb]\\ny", "x\\n[<!-- a -->\\n<!-- b -->]\\ny"],''', '''  // @tests_req SwRS-MDOKFSTUDIO-EDIT-123#S2
  ["[  a\\n    b]", "[  <!-- a -->\\n    <!-- b -->]"],
  ["x\\n[a\\nb]\\ny", "x\\n[<!-- a -->\\n<!-- b -->]\\ny"],'''),
 (T, M + '''123#S3
test("the comment toggle is its own inverse''', M + '''123#S3
// @tests_req SwRS-MDOKFSTUDIO-EDIT-123#S4
test("the comment toggle is its own inverse'''),
 (B, '''test("editing shortcuts are ignored while composing''', M + '''123#S4
test("editing shortcuts are ignored while composing'''),
 (B, '''test("the editing shortcuts do not touch the table cell editor", () => {''', M + '''123#S4
test("the editing shortcuts do not touch the table cell editor", () => {'''),
 (B, '''  assert.equal(typeKey(input(), "b", { metaKey: true, code: "KeyB" }), false);
  assert.equal(input().value, "a foo b");''', '''  assert.equal(typeKey(input(), "b", { metaKey: true, code: "KeyB" }), false);
  assert.equal(typeKey(input(), "/", { ctrlKey: true, code: "Slash" }), false);
  assert.equal(typeKey(input(), "/", { metaKey: true, code: "Slash" }), false);
  assert.equal(input().value, "a foo b");'''),
 (C, M + '''125#S1
test("the card form writes a {card} with the filled options only"''', M + '''125#S1
// @tests_req SwRS-MDOKFSTUDIO-EDIT-125#S2
test("the card form writes a {card} with the filled options only"'''),
 (R, M + '''125#S1
test("CR245: Escape closes the card form and leaves the text unchanged", () => {''', M + '''125#S1
// @tests_req SwRS-MDOKFSTUDIO-EDIT-125#S2
test("CR245: Escape and Cancel close the card form and leave the text unchanged, typing closes it", () => {'''),
 (R, '''  directiveField(harness, "title").dispatch("keydown", { key: "Escape", preventDefault: () => undefined });
  assert.equal(directivePanelOf(harness, "card"), undefined);
  assert.equal(textarea.value, "Intro.");
''', '''  directiveField(harness, "title").dispatch("keydown", { key: "Escape", preventDefault: () => undefined });
  assert.equal(directivePanelOf(harness, "card"), undefined);
  assert.equal(textarea.value, "Intro.");

  paletteButton(harness, "card").dispatch("click", paletteClick);
  directiveField(harness, "title").value = "Dropped";
  directiveAction(harness, "cancel").dispatch("click", { preventDefault: () => undefined });
  assert.equal(directivePanelOf(harness, "card"), undefined, "Cancel closes");
  assert.equal(textarea.value, "Intro.");

  paletteButton(harness, "card").dispatch("click", paletteClick);
  assert.ok(directivePanelOf(harness, "card"));
  textarea.value = "Intro. more";
  textarea.dispatch("input", {});
  assert.ok(!directivePanelOf(harness, "card"), "typing in the text box closes the form");
  assert.equal(textarea.value, "Intro. more");
'''),
 (TB, M + '''132#S1
''', M + '''132#S1
// @tests_req SwRS-MDOKFSTUDIO-EDIT-132#S2
'''),
 (E, '''for (const [id, input, expected] of cases) {''', M + '''129#S2
''' + M + '''129#S3
''' + M + '''129#S9
for (const [id, input, expected] of cases) {'''),
 (E, M + '''129#S4
for (const [input, expected] of strikeCases) {''', M + '''129#S2
''' + M + '''129#S4
for (const [input, expected] of strikeCases) {'''),
 (E, M + '''080#S5
test("a selection cutting into a marker run''', M + '''080#S5
''' + M + '''129#S8
test("a selection cutting into a marker run'''),
 (E, M + '''129#S6
''' + M + '''129#S7
test("T26: kbd wraps''', M + '''129#S7
test("T26: kbd wraps'''),
 (E, M + '''129#S6
''' + M + '''129#S7
test("T30: roleKbd''', M + '''129#S6
''' + M + '''129#S8
test("T30: roleKbd'''),
]
import io
with open(S, encoding="utf-8") as f:
    text = f.read()
marker = "// Placement"
at = text.index(marker)
at = text.rfind("\n// ----", 0, at) + 1
block = M + '''131#S4
test("a mode that does not list a starter block offers neither its button nor its slash command", () => {
  const charts = ["vegaLite", "vega", "plantuml"];
  const absent: [EditActionMode, string[]][] = [
    ["strict", [...charts, "tabs"]], ["gfm", [...charts, "tabs"]], ["myst", charts],
  ];
  const full = buttonIds(setup("full").palette.element as unknown as FakeElement);
  for (const id of [...charts, "tabs"]) assert.equal(full.includes(id), true, "full lists " + id);
  for (const [mode, ids] of absent) {
    const buttons = buttonIds(setup(mode).palette.element as unknown as FakeElement);
    for (const id of ids) assert.equal(buttons.includes(id), false, mode + " button " + id);
    for (const query of ["/vega", "/tab-set", "/plantuml"]) {
      const h = setup(mode);
      h.type(query);
      const offered = h.ids().map((key) => key.split(":")[0]);
      for (const id of ids) assert.equal(offered.includes(id), false, mode + " " + query + " offers " + id);
    }
  }
});

'''
with open(S, "w", encoding="utf-8", newline="\n") as f:
    f.write(text[:at] + block + text[at:])
