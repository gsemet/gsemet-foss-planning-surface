M = "// @tests_req SwRS-MDOKFSTUDIO-EDIT-"
A = "test/page/modules/editActions.test.ts"
EDITS = [
    (A, 'test("shortcutFor reads the typed key first', M + '088#S2\ntest("shortcutFor reads the typed key first'),
    (A, """  assert.equal(key({ ctrlKey: true, code: "KeyI", key: "ш" })?.id, "italic");
""", """  assert.equal(key({ ctrlKey: true, code: "KeyI", key: "ш" })?.id, "italic");
  // The same for Link: Dvorak types "t" on the physical K key, a Cyrillic layout no Latin letter.
  assert.equal(key({ ctrlKey: true, code: "KeyK", key: "t" }), undefined);
  assert.equal(key({ ctrlKey: true, code: "KeyK", key: "л" })?.id, "link");
"""),
]
