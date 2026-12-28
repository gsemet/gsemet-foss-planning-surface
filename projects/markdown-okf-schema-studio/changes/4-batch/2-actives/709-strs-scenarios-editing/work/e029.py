M = "// @tests_req SwRS-MDOKFSTUDIO-EDIT-"
A = "test/page/modules/editActions.test.ts"
E = "test/page/runtimeEditPalette.test.ts"
EDITS = [
    (A, '  ["2", "[a\\n\\nb]", "[## a\\n\\n## b]"],\n',
        '  ["2", "[a\\n\\nb]", "[## a\\n\\n## b]"],\n  ' + M + '081#S3\n  ["2", "[a\\nb]", "[## a\\n## b]"],\n'),
    (A, '  ["|", "---\\n\\n|"],\n', '  ' + M + '082#S2\n  ["|", "---\\n\\n|"],\n'),
    (A, M + "082#S1\nfor (const [input, expected] of ruleCases)",
        M + "082#S1\n" + M + "082#S3\nfor (const [input, expected] of ruleCases)"),
    (A, M + "083#S4\nfor (const [arg, input, expected] of fenceCases)",
        M + "083#S3\n" + M + "083#S4\nfor (const [arg, input, expected] of fenceCases)"),
    (A, 'test("codeFence without a language writes a bare fence", () => {\n  assert.equal(run("codeFence", "[x]"), "```\\n[x]\\n```");\n',
        M + '083#S5\ntest("codeFence without a language writes a bare fence", () => {\n  assert.equal(run("codeFence", "[x]"), "```\\n[x]\\n```");\n  assert.equal(run("codeFence", "[x]", "two words"), "```\\n[x]\\n```", "a name with a space is no language");\n'),
    (E, M + '083#S2\ntest("T21: the code language list', M + '083#S1\n' + M + '083#S2\ntest("T21: the code language list'),
]
