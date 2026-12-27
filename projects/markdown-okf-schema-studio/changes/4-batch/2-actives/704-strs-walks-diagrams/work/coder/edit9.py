import io, sys

def sub(path, old, new, count=1):
    t = io.open(path, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in t else "\n"
    old = old.replace("\n", nl)
    new = new.replace("\n", nl)
    if t.count(old) != count:
        sys.exit(f"{path}: expected {count} of {old!r}, found {t.count(old)}")
    io.open(path, "w", encoding="utf-8", newline="").write(t.replace(old, new))

M = "// @tests_req SwRS-MDOKFSTUDIO-DIAG-"

def m(*ids, indent=""):
    return "".join(f"{indent}{M}{i}\n" for i in ids)

sub("test/page/rendererBridge.test.ts",
    m("003#S1", "003#S3", "009#S4", "009#S5"), m("003#S3"))
sub("test/page/modules/diagReq.pageDiagrams.requirements.test.ts",
    m("003#S1", "003#S6"), m("003#S6"))
sub("test/page/modules/mermaidPreviewEntry.test.ts",
    m("003#S1", "003#S3") + 'test("Mermaid element ids', m("003#S3") + 'test("Mermaid element ids')
sub("test/page/modules/mermaidCache.test.ts",
    m("003#S2") + 'test("PERF-07: a diagram already', m("003#S1") + 'test("PERF-07: a diagram already')
sub("test/page/modules/mermaidCache.test.ts",
    'test("PERF-07: a theme change or', m("003#S2") + 'test("PERF-07: a theme change or')
sub("test/integration/realInput/renderPatching.ts",
    m("003#S1", "003#S3", indent="    "), m("003#S3", indent="    "))

f = "test/page/modules/plantumlDiagram.test.ts"
sub(f, 'test("diagrams render one at a time,', m("009#S4") + 'test("diagrams render one at a time,')
sub(f, m("008#S2", "008#S3"), m("008#S2"))
sub(f, 'test("a diagram with a standard-library include', m("008#S1") + 'test("a diagram with a standard-library include')
sub(f, 'test("the loaders installed for the engine', m("008#S3") + 'test("the loaders installed for the engine')
sub(f, 'test("a local theme folder is refused', m("008#S3") + 'test("a local theme folder is refused')
sub(f, 'test("the engine\'s file loader refuses', m("008#S3") + 'test("the engine\'s file loader refuses')
sub(f, 'test("a URL or library directive inside', m("008#S4") + 'test("a URL or library directive inside')
# S4 also says the refusal is not kept: the fixed file is drawn at the next render.
sub(f, '''  const { renderer } = withIncludes({ "/docs/styles/c4.puml": "' C4 shapes\\n!include <C4/C4_Container>" });
  await renderer.render(element as unknown as HTMLElement, false);
''', '''  const files = { "/docs/styles/c4.puml": "' C4 shapes\\n!include <C4/C4_Container>" };
  const { renderer, runs } = withIncludes(files);
  const again = diagram(doc, "@startuml\\n!include styles/c4.puml\\n@enduml");
  await renderer.render(element as unknown as HTMLElement, false);
''')
sub(f, '''  assert.match(messageOf(element), /!include <C4\\/C4_Container> \\(line 2 of c4\\.puml\\)/u);
  assert.match(messageOf(element), /markdownOkfSchemaStudio\\.plantuml\\.useJar/u);
''', '''  assert.match(messageOf(element), /!include <C4\\/C4_Container> \\(line 2 of c4\\.puml\\)/u);
  assert.match(messageOf(element), /markdownOkfSchemaStudio\\.plantuml\\.useJar/u);

  files["/docs/styles/c4.puml"] = "participant Fixed";
  const before = runs.length;
  await renderer.render(again as unknown as HTMLElement, false);
  assert.equal(runs.length, before + 1, "the refusal is not kept");
  assert.match(svgOf(again), /participant Fixed/u);
''')

sub("test/page/diagramFileErrors.test.ts", m("008#S1", "033#S1"), m("008#S8", "033#S1"))
sub("test/visual/diagramFileScenarios.ts", M + "008#S1\n", M + "008#S8\n")
sub("test/visual/scenarioDefinitions2.ts", m("008#S3", "008#S4", indent="    "), m("008#S1", indent="    "))
sub("test/visual/scenarioDefinitions2.ts",
    M + '007#S7\n    id: "diagrams/v18', M + '007#S5\n    id: "diagrams/v18')
sub("test/core/configuration/settingsRegistry.test.ts", m("007#S7", "007#S8"), m("007#S8"))
sub("test/core/configuration/plantUmlConfiguration.test.ts",
    m("007#S4", "007#S6"), m("007#S1", "007#S2"))
sub("test/core/render/plantUmlEngine.test.ts",
    'for (const trusted of [true, false]) {\n  test(`the built-in PlantUML engine starts no process',
    m("007#S4") + 'for (const trusted of [true, false]) {\n  test(`the built-in PlantUML engine starts no process')
