P = "test/page/modules/editActions.test.ts"
EDITS = [
    (P, '  ["2", "[a\\nb]", "[## a\\n## b]"],\n  ["0", "[# a\\n## b]", "[a\\nb]"],\n  ["2", "[a\\n\\nb]", "[## a\\n\\n## b]"],\n  // @tests_req SwRS-MDOKFSTUDIO-EDIT-081#S3\n  ["2", "[a\\nb]", "[## a\\n## b]"],\n',
     '  // @tests_req SwRS-MDOKFSTUDIO-EDIT-081#S3\n  ["2", "[a\\nb]", "[## a\\n## b]"],\n  ["0", "[# a\\n## b]", "[a\\nb]"],\n  ["2", "[a\\n\\nb]", "[## a\\n\\n## b]"],\n'),
]
