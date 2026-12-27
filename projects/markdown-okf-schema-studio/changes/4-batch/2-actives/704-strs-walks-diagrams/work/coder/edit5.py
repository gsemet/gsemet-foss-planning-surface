import io, sys

def sub(path, old, new, count=1):
    with io.open(path, encoding="utf-8", newline="") as f:
        text = f.read()
    crlf = "\r\n" in text
    body = text.replace("\r\n", "\n")
    if body.count(old) != count:
        sys.exit("%s: expected %d of %r, found %d" % (path, count, old[:80], body.count(old)))
    body = body.replace(old, new)
    if crlf:
        body = body.replace("\n", "\r\n")
    with io.open(path, "w", encoding="utf-8", newline="") as f:
        f.write(body)

# DIAG-007 S1, S2
sub("test/session/restrictedSettingsSession.test.ts",
    """// @tests_req SwRS-MDOKFSTUDIO-TRUST-020#S3
test("with no port and allowOutsideWorkspaceLinks off, the outside link stays blocked",""",
    """// @tests_req SwRS-MDOKFSTUDIO-DIAG-007#S1
// @tests_req SwRS-MDOKFSTUDIO-DIAG-007#S2
test("only the boolean true selects the JAR in a trusted workspace: every other value draws in the page and starts nothing", async () => {
  for (const [name, settings, engine, started] of [
    ["unset", { [JAR_PATH]: jar }, "builtin", 0],
    ["true", { [USE_JAR]: true, [JAR_PATH]: jar }, "jar", 1],
    ["the text true", { [USE_JAR]: "true", [JAR_PATH]: jar }, "builtin", 0],
    ["the number 1", { [USE_JAR]: 1, [JAR_PATH]: jar }, "builtin", 0],
  ] as const) {
    const run = await shownSession({ settings, body: DIAGRAM });
    try {
      await settle();
      assert.equal(run.manager.plantUml.engineFor(run.session), engine, name);
      assert.equal(run.runner.calls.length, started, `${name}: programs started`);
    } finally {
      run.cleanup();
    }
  }
});

// @tests_req SwRS-MDOKFSTUDIO-TRUST-020#S3
test("with no port and allowOutsideWorkspaceLinks off, the outside link stays blocked",""")

# DIAG-010 S2, S5
sub("test/page/modules/plantumlFileRequests.test.ts",
    """test("a malformed request is left alone and a non-string from is sent as null", () => {
  const { ask, posted } = page();
  const ignored = ask({ path: 5, from: null });
  assert.equal(ignored.detail.accepted, false);
  assert.equal(posted.length, 0);
  ask({ path: "a.puml", from: { evil: true } });
  assert.equal(posted[0]?.from, null);
});""",
    """// @tests_req SwRS-MDOKFSTUDIO-DIAG-010#S2
test("the host message carries from as the absolute path of the including file, and null for anything else", () => {
  const { ask, posted } = page();
  ask({ path: "a.puml", from: { evil: true } });
  ask({ path: "b.puml", from: 5 });
  ask({ path: "c.puml", from: "/docs/styles/common.puml" });
  ask({ path: "d.puml", from: null });
  assert.deepEqual(posted.map((message) => message.from), [null, null, "/docs/styles/common.puml", null]);
});

// @tests_req SwRS-MDOKFSTUDIO-DIAG-010#S5
test("a malformed include request is ignored: no host message, and it is not marked accepted", () => {
  const { ask, dispatch, posted } = page();
  const ignored = ask({ path: 5, from: null });
  assert.equal(ignored.detail.accepted, false);
  const unanswerable = { request: { path: "a.puml", from: null }, accepted: false };
  dispatch(unanswerable);
  assert.equal(unanswerable.accepted, false, "no respond function");
  const empty = { accepted: false, respond: () => assert.fail("nothing to answer") };
  dispatch(empty);
  assert.equal(empty.accepted, false, "no request object");
  dispatch(undefined);
  assert.equal(posted.length, 0);
});""")
sub("test/page/modules/plantumlFileRequests.test.ts",
    """  installPlantUmlFileRequests(document as unknown as Document, requests, 10000);
  const ask""",
    """  installPlantUmlFileRequests(document as unknown as Document, requests, 10000);
  const dispatch = (detail: unknown): void => {
    for (const listener of listeners.get(PLANTUML_FILE_REQUEST_EVENT) ?? []) listener({ detail });
  };
  const ask""")
sub("test/page/modules/plantumlFileRequests.test.ts",
    """    for (const listener of listeners.get(PLANTUML_FILE_REQUEST_EVENT) ?? []) listener({ detail });
    return { detail, answers };""",
    """    dispatch(detail);
    return { detail, answers };""")
sub("test/page/modules/plantumlFileRequests.test.ts",
    """  return { ask, posted, requests, expireTimers };""",
    """  return { ask, dispatch, posted, requests, expireTimers };""")

# DIAG-012 S5
sub("test/session/dependencyWatch.test.ts",
    """// @tests_req SwRS-MDOKFSTUDIO-WORK-055#S5
// @tests_req SwRS-MDOKFSTUDIO-WORK-023#S3
test(""",
    """// @tests_req SwRS-MDOKFSTUDIO-DIAG-012#S5
test("an include that changes while a block editor is open is told to the page once the editor closes", async () => {
  const run = includes();
  try {
    const told = () => run.posted.filter((message) => message.type === "previewPlantUmlIncludesChanged").length;
    const include = run.part("diagrams/part.puml");
    run.session.plantUml.includeWatch.remember(run.manager.canonicalPath(include));
    run.sync();
    run.session.edits.lock.openPageEditor("e1");
    run.emit("changed", include);
    await quiet();
    assert.equal(told(), 0, "the open editor keeps the message back");
    run.manager.edits.closePageEditor(run.session, "e1");
    await quiet();
    assert.equal(told(), 1);
  } finally {
    run.cleanup();
  }
});

// @tests_req SwRS-MDOKFSTUDIO-WORK-055#S5
// @tests_req SwRS-MDOKFSTUDIO-WORK-023#S3
test(""")

# DIAG-012 S2: the test asserts "nothing is remembered" for the refused file; its S3 marker named the other test's scenario.
sub("test/session/diagReq.plantuml.requirements.test.ts",
    """// @tests_req SwRS-MDOKFSTUDIO-DIAG-012#S1
// @tests_req SwRS-MDOKFSTUDIO-DIAG-012#S3
test("the host remembers""",
    """// @tests_req SwRS-MDOKFSTUDIO-DIAG-012#S1
// @tests_req SwRS-MDOKFSTUDIO-DIAG-012#S2
test("the host remembers""")
