F = "test/page/modules/textEditing.test.ts"
EDITS = [
    (F, '  ["emphasis", "Some **bold** text",', '''  // @tests_req SwRS-MDOKFSTUDIO-EDIT-007#S1
  ["emphasis", "Some **bold** text",'''),
    (F, '  ["link label", "See [the label]', '''  // @tests_req SwRS-MDOKFSTUDIO-EDIT-007#S2
  ["link label", "See [the label]'''),
    (F, '  ["list", "- Dry goods', '''  // @tests_req SwRS-MDOKFSTUDIO-EDIT-007#S1
  ["list", "- Dry goods'''),
    (F, '  ["heading", "## Title here", "Tit", "le here", "## Tit|le here"],\n', '''  ["heading", "## Title here", "Tit", "le here", "## Tit|le here"],
  ["quote prefix", "> Quoted **line** here", "Quoted li", "ne here", "> Quoted **li|ne** here"],
'''),
    (F, '  ["ambiguous", "a a a a",', '''  // @tests_req SwRS-MDOKFSTUDIO-EDIT-007#S3
  ["ambiguous", "a a a a",'''),
    (F, '''  // @tests_req SwRS-MDOKFSTUDIO-EDIT-007#S4
  test("mapRenderedCaret " + name''', '''  test("mapRenderedCaret " + name'''),
]
