M = "// @tests_req SwRS-MDOKFSTUDIO-EDIT-"
def mk(ind, *ids):
    return "".join(f"{ind}{M}{i}\n" for i in ids)

a = "test/session/emptiedBlockDelete.test.ts"
b = "test/core/edits/blocksDelete.test.ts"
c = "test/core/edits/blankRunContainerWrite.test.ts"
d = "test/core/mapping/quoteBlankRuns.test.ts"
e = "test/core/mapping/blockRange.test.ts"
EDITS = [
    (a, mk("  ", "047#S3") + "  test(`${name}: an erased editor committed before any", mk("  ", "047#S1", "047#S3") + "  test(`${name}: an erased editor committed before any"),
    (a, mk("  ", "047#S3") + "  test(`${name}: an erased editor committed after an", mk("  ", "047#S1", "047#S3") + "  test(`${name}: an erased editor committed after an"),
    (b, mk("  ", "047#S3", "047#S4") + "  test(`${name}: an emptied block is removed", mk("  ", "047#S1", "047#S3", "047#S4") + "  test(`${name}: an emptied block is removed"),
    (c, mk("    ", "051#S5") + "    test(`${name}: a block typed or pasted in", mk("    ", "051#S5", "051#S7") + "    test(`${name}: a block typed or pasted in"),
    (d, mk("  ", "052#S1", "052#S2") + "  test(`${name}: removing a blank line of a quote run removes", mk("  ", "052#S1", "052#S2", "052#S5") + "  test(`${name}: removing a blank line of a quote run removes"),
    (d, mk("  ", "052#S1", "052#S2") + "  test(`${name}: removing the last blank line of a quote at the end", mk("  ", "052#S1", "052#S2", "052#S5") + "  test(`${name}: removing the last blank line of a quote at the end"),
    (e, mk("", "052#S1", "052#S2") + "test(\"removing the last line of the text keeps", mk("", "052#S1", "052#S2", "052#S5") + "test(\"removing the last line of the text keeps"),
]
