from pathlib import Path
f = Path("test/page/mermaidCompact.test.ts")
text = f.read_bytes().decode("utf-8").replace("\r\n", "\n")
addition = '''// @tests_req SwRS-MDOKFSTUDIO-DIAG-002#S5
test("a map keeps every edge label of its source, readable, in the dark theme and with no host colour", async (t) => {
  const source = fs.readFileSync(path.resolve(__dirname, "../../../test/visual/fixtures/06-mermaid-map.md"), "utf8");
  const expected = [...source.matchAll(/-\\.->\\|([^|]+)\\|/gu)].map((match) => match[1]!.trim()).sort();
  assert.equal(expected.length, 7, "the map labels seven edges");
  for (const themeId of ["dark", "fallback"]) {
    const opened = await openPreviewPage(source, {}, themeId, undefined, "mermaid");
    if (!opened) {
      t.skip("no Chromium can start here (run `just dev` to install it)");
      return;
    }
    try {
      const { page } = opened;
      await page.waitForFunction(() => document.querySelector<HTMLElement>(".myst-mermaid-diagram")?.dataset.renderState === "rendered",
        undefined, { timeout: 60_000 });
      const src = await page.locator("img.myst-mermaid-image").getAttribute("src") ?? "";
      const contrasts = await page.evaluate(measureEdgeLabelContrast, src);
      assert.deepEqual(contrasts.map((label) => label.label.trim()).sort(), expected, `${themeId}: the labels of the source`);
      for (const label of contrasts) {
        assert.ok(label.ratio >= 4.5,
          `${themeId}: "${label.label}" is ${label.ratio.toFixed(2)}:1, ${label.text} on ${label.background}`);
      }
    } finally {
      await opened.close();
    }
  }
});

'''
marker = "// @tests_req SwRS-MDOKFSTUDIO-DIAG-002#S8\ntest(\"a label is measured with no paragraph margin"
assert text.count(marker) == 1
text = text.replace(marker, addition + marker)
f.write_bytes(text.encode("utf-8"))
