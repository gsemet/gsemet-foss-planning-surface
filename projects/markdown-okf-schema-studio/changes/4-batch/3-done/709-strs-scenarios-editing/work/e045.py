M = "// @tests_req SwRS-MDOKFSTUDIO-EDIT-"
S = "test/session/paletteReq.requirements.test.ts"
T = "test/core/protocol/pageToHost.test.ts"
C = "test/core/mapping/mystTargets.test.ts"
I = "test/core/mapping/imageReference.test.ts"
P = "test/integration/mystPickers.test.ts"
EDITS = [
    (P, M + '107#S4\n' + M + '108#S3\n', M + '107#S4\n' + M + '108#S2\n' + M + '108#S3\n'),
    (C, 'test("documentTargets ignores labels in code fences', M + '107#S2\ntest("documentTargets ignores labels in code fences'),
    (I, 'test("relativeImageReference accepts Windows separators', M + '109#S4\ntest("relativeImageReference accepts Windows separators'),
    (I, 'test("isImageFileName accepts', M + '109#S4\ntest("isImageFileName accepts'),
    (T, M + '102#S4\ntest("T30: the list and pick messages', 'test("T30: the list and pick messages'),
    (T, """  for (const type of ["previewListTargets", "previewListCitations", "previewPickDocument", "previewPickImage"]) {
""", """  for (const type of [
    """ + M + """107#S5
    "previewListTargets",
    """ + M + """108#S6
    "previewListCitations",
    """ + M + """102#S4
    "previewPickDocument",
    """ + M + """109#S4
    "previewPickImage",
  ]) {
"""),
    (S, M + '108#S3\n' + M + '108#S5\ntest("the scan skips files', M + '108#S3\n' + M + '108#S5\n' + M + '108#S6\ntest("the scan skips files'),
    (S, M + '108#S4\n' + M + '108#S5\ntest("exactly 20', M + '108#S3\ntest("exactly 20'),
    (S, M + '108#S3\ntest("exactly 20', M + """108#S1
test("the scan reads the document's own folder before the rest of its workspace folder", async () => {
  const near = "/ws/docs/near.bib";
  const far = "/ws/other/far.bib";
  const { files, read } = bibFiles({
    [near]: { size: 5, text: "@book{close,\\n}\\n" },
    [far]: { size: 5, text: "@book{away,\\n}\\n" },
  });
  const workspace = {
    folderOf: () => ({ id: "ws", path: "/ws", name: "ws" }),
    findFiles: (query: { base: string }) => Promise.resolve(query.base === "/ws/docs" ? [near] : [far, near]),
  } as never;
  const result = await scanBibKeys(DOC, { files, workspace });
  assert.deepEqual(read, [near, far], "the file next to the document is read first, once");
  assert.deepEqual(result.items.map((item) => item.key), ["away", "close"]);
});

""" + M + """108#S3
test("exactly 20"""),
    (S, '// @tests_req SwRS-MDOKFSTUDIO-TRUST-013#S5\ntest("a label request for a stale preview', '// @tests_req SwRS-MDOKFSTUDIO-TRUST-013#S5\n' + M + '107#S5\ntest("a label request for a stale preview'),
    (S, '// @tests_req SwRS-MDOKFSTUDIO-TRUST-016#S3\ntest("every answer carries', '// @tests_req SwRS-MDOKFSTUDIO-TRUST-016#S3\n' + M + '107#S5\ntest("every answer carries'),
    (S, '// @tests_req SwRS-MDOKFSTUDIO-TRUST-001#S3\ntest("the citation list needs', '// @tests_req SwRS-MDOKFSTUDIO-TRUST-001#S3\n' + M + '108#S6\ntest("the citation list needs'),
    (S, """  assert.equal(answer.reason, CITATIONS_NEED_TRUST);
  assert.deepEqual(restrictedReads.scans, []);
""", """  assert.equal(answer.reason, CITATIONS_NEED_TRUST);
  assert.equal(answer.reason,
    "Listing citations searches the workspace for .bib files, which needs a trusted workspace folder that holds this file.");
  assert.deepEqual(restrictedReads.scans, []);
"""),
    (S, '// @tests_req SwRS-MDOKFSTUDIO-TRUST-013#S5\ntest("a citation request for a stale preview', '// @tests_req SwRS-MDOKFSTUDIO-TRUST-013#S5\n' + M + '108#S6\ntest("a citation request for a stale preview'),
    (S, """test("a citation scan that throws is answered with ok false and the message of the error", async () => {
  const answer = await setup({ bibFailure: new Error("search backend down") }).ask("previewListCitations");
  assert.equal(answer.ok, false);
  assert.equal(answer.reason, "search backend down");
""", M + """108#S6
test("a citation scan that throws is answered with ok false and the message of the error", async () => {
  const answer = await setup({ bibFailure: new Error("search backend down") }).ask("previewListCitations");
  assert.equal(answer.ok, false);
  assert.equal(answer.reason, "search backend down");
  const thrown = await setup({ bibFailure: "no search service" }).ask("previewListCitations");
  assert.deepEqual({ ok: thrown.ok, reason: thrown.reason }, { ok: false, reason: "no search service" });
"""),
    (S, "  bibFailure?: Error;\n", "  bibFailure?: unknown;\n"),
    (S, '// @tests_req SwRS-MDOKFSTUDIO-TRUST-003#S1\ntest("the image picker of a standalone', '// @tests_req SwRS-MDOKFSTUDIO-TRUST-003#S1\n' + M + '109#S4\ntest("the image picker of a standalone'),
]
