S = "test/session/blockReq.requirements.test.ts"
P = "test/page/blockReq.requirements.test.ts"
R = "// @tests_req SwRS-MDOKFSTUDIO-"
EDITS = [
(S, """test("a restricted-reads preview opens, saves and cancels a block like a writable one", async () => {""", R + """EDIT-034#S1
test("a restricted-reads preview opens, saves and cancels a block like a writable one", async () => {"""),
(S, R + """EDIT-031#S1
test("the first autosave""", R + """EDIT-031#S1
// @tests_req SwRS-MDOKFSTUDIO-EDIT-034#S1
test("the first autosave"""),
(P, """test("a refused save keeps the typed text and lets the next input save again", () => {""", R + """EDIT-034#S7
test("a refused save keeps the typed text and lets the next input save again", () => {"""),
]
