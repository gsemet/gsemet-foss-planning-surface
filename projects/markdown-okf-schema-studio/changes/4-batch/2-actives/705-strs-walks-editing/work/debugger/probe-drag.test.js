// Debugger probe (CR-705): replays the EDIT-010 S1 drag on the built walk bench and reports the
// geometry and the selection. Run: node <this file> (the worktree's out/ must be built).
// PROBE_STYLES: JSON list of style objects set on the content, to move the layout away from this OS's.
const { test } = require("node:test");
const W = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-705";
const { openWalk } = require(`${W}/out/test/walks/bench.js`);

const CONTENT = "#sphinx-myst-preview-content";
const source = ["# Raw copy", "", "Intro with **bold** and a [link](https://example.com/page) here.", "",
  ":::{note} Heads up", "Paragraph before the table.", "", "| Name | Value |", "| ---- | ----- |",
  "| one  | first |", ":::", "", "Closing line.", "", "[ref]: https://example.com/ref", ""].join("\n");

const styles = JSON.parse(process.env.PROBE_STYLES || "[{}]");

for (const style of styles) {
  test(`drag ${JSON.stringify(style)}`, async (t) => {
    const walk = await openWalk(t, { files: { "raw-copy.md": source }, open: "raw-copy.md" });
    if (!walk) return;
    const page = walk.page;
    await page.locator(`${CONTENT} td`, { hasText: "first" }).waitFor();
    const root = page.locator(CONTENT);
    await root.evaluate((element, wanted) => Object.assign(element.style, wanted), style);
    const measure = () => root.evaluate((element) => {
      const origin = element.getBoundingClientRect();
      const at = (text, offset, side) => {
        const walker = document.createTreeWalker(element, NodeFilter.SHOW_TEXT);
        while (walker.nextNode()) {
          const node = walker.currentNode;
          const index = node.data.indexOf(text);
          if (index < 0) continue;
          const range = document.createRange();
          range.setStart(node, index + offset);
          range.setEnd(node, index + offset + 1);
          const box = range.getBoundingClientRect();
          return { x: (side === "left" ? box.left + 1 : box.right - 1) - origin.left,
            y: box.top + box.height / 2 - origin.top, glyph: box.width };
        }
        throw new Error(`no text ${text}`);
      };
      return { start: at("Paragraph before", 0, "left"), end: at("first", 4, "right") };
    });
    const ends = await measure();
    const corner = await root.boundingBox();
    const under = (x, y) => page.evaluate(([px, py]) => {
      const hit = document.elementFromPoint(px, py);
      const caret = document.caretRangeFromPoint(px, py);
      return `${hit?.tagName}.${hit?.className} "${(hit?.textContent ?? "").slice(0, 20)}" caret=${JSON.stringify(caret?.startContainer.textContent.slice(0, 20))}:${caret?.startOffset}`;
    }, [x, y]);
    const selection = () => page.evaluate(() => {
      const s = window.getSelection();
      const name = (n) => (n ? `${n.nodeName}(${JSON.stringify((n.textContent ?? "").slice(0, 16))})` : "none");
      return `anchor=${name(s.anchorNode)}:${s.anchorOffset} focus=${name(s.focusNode)}:${s.focusOffset}`;
    });
    const sx = corner.x + ends.start.x, sy = corner.y + ends.start.y;
    const ex = corner.x + ends.end.x, ey = corner.y + ends.end.y;
    console.log("start", sx, sy, "end", ex, ey, "glyph", ends.end.glyph);
    console.log("under end before:", await under(ex, ey));
    await page.mouse.move(sx, sy);
    await page.mouse.down();
    await page.mouse.move(ex, ey, { steps: 10 });
    console.log("under end held:", await under(ex, ey));
    console.log("selection held:", await selection());
    await page.mouse.up();
    console.log("selection up:  ", await selection());
    console.log("end measured again:", JSON.stringify(await measure()), "was", JSON.stringify(ends));
  });
}
