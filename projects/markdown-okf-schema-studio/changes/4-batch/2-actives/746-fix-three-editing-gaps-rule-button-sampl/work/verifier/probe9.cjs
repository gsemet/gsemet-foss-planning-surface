// Verifier probe 9: real clicks around a horizontal rule on the built page, per block above it, at one zoom.
// `node --import ./scripts/register-myst-patches.mjs probe9.cjs <root> <zoom>`
const path = require("node:path");
const root = path.resolve(process.argv[2]);
const zoom = Number(process.argv[3]);
const load = (file) => require(path.join(root, "out", file));
const { buildPage, drawn, hintOver, openPage } = load("test/page/chromiumPage.js");
const { chromium } = require(require.resolve("playwright-core", { paths: [root] }));
const LEAD = "A line.\n\n".repeat(5);
const CASES = {
  paragraph: "Before the rule.",
  table: "| a |\n| - |\n| b |",
  admonition: ":::{note}\nIn a note.\n:::",
  figure: ":::{figure} missing.png\nA caption.\n:::",
  card: ":::{card} A card\nIts body.\n:::",
};
const TARGETS = ["left edge", "up", "down", "remove"];
(async () => {
  const browser = await chromium.launch();
  let bad = 0;
  try {
    for (const [name, block] of Object.entries(CASES)) {
      const body = `${LEAD}${block}\n\n---\n\nEnd.\n`;
      const lines = body.split("\n");
      const built = await buildPage(body);
      const fresh = async () => {
        const page = await openPage(browser, built);
        await page.evaluate((value) => {
          document.documentElement.style.setProperty("--vscode-editor-font-size", "14px");
          document.documentElement.style.setProperty("--sphinx-preview-zoom", String(value / 100));
          document.documentElement.setAttribute("data-sphinx-preview-zoom", String(value));
        }, zoom);
        await page.click("[data-sphinx-preview-edit-toggle]");
        await hintOver(page);
        await drawn(page);
        await page.locator("#sphinx-myst-preview-content > hr").evaluate((hr) => hr.scrollIntoView({ block: "center" }));
        await drawn(page);
        return page;
      };
      const geometry = (page) => page.evaluate(() => {
        const hr = document.querySelector("#sphinx-myst-preview-content > hr");
        let point = hr.previousElementSibling;
        while (!point.classList.contains("sphinx-preview-insert-point")) point = point.previousElementSibling;
        const box = (selector) => {
          const { left, right, top, bottom } = point.querySelector(selector).getBoundingClientRect();
          return { left, right, top, bottom };
        };
        const r = hr.getBoundingClientRect();
        return { rule: { left: r.left, top: r.top, bottom: r.bottom, height: r.height }, above: point.previousElementSibling.tagName,
          up: box('[data-sphinx-move="up"]'), down: box('[data-sphinx-move="down"]'), remove: box(".sphinx-preview-delete") };
      });
      // What one real click posts; the pointer first rests on `from`, as when a writer comes down from the bar.
      const click = async (at, from) => {
        const page = await fresh();
        const g = await geometry(page);
        if (from) { await page.mouse.move(...from(g)); await drawn(page); }
        await page.mouse.click(...at(g));
        await drawn(page);
        const messages = await page.evaluate(() => window.__posted.filter((m) => /previewEditOpen|Delete|Move/u.test(m.type)));
        await page.context().close();
        return { g, messages };
      };
      const centre = (b) => [(b.left + b.right) / 2, (b.top + b.bottom) / 2];
      const probe = await fresh();
      const g0 = await geometry(probe);
      await probe.context().close();
      const f = (v) => v.toFixed(2);
      console.log(`${name} (${g0.above}) zoom ${zoom}: rule box ${f(g0.rule.height)} px; bottoms relative to rule top: up ${f(g0.up.bottom - g0.rule.top)}, `
        + `down ${f(g0.down.bottom - g0.rule.top)}, remove ${f(g0.remove.bottom - g0.rule.top)}; remove.left - down.right ${f(g0.remove.left - g0.down.right)}`);
      const ruleLine = lines.indexOf("---") + 1;
      for (const target of TARGETS) {
        const x = (g) => (target === "left edge" ? g.rule.left + 0.5 : centre(g[target])[0]);
        const offsets = {
          "10px above line": (g) => (g.rule.top + g.rule.bottom) / 2 - 10,
          "top of zone +0.5": (g) => g.rule.top + 0.5,
        };
        const out = [];
        for (const [label, y] of Object.entries(offsets)) {
          const from = target === "left edge" ? undefined : (g) => centre(g[target]);
          const { g, messages } = await click((geo) => [x(geo), y(geo)], from);
          const ok = messages.length === 1 && messages[0].type === "previewEditOpen" && messages[0].line === ruleLine;
          const inZone = y(g) >= g.rule.top - 0.01;
          if (!ok && inZone) bad += 1;
          out.push(`${label}${inZone ? "" : " (above the zone)"} -> ${messages.map((m) => `${m.type}@${m.line ?? ""}`).join(",") || "nothing"}${ok ? "" : inZone ? " FAIL" : ""}`);
        }
        console.log(`  x ${target}: ${out.join("; ")}`);
      }
      const centres = [];
      for (const target of ["up", "down", "remove"]) {
        const { messages } = await click((g) => centre(g[target]));
        const want = target === "remove" ? "previewBlocksDelete" : "previewBlockMove";
        const ok = messages.length === 1 && messages[0].type === want;
        // A move that has nowhere to go posts nothing; the block above the first rule can always move up.
        if (!ok && target !== "down") bad += 1;
        centres.push(`${target} centre -> ${messages.map((m) => `${m.type} ${JSON.stringify(m.ranges ?? m.line ?? m.startLine ?? "")}`).join(",") || "nothing"}`);
      }
      console.log(`  ${centres.join("; ")}`);
    }
  } finally {
    await browser.close();
  }
  console.log(`zoom ${zoom}: failures ${bad}`);
})().catch((error) => { console.error(String(error.stack ?? error).slice(0, 1500)); process.exitCode = 1; });
