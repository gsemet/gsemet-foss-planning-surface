import io, sys

def sub(path, old, new, count=1):
    with io.open(path, encoding="utf-8", newline="") as f:
        text = f.read()
    crlf = "\r\n" in text
    body = text.replace("\r\n", "\n")
    if body.count(old) != count:
        sys.exit("%s: expected %d of %r, found %d" % (path, count, old[:90], body.count(old)))
    body = body.replace(old, new)
    if crlf:
        body = body.replace("\n", "\r\n")
    with io.open(path, "w", encoding="utf-8", newline="") as f:
        f.write(body)

def m(*ids):
    return "".join("// @tests_req SwRS-MDOKFSTUDIO-%s\n" % i for i in ids)

def remark(path, name, old, new):
    """Replaces the markers above the test `name`."""
    sub(path, m(*old) + 'test("' + name, m(*new) + 'test("' + name)

INC = "test/core/render/plantUmlIncludes.test.ts"
remark(INC, "a top-level include resolves next to the document", [], ["DIAG-013#S1"])
sub(INC, """test("Restricted Mode serves only""", m("DIAG-013#S3") + """test("a library name, a URL and an empty name are refused without reading the disk", async () => {
  const { scope } = workspace();
  const unread = new Proxy({}, {
    get: (_target, name) => () => assert.fail(`the disk was read: ${String(name)}`),
  }) as never;
  for (const request of ["<C4/C4_Context>", "https://example.com/common.puml", "   "]) {
    assert.equal((await resolvePlantUmlInclude(unread, { path: request, from: null }, scope)).ok, false, request);
  }
});

""" + m("DIAG-013#S4") + """test("each kind of name that is not read has its own reason", async () => {
  const { scope } = workspace();
  const reasonOf = async (request: string): Promise<string> => {
    const answer = await resolvePlantUmlInclude(createNodeFileSystem(), { path: request, from: null }, scope);
    assert.equal(answer.ok, false, request);
    return answer.ok ? "" : answer.reason;
  };
  const unread = "is not a local file: the built-in PlantUML engine reads no URL and no standard library.";
  assert.equal(await reasonOf("<C4/C4_Context>"), `<C4/C4_Context> ${unread}`);
  assert.equal(await reasonOf("https://example.com/common.puml"), `https://example.com/common.puml ${unread}`);
  assert.equal(await reasonOf("   "), "The include names no file.");
  const absolute = ["/diagrams/a.puml", ...(process.platform === "win32" ? ["C:\\\\diagrams\\\\a.puml", "\\\\\\\\server\\\\share\\\\a.puml"] : [])];
  for (const request of absolute) {
    const reason = await reasonOf(request);
    assert.ok(reason.startsWith(`PlantUML file ${request} `), reason);
    assert.match(reason, /must be a relative path to a local file/u);
  }
});

test("Restricted Mode serves only""")
remark(INC, "a missing file is refused and watched", ["DIAG-012#S1", "DIAG-012#S8"], ["DIAG-012#S1", "DIAG-013#S6"])
sub(INC, """  assert.match(link.reason, /outside the folders the preview reads/u);
""", """  assert.match(link.reason, /outside the folders the preview reads/u);
  assert.equal(link.watch, undefined, "a link that leaves the folders is not watched");
""")
remark(INC, "the include watch remembers a bounded set of files", [], ["DIAG-012#S8"])

UML = "test/core/render/plantUmlFile.test.ts"
sub(UML, """async function render(text: string, options: { trusted?: boolean; resourceRoot?: string } = {}) {
  const { workspaceRoot, docs, root } = workspace();""", """async function render(
  text: string,
  options: { trusted?: boolean; resourceRoot?: string; space?: ReturnType<typeof workspace> } = {},
) {
  const { workspaceRoot, docs, root } = options.space ?? workspace();""")
sub(UML, """test("a missing diagram file shows a clear message, is reported and is watched for its creation", async () => {
  const { result, html, docs } = await render("```{uml} diagrams/later.puml\\n```\\n\\nAfter.\\n");""", m("DIAG-015#S5") + """test("a missing diagram file shows a clear message, is reported and is watched for its creation", async () => {
  const space = workspace();
  const text = "```{uml} diagrams/later.puml\\n```\\n\\nAfter.\\n";
  const { result, html, docs } = await render(text, { space });""")
sub(UML, """  assert.ok(result.stage.dependencies.includes(path.join(docs, "diagrams", "later.puml")));
});
""", """  assert.ok(result.stage.dependencies.includes(path.join(docs, "diagrams", "later.puml")));

  fs.writeFileSync(path.join(docs, "diagrams", "later.puml"), SEQUENCE);
  const created = await render(text, { space });
  assert.equal(diagrams(created.html).length, 1, "the next render draws the created file");
  assert.deepEqual(fileErrors(created.html), []);
});
""")
sub(UML, """test("a diagram file outside the bounds is refused like an {include}; Restricted Mode keeps to the document's folder", async () => {""", m("DIAG-015#S4") + """test("a diagram file outside the bounds is refused like an {include}; Restricted Mode keeps to the document's folder", async () => {
  // A refused file: its message in place of the diagram, and one warning for the directive's line.
  const refused = (rendered: Awaited<ReturnType<typeof render>>): void => {
    assert.equal(diagrams(rendered.html).length, 0);
    const message = fileErrors(rendered.html)[0] ?? "";
    assert.deepEqual(
      rendered.result.diagnostics.filter((diagnostic) => diagnostic.message === message).map((diagnostic) => [diagnostic.severity, diagnostic.line]),
      [["warning", 1]],
      message,
    );
  };""")
sub(UML, """  assert.equal(outside.result.stage.dependencies.length, 0, "a refused path outside the roots is not watched");
""", """  assert.equal(outside.result.stage.dependencies.length, 0, "a refused path outside the roots is not watched");
  refused(outside);

  const url = await render("```{uml} https://example.com/x.puml\\n```\\n");
  assert.match(fileErrors(url.html)[0] ?? "", /must be a relative path to a local file/u);
  refused(url);
""")
sub(UML, """  assert.match(fileErrors(absolute.html)[0] ?? "", /must be a relative path to a local file/u);
""", """  assert.match(fileErrors(absolute.html)[0] ?? "", /must be a relative path to a local file/u);
  refused(absolute);
""")
sub(UML, """  assert.match(fileErrors(restricted.html)[0] ?? "", /outside the folders the preview reads/u);
});""", """  assert.match(fileErrors(restricted.html)[0] ?? "", /outside the folders the preview reads/u);
  refused(restricted);
});""")

CONF = "test/core/configuration/plantUmlConfiguration.test.ts"
remark(CONF, "reads and trims the configured PlantUML JAR path", ["DIAG-016#S1", "DIAG-016#S3"], ["DIAG-016#S3"])
remark(CONF, "uses an empty path for non-string configuration values", [], ["DIAG-016#S3"])
sub(CONF, """  assert.deepEqual(configuration, DEFAULT_PLANTUML_CONFIGURATION);
});""", """  assert.deepEqual(configuration, DEFAULT_PLANTUML_CONFIGURATION);
  assert.deepEqual(readPlantUmlConfiguration({ get<T>(): T { return "   " as T; } }), DEFAULT_PLANTUML_CONFIGURATION,
    "spaces only read as empty: the plantuml command is used");
});""")

remark("test/core/render/diagramFileLimits.test.ts", "a .puml file over 1 MiB", ["DIAG-014#S2", "DIAG-016#S1"], ["DIAG-014#S2", "DIAG-018#S2"])
remark("test/core/render/plantUmlJarIncludes.test.ts", "a nested include and a computed include path are checked too", ["DIAG-016#S2", "DIAG-048#S1"], ["DIAG-048#S1"])

RND = "test/core/render/plantUmlRenderer.test.ts"
remark(RND, "renders PlantUML through the configured external JAR", ["DIAG-016#S1", "DIAG-019#S6"],
       ["DIAG-016#S1", "DIAG-016#S5", "DIAG-016#S6", "DIAG-017#S1", "DIAG-019#S6"])
sub(RND, """<svg xmlns="http://www.w3.org/2000/svg"><rect /></svg>\\n`));""", """<svg xmlns="http://www.w3.org/2000/svg"><rect /></svg>\\nPlantUML done\\n`));""")
remark(RND, "uses the PATH executable when no JAR is configured", ["DIAG-017#S2", "DIAG-017#S3"], ["DIAG-016#S4", "DIAG-017#S2"])
sub(RND, """    const invalid = await renderPlantUmlDiagrams(diagramHtml(), {
      workspaceRoot: workspace.root,
      trusted: true,
      jarPath: path.join(workspace.root, "missing.jar"),
      ...hostOf(runner),
    });
    assert.equal(invalid.diagrams[0]?.status, "error");
    assert.match(invalid.diagrams[0]?.message ?? "", /could not be found/u);
""", """    const missingJar = path.join(workspace.root, "missing.jar");
    const invalid = await renderPlantUmlDiagrams(diagramHtml() + diagramHtml("@startuml\\nBob -> Alice\\n@enduml"), {
      workspaceRoot: workspace.root,
      trusted: true,
      jarPath: missingJar,
      ...hostOf(runner),
    });
    const notFound = `The PlantUML JAR could not be found: ${missingJar}`;
    assert.deepEqual(invalid.diagrams.map((diagram) => diagram.status), ["error", "error"]);
    for (const diagram of invalid.diagrams) {
      assert.ok(diagram.message?.includes("could not be found") && diagram.message.includes(missingJar), diagram.message ?? notFound);
    }
""")
remark(RND, "a JAR path that is a folder is refused", ["DIAG-017#S2", "DIAG-017#S3"], ["DIAG-017#S3"])
sub(RND, """    const result = await renderPlantUmlDiagrams(diagramHtml(), {
      workspaceRoot: workspace.root,
      trusted: true,
      jarPath: workspace.root,
      ...hostOf(runner),
    });
    assert.equal(result.diagrams[0]?.status, "error");
    assert.match(result.diagrams[0]?.message ?? "", /is not a file/u);
""", """    const result = await renderPlantUmlDiagrams(diagramHtml() + diagramHtml("@startuml\\nBob -> Alice\\n@enduml"), {
      workspaceRoot: workspace.root,
      trusted: true,
      jarPath: workspace.root,
      ...hostOf(runner),
    });
    assert.deepEqual(result.diagrams.map((diagram) => diagram.status), ["error", "error"]);
    for (const diagram of result.diagrams) {
      assert.match(diagram.message ?? "", /is not a file/u);
      assert.ok(diagram.message?.includes(workspace.root), diagram.message);
    }
""")
remark(RND, "returns diagnostics for PlantUML process failures", [], ["DIAG-017#S6"])
sub(RND, """    assert.match(signalled.diagrams[0]?.message ?? "", /exited with signal SIGKILL: killed/u);
  });
});""", """    assert.match(signalled.diagrams[0]?.message ?? "", /exited with signal SIGKILL: killed/u);

    answers.push(exited("", 2, ""), exited('<svg xmlns="http://www.w3.org/2000/svg"><rect />'));
    const silent = await render(workspace, runner, { source: "silent" });
    assert.equal(silent.diagrams[0]?.message, "PlantUML exited with code 2: PlantUML returned no diagnostic.");
    const unclosed = await render(workspace, runner, { source: "unclosed" });
    assert.equal(unclosed.diagrams[0]?.status, "error");
    assert.match(unclosed.diagrams[0]?.message ?? "", /did not return SVG output\\./u);
  });
});""")
remark(RND, "cancels an active PlantUML process", [], ["DIAG-018#S5"])
remark(RND, "a render canceled before it starts runs no process", [], ["DIAG-018#S6"])
remark(RND, "asks the runner to stop a program past 8 MiB", ["DIAG-018#S2", "DIAG-018#S3"], ["DIAG-018#S3"])
remark(RND, "a program stopped at the timeout gives a clear diagnostic", [], ["DIAG-018#S4"])
remark(RND, "the JAR and the PATH command run under the allowlist", ["DIAG-016#S2", "DIAG-016#S3"], ["DIAG-016#S1", "DIAG-016#S2"])
remark(RND, "java is taken from JAVA_HOME when it holds a binary", ["DIAG-016#S2", "DIAG-016#S3"], ["DIAG-016#S1"])

RUN = "test/node-services/processRunner.test.ts"
remark(RUN, "settles once when the program ends at the moment it is stopped", [], ["DIAG-018#S6", "DIAG-018#S8"])
remark(RUN, "the timeout stops the program", [], ["DIAG-018#S4"])
remark(RUN, "a timeout kills the whole process group", ["DIAG-016#S8"], ["DIAG-018#S4"])
remark(RUN, "an abort kills the whole process group", ["DIAG-016#S8"], ["DIAG-018#S5"])
remark(RUN, "a program that exits without reading its input does not fail the run", [], ["DIAG-018#S7"])
remark(RUN, "decodes a multibyte character split across chunks", [], ["DIAG-016#S6"])
remark(RUN, "stops a program that writes more than maxStdoutBytes", ["DIAG-018#S4", "DIAG-018#S5"], ["DIAG-018#S3"])
sub(RUN, m("DIAG-016#S6") + 'test("decodes', m("DIAG-018#S7") + """test("a diagram whose program exits without reading it shows a failure, with a warning and no uncaught error", async () => {
  // Node stands for the program: it refuses the arguments of PlantUML and never reads its input.
  const result = await renderPlantUmlDiagrams(
    `<div class="myst-plantuml-diagram" data-line="2">${"x".repeat(1024 * 1024)}</div>`,
    { ...hostOf(runner), workspaceRoot: path.dirname(process.execPath), trusted: true, executablePath: process.execPath },
  );
  assert.equal(result.diagrams[0]?.status, "error");
  assert.match(result.diagrams[0]?.message ?? "", /^PlantUML exited with code \\d+: /u);
  assert.equal(result.diagnostics[0]?.severity, "warning");
});

""" + m("DIAG-016#S6") + 'test("decodes')

JREQ = "test/core/render/diagReq.jar.requirements.test.ts"
remark(JREQ, "a run that rejects is reported on the diagram", ["DIAG-017#S5", "DIAG-017#S8"], ["DIAG-017#S5"])
remark(JREQ, "a missing java is reported like a missing command", [], ["DIAG-017#S5"])
remark(JREQ, "a diagram text over 1 MiB is refused", ["DIAG-018#S2", "DIAG-018#S8"], ["DIAG-018#S2"])
remark(JREQ, "a JAR process that ends on a signal", ["DIAG-017#S2", "DIAG-017#S3"], ["DIAG-017#S6"])

remark("test/core/render/plantUmlEngine.test.ts", "the jar engine on a host without a process runner", ["DIAG-017#S2", "DIAG-017#S8"], ["DIAG-017#S8"])
remark("test/session/diagReq.plantuml.requirements.test.ts", "each failing JAR diagram is also a plantuml-render warning", ["DIAG-017#S2", "DIAG-017#S7"], ["DIAG-017#S7"])

CACHE = "test/core/render/plantUmlCache.test.ts"
remark(CACHE, "a second render of the same source starts no process", ["DIAG-018#S4", "DIAG-018#S6"], ["DIAG-047#S1"])
sub(CACHE, """    await renderPlantUmlDiagrams(html(include), options);
    await renderPlantUmlDiagrams(html(include), options);
    assert.equal(runner.calls.length, 5);
""", """    await renderPlantUmlDiagrams(html(include), options);
    await renderPlantUmlDiagrams(html(include), options);
    assert.equal(runner.calls.length, 5);
    for (const directive of ["!import library", "!theme plain", "!pragma layout smetana", '%getenv("HOME")']) {
      const reading = `@startuml\\n${directive}\\nA -> B\\n@enduml`;
      const before = runner.calls.length;
      await renderPlantUmlDiagrams(html(reading), options);
      await renderPlantUmlDiagrams(html(reading), options);
      assert.equal(runner.calls.length, before + 2, `${directive} is never reused`);
    }
""")
remark(CACHE, "at most two PlantUML processes run at once", ["DIAG-018#S6", "DIAG-018#S8"], ["DIAG-016#S8"])
