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

f = "test/page/modules/mermaidPreviewEntry.test.ts"
sub(f, '''// @tests_req SwRS-MDOKFSTUDIO-DIAG-003#S2
test("a drawing of another type than Sankey''', '''// @tests_req SwRS-MDOKFSTUDIO-DIAG-001#S5
// @tests_req SwRS-MDOKFSTUDIO-DIAG-003#S2
test("a drawing of another type than Sankey''')
sub(f, '''// @tests_req SwRS-MDOKFSTUDIO-DIAG-003#S1
// @tests_req SwRS-MDOKFSTUDIO-DIAG-003#S3
test("Mermaid element ids never repeat''', '''// @tests_req SwRS-MDOKFSTUDIO-DIAG-001#S2
test("the page draws nothing in an empty Mermaid diagram and shows no message", async () => {
  const { page, diagrams } = openPage([""]);
  await page.run.settle();
  assert.equal(page.calls.length, 0, "Mermaid is not asked to draw an empty text");
  assert.equal(diagrams[0]!.querySelector("img"), null);
  assert.equal(diagrams[0]!.querySelector(".myst-mermaid-error"), null);
  assert.equal(diagrams[0]!.textContent, "");
});

// @tests_req SwRS-MDOKFSTUDIO-DIAG-003#S1
// @tests_req SwRS-MDOKFSTUDIO-DIAG-003#S3
test("Mermaid element ids never repeat''')

f = "test/core/render/mystFeatures.test.ts"
sub(f, '''// @tests_req SwRS-MDOKFSTUDIO-DIAG-006#S4
// @tests_req SwRS-MDOKFSTUDIO-DIAG-006#S6
test("PlantUML fences''', '''// @tests_req SwRS-MDOKFSTUDIO-DIAG-001#S2
test("an empty Mermaid fence still produces a figure with an empty diagram element", async () => {
  const result = await renderPreviewDocument({
    files: createNodeFileSystem(),
    document: inlineDocument("```mermaid\\n```"),
    workspaceRoot,
    requestId: 39,
    isWorkspaceTrusted: () => true,
  });
  const figure = findElement(parseHtml(result.html), (element) => hasClass(element, "myst-mermaid-figure"));
  assert.ok(figure, "the figure is produced");
  const diagram = findElement(result.html ? parseHtml(result.html) : figure, (element) => hasClass(element, "myst-mermaid-diagram"));
  assert.ok(diagram);
  assert.equal(textContent(diagram), "");
  assert.equal(result.diagnostics.length, 0);
});

// @tests_req SwRS-MDOKFSTUDIO-DIAG-006#S4
// @tests_req SwRS-MDOKFSTUDIO-DIAG-006#S6
test("PlantUML fences''')
sub(f, '''  const diagram = findElement(result.html ? parseHtml(result.html) : figure, (element) => hasClass(element, "myst-mermaid-diagram"));
''', '''  const diagram = findElement(figure, (element) => hasClass(element, "myst-mermaid-diagram"));
''')

f = "test/build/bundleSplit.test.ts"
sub(f, '''// @tests_req SwRS-MDOKFSTUDIO-DIAG-001#S2
// @tests_req SwRS-MDOKFSTUDIO-DIAG-046#S1
test("the Mermaid renderer''', '''// @tests_req SwRS-MDOKFSTUDIO-DIAG-028#S3
test("the Mermaid renderer''')

f = "test/visual/scenarioDefinitions2.ts"
sub(f, '''    // @tests_req SwRS-MDOKFSTUDIO-DIAG-001#S2
    // @tests_req SwRS-MDOKFSTUDIO-DIAG-046#S1
    id: "diagrams/v17''', '''    id: "diagrams/v17''')

f = "test/core/preview/previewStyles.test.ts"
sub(f, '''// @tests_req SwRS-MDOKFSTUDIO-DIAG-001#S2
// @tests_req SwRS-MDOKFSTUDIO-DIAG-001#S5
test("Mermaid diagrams keep''', '''// @tests_req SwRS-MDOKFSTUDIO-DIAG-001#S6
test("Mermaid diagrams keep''')

f = "test/page/mermaidCompact.test.ts"
text = Path(f).read_bytes().decode("utf-8").replace("\r\n", "\n")
addition = '''
// @tests_req SwRS-MDOKFSTUDIO-DIAG-001#S6
test("a picture wider than the column is shown at the column width, a narrower one keeps its size and is centred", async (t) => {
  const wide = ["flowchart LR", ...Array.from({ length: 16 }, (_, index) => `  N${index}[Station number ${index}] --> N${index + 1}[Station number ${index + 1}]`)].join("\\n");
  const source = [markdownOf("flowchart TD\\n  A --> B"), "```mermaid", wide, "```", ""].join("\\n");
  const opened = await openPreviewPage(source, {}, "light", undefined, "mermaid");
  if (!opened) {
    t.skip("no Chromium can start here (run `just dev` to install it)");
    return;
  }
  try {
    const { page } = opened;
    await page.waitForFunction(() => document.querySelectorAll(".myst-mermaid-diagram[data-render-state='rendered']").length === 2
      && [...document.querySelectorAll<HTMLImageElement>("img.myst-mermaid-image")].every((image) => image.complete),
    undefined, { timeout: 60_000 });
    const [narrow, broad] = await page.locator("img.myst-mermaid-image").evaluateAll((images) => images.map((element) => {
      const image = element as HTMLImageElement;
      const box = image.getBoundingClientRect();
      const column = image.parentElement!.getBoundingClientRect();
      return {
        width: box.width, height: box.height, column: column.width,
        givenWidth: Number(image.getAttribute("width")), drawnRatio: image.naturalWidth / image.naturalHeight,
        before: box.left - column.left, after: column.right - box.right,
      };
    }));
    assert.ok(broad!.givenWidth > broad!.column, `the wide picture is wider than the column: ${broad!.givenWidth}px against ${broad!.column}px`);
    assert.ok(Math.abs(broad!.width - broad!.column) <= 1, `it is shown at the column width: ${broad!.width}px of ${broad!.column}px`);
    assert.ok(Math.abs(broad!.width / broad!.height / broad!.drawnRatio - 1) < 0.02,
      `its height is scaled in proportion: ${broad!.width}x${broad!.height}`);
    assert.ok(narrow!.givenWidth < narrow!.column, `the narrow picture is narrower than the column: ${narrow!.givenWidth}px`);
    assert.ok(Math.abs(narrow!.width - narrow!.givenWidth) <= 1, `it is not enlarged: ${narrow!.width}px for ${narrow!.givenWidth}px`);
    assert.ok(Math.abs(narrow!.before - narrow!.after) <= 1, `it is centred: ${narrow!.before}px before, ${narrow!.after}px after`);
  } finally {
    await opened.close();
  }
});
'''
marker = "// @tests_req SwRS-MDOKFSTUDIO-DIAG-002#S8\ntest(\"a label is measured with no paragraph margin"
assert text.count(marker) == 1
text = text.replace(marker, addition.lstrip("\n") + "\n" + marker)
Path(f).write_bytes(text.encode("utf-8"))
