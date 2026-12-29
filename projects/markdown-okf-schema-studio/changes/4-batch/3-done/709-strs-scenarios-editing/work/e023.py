M = "// @tests_req SwRS-MDOKFSTUDIO-EDIT-"
C = "test/core/mapping/rawCopy.test.ts"
B = "test/core/mapping/rawCopyBalanceBlocks.test.ts"
R = "requirements/tiers/swrs/editing/SwRS-MDOKFSTUDIO-EDIT-"


def mark(path, title, old, add):
    return (path, old + title, old + "".join(M + a + "\n" for a in add) + title)


EDITS = [
    mark(C, 'test("balanceRawCut cuts two', M + "056#S1\n", ["069#S3"]),
    mark(C, 'test("a rendered text the source does not hold', M + "056#S1\n", ["056#S2"]),
    mark(C, 'test("a generated or included block is copied whole', M + "057#S1\n", ["057#S2"]),
    mark(C, 'test("a range that ends at the start', M + "058#S1\n", ["058#S2"]),
    mark(B, 'test("a code block crossed at the start', M + "064#S4\n", ["064#S1"]),
    mark(B, 'test("a table: one cell inside only', M + "065#S2\n", ["065#S1"]),
    mark(B, 'test("an ATX heading start crossed', M + "067#S4\n", ["067#S2"]),
    mark(B, 'test("a definition crossed at the start', M + "068#S3\n", ["068#S1", "068#S2"]),
    mark(B, 'test("a raw HTML block crossed', M + "068#S4\n", ["068#S2"]),
    mark(B, 'test("a footnote definition crossed', M + "068#S3\n", ["068#S2"]),
    mark("test/page/runtimeRawCopy.test.ts", 'test("a selection only in interface chrome', M + "055#S2\n", ["059#S2"]),
    (R + "055.md", "(a copy with the source text of the shown render puts the Markdown on the clipboard and cancels the browser's copy; a copy before the text arrived, a collapsed selection, a selection outside the content and one in a text control stay native;",
     "(a copy with the source text of the shown render puts the Markdown on the clipboard and cancels the browser's copy; a copy before the text arrived, a collapsed selection, a selection outside the content and one in a text control stay native; a selection only in interface chrome, outside the content or in an old-side card stays the browser's copy;"),
    (R + "059.md", "(interface chrome inside a block is not part of the text an edge is placed in).",
     "(interface chrome inside a block is not part of the text an edge is placed in); test/page/runtimeRawCopy.test.ts (a selection in the old side of a card stays the browser's copy)."),
    (R + "060.md", "(a copy with the source text of the shown render puts the Markdown on the clipboard and cancels the browser's copy);",
     "(a copy with the source text of the shown render puts the Markdown on the clipboard and cancels the browser's copy; a copy event without clipboard data is left to the browser);"),
]
