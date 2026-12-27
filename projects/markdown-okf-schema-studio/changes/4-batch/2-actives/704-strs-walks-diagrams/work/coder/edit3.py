import sys
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path)
    data = p.read_bytes().decode("utf-8")
    crlf = "\r\n" in data
    text = data.replace("\r\n", "\n")
    found = text.count(old)
    if found != count:
        sys.exit(f"{path}: expected {count} of {old[:80]!r}, found {found}")
    text = text.replace(old, new)
    p.write_bytes((text.replace("\n", "\r\n") if crlf else text).encode("utf-8"))

f = "test/page/modules/plantumlDiagram.test.ts"
sub(f, '''// @tests_req SwRS-MDOKFSTUDIO-DIAG-009#S2
// @tests_req SwRS-MDOKFSTUDIO-DIAG-009#S3
test("the same source''', '''// @tests_req SwRS-MDOKFSTUDIO-DIAG-009#S1
// @tests_req SwRS-MDOKFSTUDIO-DIAG-009#S2
// @tests_req SwRS-MDOKFSTUDIO-DIAG-009#S3
test("the same source''')
sub(f, '''  assert.deepEqual(calls[1], { lines: ["@startuml", "Alice -> Bob: hello", "@enduml"], dark: true });
  assert.equal(first.getAttribute("data-plantuml-dark"), "true");
});
''', '''  assert.deepEqual(calls[1], { lines: ["@startuml", "Alice -> Bob: hello", "@enduml"], dark: true });
  assert.equal(first.getAttribute("data-plantuml-dark"), "true");

  await renderer.render(first as unknown as HTMLElement, false);
  assert.equal(calls.length, 2, "the switch back to light shows the kept result");
  assert.match(first.querySelector("img")?.getAttribute("src") ?? "", /data-dark%3D%22false%22/u);
});
''')

sub(f, '''test("an engine failure shows its reason as plain text with the useJar hint"''', '''test("an engine failure shows its reason as plain text with the useJar hint"''')
p = Path(f)
text = p.read_bytes().decode("utf-8").replace("\r\n", "\n")
addition = '''// @tests_req SwRS-MDOKFSTUDIO-DIAG-003#S5
test("a PlantUML render that ends after a newer one of the same element leaves the newer picture", async () => {
  const doc = new FakeDocument();
  const element = diagram(doc, SEQUENCE);
  const runs: Array<(svg: string) => void> = [];
  const engine: PlantUmlRenderToString = (_lines, onSuccess) => { runs.push(onSuccess); };
  const renderer = createPlantUmlDiagramRenderer(engine);
  const nextTurn = (): Promise<void> => new Promise<void>((resolve) => setImmediate(resolve));
  const source = (): string => element.querySelector("img")?.getAttribute("src") ?? "";

  const light = renderer.render(element as unknown as HTMLElement, false);
  await nextTurn();
  runs[0]!("<svg>light</svg>");
  await light;
  const dark = renderer.render(element as unknown as HTMLElement, true);
  await nextTurn();
  assert.equal(runs.length, 2, "the dark render is running");
  // The theme switches back while the engine still draws: the kept light picture is shown at once.
  await renderer.render(element as unknown as HTMLElement, false);
  runs[1]!("<svg>dark</svg>");
  await dark;

  assert.match(source(), /light/u);
  assert.doesNotMatch(source(), /dark/u);
  assert.equal(element.getAttribute("data-plantuml-dark"), "false");
  assert.equal(element.getAttribute("data-render-state"), "rendered");
});

// @tests_req SwRS-MDOKFSTUDIO-DIAG-006#S5
test("engine output with a script and a link is shown as an image, so neither is part of the page", async () => {
  const doc = new FakeDocument();
  const element = diagram(doc, SEQUENCE);
  const svg = "<svg xmlns=\\"http://www.w3.org/2000/svg\\"><script>alert(1)</script><a href=\\"https://example.com\\"><text>Alice</text></a></svg>";
  const { engine } = fakeEngine(() => ({ svg }));
  await createPlantUmlDiagramRenderer(engine).render(element as unknown as HTMLElement, false);

  assert.equal(element.querySelectorAll("img").length, 1);
  assert.equal(element.querySelectorAll("script").length, 0);
  assert.equal(element.querySelectorAll("a").length, 0);
  const source = element.querySelector("img")?.getAttribute("src") ?? "";
  assert.ok(source.startsWith("data:image/svg+xml"), source.slice(0, 40));
  assert.ok(decodeURIComponent(source).includes("<script>"), "the script stays inside the picture, where it cannot run");
});

// @tests_req SwRS-MDOKFSTUDIO-DIAG-008#S5
test("an engine failure loses the Java class prefix, names an empty reason unknown and keeps a thrown message", async () => {
  const messageFor = async (engine: PlantUmlRenderToString): Promise<{ text: string; state: string | null }> => {
    const doc = new FakeDocument();
    const element = diagram(doc, SEQUENCE);
    await createPlantUmlDiagramRenderer(engine).render(element as unknown as HTMLElement, false);
    assert.equal(element.querySelectorAll("img").length, 0, "no picture");
    return {
      text: element.querySelector(".myst-plantuml-error")?.textContent ?? "",
      state: element.getAttribute("data-render-state"),
    };
  };
  const prefix = "The built-in PlantUML engine could not render this diagram: ";

  const classed = await messageFor(fakeEngine(() => ({ error: "java.lang.IllegalStateException: no layout" })).engine);
  assert.ok(classed.text.startsWith(`${prefix}no layout. `), classed.text);
  assert.match(classed.text, /markdownOkfSchemaStudio\\.plantuml\\.useJar/u);
  assert.equal(classed.state, "error");

  const empty = await messageFor(fakeEngine(() => ({ error: "" })).engine);
  assert.ok(empty.text.startsWith(`${prefix}unknown error. `), empty.text);

  const thrown = await messageFor(() => { throw new Error("the engine is broken"); });
  assert.ok(thrown.text.startsWith(`${prefix}the engine is broken. `), thrown.text);
  assert.equal(thrown.state, "error");
});

// @tests_req SwRS-MDOKFSTUDIO-DIAG-008#S6
test("a source over 1 MiB is not given to the engine; a source of exactly 1 MiB is", async () => {
  const mebibyte = 1024 * 1024;
  const sized = (length: number): string => `@startuml\\n${"'".repeat(length - "@startuml\\n\\n@enduml".length)}\\n@enduml`;
  const { engine, calls } = fakeEngine(() => ({ svg: "<svg/>" }));
  const renderer = createPlantUmlDiagramRenderer(engine);

  const doc = new FakeDocument();
  const over = diagram(doc, sized(mebibyte + 1));
  await renderer.render(over as unknown as HTMLElement, false);
  assert.equal(over.getAttribute("data-render-state"), "unavailable");
  assert.equal(over.querySelector(".myst-plantuml-error")?.textContent, "The PlantUML source exceeds the 1 MiB preview limit.");
  assert.equal(calls.length, 0);

  const exact = diagram(doc, sized(mebibyte));
  assert.equal(exact.textContent.length, mebibyte);
  await renderer.render(exact as unknown as HTMLElement, false);
  assert.equal(calls.length, 1);
  assert.equal(exact.getAttribute("data-render-state"), "rendered");
});

'''
marker = 'test("an engine failure shows its reason as plain text with the useJar hint"'
assert text.count(marker) == 1
text = text.replace(marker, addition + marker)
p.write_bytes(text.encode("utf-8"))

f = "test/core/render/mystFeatures.test.ts"
sub(f, '''// @tests_req SwRS-MDOKFSTUDIO-DIAG-006#S4
// @tests_req SwRS-MDOKFSTUDIO-DIAG-006#S6
test("PlantUML fences''', '''// @tests_req SwRS-MDOKFSTUDIO-DIAG-006#S2
test("a PlantUML body without a @startuml line is the diagram text as written", async () => {
  const body = "Alice -> Bob: hello\\nBob --> Alice";
  const result = await renderPreviewDocument({
    files: createNodeFileSystem(),
    document: inlineDocument(`\\`\\`\\`{plantuml}\\n${body}\\n\\`\\`\\``),
    workspaceRoot,
    requestId: 40,
    isWorkspaceTrusted: () => true,
  });
  const diagram = findElement(parseHtml(result.html), (element) => hasClass(element, "myst-plantuml-diagram"));
  assert.ok(diagram);
  assert.equal(textContent(diagram), body);
});

// @tests_req SwRS-MDOKFSTUDIO-DIAG-006#S4
// @tests_req SwRS-MDOKFSTUDIO-DIAG-006#S6
test("PlantUML fences''')

# The chart row the draw queue makes unreachable: the drawings run one at a time.
f = "test/page/modules/vegaPreview.test.ts"
p = Path(f)
text = p.read_bytes().decode("utf-8").replace("\r\n", "\n")
start = text.index("/**")
header = '''/**
 * The chart runtime of the page (`src/page/modules/vegaPreview.ts`), run as bundled in the fake
 * page with the chart mount replaced by one the test ends itself, so the test decides when a
 * drawing ends.
 */
'''
text = header + text[text.index('import assert'):]
begin = text.index("// @tests_req")
text = text[:begin] + '''// @tests_req SwRS-MDOKFSTUDIO-DIAG-003#S5
test("a theme change during a chart drawing is drawn after it, and the earlier drawing is kept", async () => {
  const document = new EntryDocument();
  const chart = document.diagram("myst-vega-diagram", "{\\"mark\\":\\"bar\\"}");
  let background = "#ffffff";
  const calls: Array<{ end(text: string): void }> = [];
  const run = runEntry(bundle, document, (name) => (name === "background-color" ? background : ""), { chartCalls: calls });
  const changeTheme = async (colour: string): Promise<void> => {
    background = colour;
    run.observers.forEach((notify) => notify());
    await run.settle();
  };

  await run.settle();
  await changeTheme("#101010");
  assert.equal(calls.length, 1, "the new theme is not drawn while the first drawing runs");
  calls[0]!.end("light");
  await run.settle();
  assert.equal(chart.textContent, "light", "the first drawing is shown until the new one ends");
  assert.equal(calls.length, 2, "then the new theme is drawn");
  calls[1]!.end("dark");
  await run.settle();
  assert.equal(chart.textContent, "dark");
  assert.equal(chart.dataset.renderState, "rendered");

  await changeTheme("#ffffff");
  assert.equal(calls.length, 2, "the earlier drawing was kept: it is not drawn again");
  assert.equal(chart.textContent, "light");
});
'''
p.write_bytes(text.encode("utf-8"))

f = "test/page/modules/mermaidPreviewEntry.test.ts"
sub(f, '''test("a Mermaid theme change during a drawing is drawn after that drawing ends"''', '''test("a Mermaid theme change during a drawing is drawn after that drawing ends"''')
p = Path(f)
text = p.read_bytes().decode("utf-8")
nl = "\r\n" if "\r\n" in text else "\n"
text = text.replace("\r\n", "\n")
marker = 'test("a Mermaid theme change during a drawing is drawn after that drawing ends"'
before = text[:text.index(marker)].rstrip("\n").split("\n")
print("lines before the Mermaid test:", before[-3:])
text = text.replace(marker, "// @tests_req SwRS-MDOKFSTUDIO-DIAG-003#S5\n" + marker)
p.write_bytes(text.replace("\n", nl).encode("utf-8"))

f = "requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-003.md"
sub(f, "| A chart is drawn, a newer theme replaces it while it runs | The result is cached and not shown |",
    "| A chart is being drawn and the theme changes | The newer drawing starts only after it ends (drawings run one at a time, so no chart result arrives for a replaced key); the earlier drawing is stored in the cache and shown, then the newer one replaces it |")
sub(f, "(a later theme is drawn only after the running pass ends; the replaced-key rule is tested on PlantUML and charts)",
    "(a later theme is drawn only after the running pass ends)")
