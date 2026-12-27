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
    sub(path, m(*old) + 'test("' + name, m(*new) + 'test("' + name)

RND = "test/core/render/plantUmlRenderer.test.ts"
remark(RND, "renders PlantUML through the configured external JAR",
       ["DIAG-016#S1", "DIAG-016#S5", "DIAG-016#S6", "DIAG-017#S1", "DIAG-019#S6"],
       ["DIAG-016#S1", "DIAG-016#S5", "DIAG-016#S6", "DIAG-017#S1"])
remark(RND, "an injected picture takes its element", ["DIAG-019#S1", "DIAG-034#S4"], ["DIAG-019#S2", "DIAG-034#S4"])
sub(RND, """  assert.match(injected, /<p class="myst-plantuml-error myst-diagram-error">Syntax Error<\\/p>/u);
});""", """  assert.match(injected, /<p class="myst-plantuml-error myst-diagram-error">Syntax Error<\\/p>/u);
  assert.deepEqual([...injected.matchAll(/data-render-state="([a-z]+)"/gu)].map((match) => match[1]), ["rendered", "rendered", "error"]);
  const unavailable = injectPlantUmlDiagrams(plain, [{ status: "unavailable", message: "No host." }]);
  assert.match(unavailable, /data-render-state="unavailable"[^>]*><p class="myst-plantuml-error myst-diagram-error">No host\\.<\\/p>/u);
});""")

FJ = "test/core/render/diagramFileJar.test.ts"
remark(FJ, "the JAR picture of a .puml file takes the directive", ["DIAG-019#S1", "DIAG-034#S4", "DIAG-033#S1"], ["DIAG-019#S2", "DIAG-034#S4", "DIAG-033#S1"])
remark(FJ, "the JAR picture of a .puml file with no alternative", ["DIAG-019#S1", "DIAG-034#S4"], ["DIAG-019#S2", "DIAG-034#S4"])

JREQ = "test/core/render/diagReq.jar.requirements.test.ts"
sub(JREQ, m("DIAG-016#S8") + 'test("the JAR pipeline runs one process', m("DIAG-019#S4") + """test("a failing diagram leaves the other pictures alone, and each failing one says its own message", async () => {
  const { root, jarPath } = workspace();
  clearPlantUmlCacheForTests();
  const runner = scripted((input) => input.startsWith("bad") ? exited("", 1, `${input} failed`) : exited(svgFor(input)));
  const options = { jarPath, workspaceRoot: root, trusted: true, ...hostOf(runner) };

  const one = await renderPlantUmlDiagrams(figure("a", 1) + figure("bad b", 2) + figure("c", 3), options);
  assert.deepEqual(one.diagrams.map((item) => [item.status, item.svg ?? item.message]), [
    ["rendered", svgFor("a")],
    ["error", "PlantUML exited with code 1: bad b failed"],
    ["rendered", svgFor("c")],
  ]);

  const all = await renderPlantUmlDiagrams(figure("bad d", 1) + figure("bad e", 2) + figure("bad f", 3), options);
  assert.deepEqual(all.diagrams.map((item) => item.message), ["d", "e", "f"].map((name) => `PlantUML exited with code 1: bad ${name} failed`));
});

""" + m("DIAG-016#S8") + 'test("the JAR pipeline runs one process')

remark("test/core/preview/contentPatch.test.ts", "T34: injecting PlantUML diagrams into a page keeps its shell key",
       ["DIAG-019#S2", "DIAG-019#S4"], ["DIAG-019#S5"])

SES = "test/session/diagReq.plantuml.requirements.test.ts"
sub(SES, """  return { controller: new PlantUmlController(manager as never), preview, result, set };
}""", """  return { controller: new PlantUmlController(manager as never), preview, result, set, rendering: manager.rendering };
}""")
sub(SES, """  set: Array<{ html: string; diagnostics: Array<Record<string, unknown>> }>;
} {""", """  set: Array<{ html: string; diagnostics: Array<Record<string, unknown>> }>;
  rendering: object;
} {""")
sub(SES, m("DIAG-012#S3") + 'test("an include request is refused', m("DIAG-019#S5") + """test("JAR results reach a ready page as a content patch, and otherwise as the whole page", async () => {
  const root = fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(), "diag-req-apply-")));
  try {
    const rendered = await renderDocument(root, path.join(root, "doc.md"), "```plantuml\\n@startuml\\nA -> B\\n@enduml\\n```\\n");
    const picture = { diagrams: [{ status: "rendered", svg: "<svg></svg>" }], diagnostics: [] as unknown[] };
    const apply = (options: { incremental?: boolean; ready?: number; html?: string; answer?: typeof picture } = {}) => {
      const fixture = applyFixture(true);
      const patches: Array<{ contentHtml: string }> = [];
      Object.assign(fixture.rendering, {
        clearPendingOverlay: () => undefined,
        postContentPatch: (_preview: unknown, _from: unknown, _to: unknown, patch: { contentHtml: string }) => patches.push(patch),
      });
      Object.assign(fixture.preview.configuration, { incrementalUpdates: options.incremental ?? true });
      fixture.preview.page.readyRequestId = options.ready ?? 9;
      fixture.preview.webview.html = options.html ?? rendered.html;
      applyOf(fixture.controller).call(fixture.controller, fixture.preview, fixture.result, 1, options.answer ?? picture);
      return { patches: patches.length, pages: fixture.set.length, patched: patches[0]?.contentHtml ?? "" };
    };
    const outcome = (options: Parameters<typeof apply>[0]) => {
      const { patches, pages } = apply(options);
      return { patches, pages };
    };

    assert.deepEqual(outcome({}), { patches: 1, pages: 0 }, "a ready page takes the diagrams in place");
    assert.match(apply().patched, /myst-plantuml-image/u);
    const tooMany = Array.from({ length: 501 }, (_, line) => ({ message: "boom", severity: "warning", line }));
    assert.deepEqual(outcome({ answer: { ...picture, diagnostics: tooMany } }), { patches: 0, pages: 1 }, "status lines that do not fit a patch");
    assert.deepEqual(outcome({ incremental: false }), { patches: 0, pages: 1 });
    assert.deepEqual(outcome({ ready: 8 }), { patches: 0, pages: 1 }, "a page not ready for the stage");
    const bare = '<html><body><div class="myst-diagram myst-plantuml-diagram">A</div></body></html>';
    assert.deepEqual(outcome({ html: bare }), { patches: 0, pages: 1 }, "no content patch can be planned");
    assert.deepEqual(outcome({ html: "<html><body><p>x</p></body></html>" }), { patches: 0, pages: 0 }, "nothing changes and nothing to say");
  } finally {
    fs.rmSync(root, { recursive: true, force: true });
  }
});

""" + m("DIAG-012#S3") + 'test("an include request is refused')
