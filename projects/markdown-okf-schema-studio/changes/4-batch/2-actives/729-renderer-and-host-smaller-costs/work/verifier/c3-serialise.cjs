// usage: node --import ./scripts/register-myst-patches.mjs c3-serialise.cjs <headRoot> <baseRoot>
// How often each element of each eligible block is serialised (its attributes read by contentOf) per layout pass.
const fs = require("node:fs");
const path = require("node:path");
const [head, base] = process.argv.slice(2);
const load = (root, f) => require(path.resolve(root, "out/test/page", f));
const wideRow = (n, f) => `| ${Array.from({ length: n }, (_, i) => f(i)).join(" | ")} |`;
const table = (name, n) => [wideRow(n, (i) => `${name} column ${i}`), wideRow(n, () => "---"), wideRow(n, (i) => `\`${name}_long_identifier_${i}\``)].join("\n");
const code = (w) => `\`\`\`text\n${"a_line_of_code_much_wider_than_the_column ".repeat(w)}\n\`\`\``;
const tail = Array.from({ length: 30 }, (_, i) => `Closing paragraph ${i}.`).join("\n\n");
const source = ["# Title", "Intro.", table("first", 9), "Between.", table("narrow", 2), "More.", code(3), "Short.", code(1),
  "![one](a.png) ![two](b.png)", ":::{figure} b.png\nA caption.\n:::", "![wide](b.png)", table("last", 7), tail].join("\n\n") + "\n";

(async () => {
  for (const [name, root] of [["base", base], ["head", head]]) {
    const h = load(root, "chromiumPage.js");
    const { png } = load(root, "pngFixture.js");
    const folder = await h.buildPage("A folder for the pictures.\n");
    fs.writeFileSync(path.join(path.dirname(folder), "a.png"), png(300, 100));
    fs.writeFileSync(path.join(path.dirname(folder), "b.png"), png(1500, 100));
    const pagePath = await h.buildPage(source, undefined, folder);
    const browser = await h.launch({ skip: (m) => { throw new Error(m); } });
    const page = await h.openPage(browser, pagePath);
    await page.evaluate(() => {
      const reads = new Map();
      window.__reads = reads;
      const get = Object.getOwnPropertyDescriptor(Element.prototype, "attributes").get;
      Object.defineProperty(Element.prototype, "attributes", { configurable: true, get() {
        const content = document.getElementById("sphinx-myst-preview-content");
        if (content && content.contains(this) && this !== content) reads.set(this, (reads.get(this) ?? 0) + 1);
        return get.call(this);
      } });
    });
    const rest = async () => { for (let i = 0; i < 6; i += 1) await h.drawn(page); };
    const taken = () => page.evaluate(() => {
      const content = document.getElementById("sphinx-myst-preview-content");
      const tops = [...content.children].filter((e) => e.matches("table, figure, img, pre") || e.querySelector("table, figure, img, pre"));
      const roots = tops.map((top, i) => `${i}:${top.tagName}${top.hasAttribute("data-sphinx-preview-wide") ? "(wide)" : ""}=${window.__reads.get(top) ?? 0}`);
      const inside = tops.flatMap((top) => [top, ...top.querySelectorAll("*")].map((e) => window.__reads.get(e) ?? 0));
      const histogram = inside.reduce((h, n) => ((h[n] = (h[n] ?? 0) + 1), h), {});
      window.__reads.clear();
      return { eligible: tops.length, perBlock: roots, elementsByReadCount: histogram };
    });
    await page.evaluate(() => document.querySelector("[data-sphinx-preview-width-toggle]").click());
    await rest();
    console.log(name, "first measure", JSON.stringify(await taken()));
    for (const height of [50, 80]) {
      await page.evaluate((px) => {
        const spacer = document.createElement("div");
        spacer.style.height = `${px}px`;
        document.getElementById("sphinx-myst-preview-content").append(spacer);
      }, height);
      await rest();
      console.log(name, `pass with no change (spacer ${height}px)`, JSON.stringify(await taken()));
    }
    await browser.close();
  }
  process.exit(0);
})().catch((error) => { console.error(error); process.exit(1); });
