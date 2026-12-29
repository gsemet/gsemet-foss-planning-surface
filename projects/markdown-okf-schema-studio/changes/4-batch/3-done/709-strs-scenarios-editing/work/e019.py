F = "test/core/protocol/pageToHost.test.ts"
R = "// @tests_req SwRS-MDOKFSTUDIO-"
EDITS = [
(F, R + """EDIT-042#S2
// @tests_req SwRS-MDOKFSTUDIO-EDIT-042#S6
test("previewEditModeChanged""", R + """EDIT-042#S2
// @tests_req SwRS-MDOKFSTUDIO-EDIT-042#S3
// @tests_req SwRS-MDOKFSTUDIO-EDIT-042#S4
// @tests_req SwRS-MDOKFSTUDIO-EDIT-042#S5
// @tests_req SwRS-MDOKFSTUDIO-EDIT-042#S6
test("previewEditModeChanged"""),
(F, """  assert.equal(isRegisteredPreviewMessage({ ...save, flush: true }), true);""", """  assert.equal(isRegisteredPreviewMessage({ ...save, flush: true }), true);
  // Only the three edit messages take an insert point.
  assert.equal(isRegisteredPreviewMessage({ ...base, type: "previewScroll", line: 2 }), true);
  assert.equal(isRegisteredPreviewMessage({ ...base, type: "previewScroll", line: 2, insertAfterLine: 0 }), false);"""),
(F, R + """EDIT-020#S4
// @tests_req SwRS-MDOKFSTUDIO-EDIT-020#S5
// @tests_req SwRS-MDOKFSTUDIO-EDIT-042#S7
// @tests_req SwRS-MDOKFSTUDIO-EDIT-042#S10
test("previewBlockMove""", R + """EDIT-042#S7
test("previewBlockMove"""),
(F, R + """EDIT-042#S7
// @tests_req SwRS-MDOKFSTUDIO-EDIT-042#S9
test("T40""", R + """EDIT-042#S8
// @tests_req SwRS-MDOKFSTUDIO-EDIT-042#S9
// @tests_req SwRS-MDOKFSTUDIO-EDIT-042#S10
test("T40"""),
(F, R + """EDIT-112#S3
test("T1""", R + """EDIT-112#S5
test("T1"""),
(F, R + """EDIT-042#S4
// @tests_req SwRS-MDOKFSTUDIO-EDIT-042#S5
// @tests_req SwRS-MDOKFSTUDIO-FM-036#S2""", R + """FM-036#S2"""),
]
