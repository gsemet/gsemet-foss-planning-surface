M = "// @tests_req SwRS-MDOKFSTUDIO-EDIT-"
C = "test/core/mapping/rawCopy.test.ts"
EDITS = [
    (C, M + "057#S1\n" + M + "057#S2\ntest(\"a generated or included block is copied whole", M + "057#S1\ntest(\"a generated or included block is copied whole"),
    (C, "test(\"a registered kind's directive is copied whole", M + """057#S2
test("a diagram whose mapping holds only its first line ends at the closing fence of the source", async () => {
  const diagram = "```{mermaid}\\ngraph TD\\nA-->B\\n```";
  const source = ["Lead.", "", diagram, "", "Tail.", ""].join("\\n");
  const html = await previewHtml(source);
  const firstLineOnly = html.replace(/ data-(?:sphinx-source-)?end-line="6"/g, "");
  assert.notEqual(firstLineOnly, html, "the figure loses its last line");
  const page = pageOf(source, firstLineOnly);
  const isDiagram = (element: Parameters<typeof hasClass>[0]): boolean => hasClass(element, "myst-mermaid-diagram");
  assert.equal(copyRaw(page, { text: "Lead." }, { element: isDiagram, at: "after" }), "Lead.\\n\\n" + diagram);
});

test("a registered kind's directive is copied whole"""),
]
