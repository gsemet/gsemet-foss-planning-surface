// Debugger probe (CR-705): a drag that ends in a cell's top padding, above the text line, under each
// Blink editing behaviour (--blink-settings=editingBehaviorType=N). Run: node <this file>
const W = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-705";
const { chromium } = require(`${W}/node_modules/playwright-core`);

(async () => {
  for (const args of [[], ["--blink-settings=editingBehaviorType=1"], ["--blink-settings=editingBehaviorType=2"]]) {
    const browser = await chromium.launch({ args });
    const page = await browser.newPage();
    await page.setContent(`<style>td{padding:12px;border:1px solid;font:16px sans-serif}</style>
      <p>Paragraph before the table.</p><table><tr><td>one</td><td id="c">first</td></tr></table>`);
    const at = await page.evaluate(() => {
      const range = document.createRange();
      range.selectNodeContents(document.getElementById("c"));
      const line = range.getBoundingClientRect();
      const p = document.querySelector("p").getBoundingClientRect();
      return { sx: p.left + 1, sy: p.top + p.height / 2, ex: line.right - 1, middle: line.top + line.height / 2, top: line.top };
    });
    for (const [where, y] of [["on the line", at.middle], ["8 px above the line", at.top - 8]]) {
      await page.evaluate(() => getSelection().removeAllRanges());
      await page.mouse.move(at.sx, at.sy);
      await page.mouse.down();
      await page.mouse.move(at.ex, y, { steps: 10 });
      await page.mouse.up();
      const end = await page.evaluate(() => { const s = getSelection(); return `${JSON.stringify(s.focusNode.textContent)}:${s.focusOffset}`; });
      console.log(args[0] ?? "default", "|", where, "| focus", end);
    }
    await browser.close();
  }
})();
