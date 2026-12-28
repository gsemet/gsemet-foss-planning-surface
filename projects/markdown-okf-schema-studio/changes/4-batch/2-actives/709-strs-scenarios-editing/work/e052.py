P = "test/page/runtimePaletteActions.test.ts"
EDITS = [
    (P, 'test("T38: text on the clipboard wins over an image', '// @tests_req SwRS-MDOKFSTUDIO-EDIT-111#S2\ntest("T38: text on the clipboard wins over an image'),
    (P, 'test("T38: an image over 10 MB is refused', '// @tests_req SwRS-MDOKFSTUDIO-EDIT-111#S2\ntest("T38: an image over 10 MB is refused'),
    (P, "assert.match(String(status?.textContent), /larger than 10 MB/u);",
     'assert.equal(status?.textContent, "The image is larger than 10 MB and was not pasted.");'),
]
