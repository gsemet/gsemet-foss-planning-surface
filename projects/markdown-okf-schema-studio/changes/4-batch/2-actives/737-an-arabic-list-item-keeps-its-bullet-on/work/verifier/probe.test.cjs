// Verifier probe of CR-737. Run once against each build (base and head):
//   STUDIO_PROBE_ROOT=<repo root with out/> STUDIO_PROBE_OUT=<folder> STUDIO_PROBE_TAG=before|after \
//   node --import <root>/scripts/register-myst-patches.mjs --test probe.test.cjs
"use strict";
const { test } = require("node:test");
const fs = require("node:fs");
const path = require("node:path");
const crypto = require("node:crypto");
const { pathToFileURL } = require("node:url");

const root = process.env.STUDIO_PROBE_ROOT;
const out = process.env.STUDIO_PROBE_OUT;
const tag = process.env.STUDIO_PROBE_TAG;
const load = (file) => require(path.join(root, "out", file));
const { buildPage, openPage, fileBrowser, closePages, drawn } = load("test/page/chromiumPage.js");
const { takeSnapshot } = load("test/page/chartPage.js");
const { buildHtmlExport } = load("src/core/export/htmlExport.js");
const { analyzeFrontmatter } = load("src/core/frontmatter/okfFrontmatter.js");
const { nodeSchemaFiles } = load("src/node-services/schemaFiles.js");

const CONTENT = "#sphinx-myst-preview-content";

// The page of C13: the lists of C1 to C4.
const LISTS = [
  "# Lists of mixed direction", "",
  "- English item one", "- مرحبا بالعالم", "- English item two", "- שלום עולם", "",
  "1. first", "2. الثاني", "3. third", "",
  "- [ ] open English task", "- [x] مهمة عربية", "",
  "- ( ) first option", "- (x) خيار عربي", "",
  "- English parent", "  - ابن عربي", "- أب عربي", "  - ابن آخر",
  "  - English child with a long line of words that has to wrap onto a second line at a narrow width of the page", "",
].join("\n");

// C6, C7 and further mixes.
const MORE = [
  "- فقرة أولى", "", "  A second paragraph in English.", "",
  "- ## عنوان", "",
  "- **مهم** جدا", "",
  "- npm مرحبا", "",
  "- `code` مرحبا", "",
  "- 12345", "",
  "> - English quoted", "> - عنصر مقتبس", "",
  "<ul dir=\"rtl\">", "<li>عنصر خام</li>", "<li>raw English item</li>", "</ul>", "",
  "```{note}", "- عنصر في ملاحظة", "- English in a note", "```", "",
  "- level one", "  - مستوى ثان", "    - level three", "      - مستوى رابع", "",
  "10. عاشر", "11. eleventh", "",
  "- [ ] [رابط](https://example.com) مهمة", "",
  "فقرة مع ملاحظة[^n].", "", "[^n]: حاشية عربية.", "",
].join("\n");

// English only, with every kind of block in an item: must be the same picture before and after.
const ENGLISH = [
  "[TOC]", "", "# English only", "",
  "- item one", "- item two", "", "1. first", "2. second", "", "- [ ] open", "- [x] done", "", "- ( ) a", "- (x) b", "",
  "- parent", "  - child", "",
  "- blocks", "",
  "  ```js", "  print(\"hello\");", "  ```", "",
  "  | one | two |", "  | --- | --- |", "  | 1 | 2 |", "",
  "  $$", "  a = b + 1.", "  $$", "",
  "  ````{note}", "  A note.", "  ````", "",
  "  ```mermaid", "  flowchart LR", "    A --> B", "  ```", "",
  "  ![picture](missing.png)", "",
  "  <div>Raw block (here).</div>", "",
  "  > a quote", "",
  "  ```{figure} missing.png", "  :align: left", "", "  A caption.", "  ```", "",
  "Text with `code();` and $x+1.$ inline.", "",
].join("\n");

const BLOCKS = [
  "- عنصر مع كتل", "",
  "  ```js", "  // مرحبا", "  print(\"hello\");", "  ```", "",
  "  | one | two |", "  | --- | --- |", "  | 1 | 2 |", "",
  "  $$", "  a = b + 1.", "  $$", "",
  "  ````{note}", "  A note (here).", "  ````", "",
  "  <div>Raw block (here).</div>", "",
  "  > A quote (here).", "",
  "مرحبا `print(\"a\");` و $x+1.$ هنا.", "",
  "| عمود | `call(a, b);` |", "| --- | --- |", "| مرحبا `x = y;` | $a+b.$ |", "",
  "## عنوان `f(x);` هنا", "",
].join("\n");

async function facts(page) {
  return page.evaluate((contentSelector) => {
    const items = [];
    for (const item of document.querySelectorAll(`${contentSelector} li`)) {
      const walker = document.createTreeWalker(item, NodeFilter.SHOW_TEXT, {
        acceptNode: (node) => node.textContent.trim() !== "" && node.parentElement.closest("li") === item
          ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT,
      });
      const first = walker.nextNode();
      if (!first) continue;
      const range = document.createRange();
      range.selectNodeContents(first);
      const rects = [...range.getClientRects()];
      const line = rects[0];
      const same = rects.filter((rect) => Math.abs(rect.top - line.top) < 2);
      const box = item.getBoundingClientRect();
      const control = item.querySelector(":scope > p > input.myst-checkbox, :scope > p > .myst-radio")?.getBoundingClientRect();
      items.push({
        text: first.textContent.trim().slice(0, 30), dir: getComputedStyle(item).direction,
        em: parseFloat(getComputedStyle(item).fontSize),
        left: box.left, right: box.right, top: line.top, height: line.height,
        textLeft: Math.min(...same.map((r) => r.left)), textRight: Math.max(...same.map((r) => r.right)),
        control: control ? [control.left, control.right] : undefined,
      });
    }
    const doc = document.scrollingElement;
    const scrollers = [...document.querySelectorAll(`${contentSelector}, ${contentSelector} *`)]
      .filter((e) => e.scrollWidth > e.clientWidth + 1 && ["auto", "scroll"].includes(getComputedStyle(e).overflowX))
      .map((e) => e.tagName.toLowerCase() + "." + e.className);
    const rightMost = Math.max(...[...document.querySelectorAll(`${contentSelector} *`)].map((e) => e.getBoundingClientRect().right));
    const column = document.querySelector(contentSelector).getBoundingClientRect();
    return { items, docScrollWidth: doc.scrollWidth, docClientWidth: doc.clientWidth, scrollers, rightMost, column: [column.left, column.right] };
  }, CONTENT);
}

/** Painted pixels in the strip of 2em on each side of each item, on its first line. */
async function ink(page, items) {
  const data = (await page.screenshot({ fullPage: true })).toString("base64");
  const reader = await page.context().browser().newPage();
  const counts = await reader.evaluate(async ({ data, items }) => {
    const image = new Image();
    image.src = "data:image/png;base64," + data;
    await image.decode();
    const canvas = document.createElement("canvas");
    canvas.width = image.width; canvas.height = image.height;
    const context = canvas.getContext("2d");
    context.drawImage(image, 0, 0);
    const paper = context.getImageData(1, image.height - 2, 1, 1).data;
    const count = (x, y, w, h) => {
      const px = context.getImageData(Math.ceil(x), Math.ceil(y), Math.floor(w), Math.floor(h)).data;
      let n = 0;
      for (let i = 0; i < px.length; i += 4) if ([0, 1, 2].some((c) => Math.abs(px[i + c] - paper[c]) > 40)) n += 1;
      return n;
    };
    return items.map((it) => [count(it.left - 2 * it.em, it.top, 2 * it.em - 1, it.height), count(it.right + 1, it.top, 2 * it.em - 1, it.height)]);
  }, { data, items });
  await reader.close();
  return counts;
}

const quiet = async (page) => {
  await page.evaluate(() => {
    for (const element of document.querySelectorAll("body *")) {
      if (getComputedStyle(element).position === "fixed") element.style.visibility = "hidden";
    }
    window.scrollTo(0, 0);
  });
  await page.waitForTimeout(1200);
  await drawn(page);
};

test("probe", async (t) => {
  const browser = await fileBrowser(t);
  if (!browser) throw new Error("no Chromium");
  const result = {};
  const properties = "---\ntags:\n  - مرحبا\n  - english\n---\n\n# Title\n";
  const docs = { lists: LISTS, more: MORE, english: ENGLISH, blocks: BLOCKS, properties };
  for (const [name, source] of Object.entries(docs)) {
    const props = name === "properties"
      ? analyzeFrontmatter({ schemaFiles: nodeSchemaFiles, filePath: "/nowhere/a.md", sourceText: source, strictAdditionalProperties: false })
      : undefined;
    const pagePath = await buildPage(source, props);
    for (const width of [900, 460]) {
      const page = await openPage(browser, pagePath);
      await page.setViewportSize({ width, height: 900 });
      await quiet(page);
      const seen = await facts(page);
      seen.items = (await ink(page, seen.items)).map(([inkLeft, inkRight], i) => ({ ...seen.items[i], inkLeft, inkRight }));
      const shot = await page.screenshot({ fullPage: true });
      seen.picture = crypto.createHash("sha256").update(shot).digest("hex").slice(0, 16);
      fs.writeFileSync(path.join(out, `${tag}-${name}-${width}.png`), shot);
      if (name === "properties") {
        const list = await page.locator(`${CONTENT} .okf-list-preview`).screenshot();
        seen.listPicture = crypto.createHash("sha256").update(list).digest("hex").slice(0, 16);
      }
      result[`${name}-${width}`] = seen;
      if (name === "lists" && width === 900) {
        const snapshotPage = await openPage(browser, pagePath);
        await snapshotPage.setViewportSize({ width: 900, height: 900 });
        const { html } = buildHtmlExport(await takeSnapshot(snapshotPage), { stem: "lists", maxContentWidth: 0, imageData: () => undefined });
        const file = path.join(path.dirname(pagePath), "export.html");
        fs.writeFileSync(file, html);
        const exported = await browser.newPage({ viewport: { width: 900, height: 900 }, javaScriptEnabled: true });
        await exported.goto(pathToFileURL(file).href);
        await quiet(exported);
        const seenExport = await facts(exported);
        seenExport.items = (await ink(exported, seenExport.items)).map(([inkLeft, inkRight], i) => ({ ...seenExport.items[i], inkLeft, inkRight }));
        fs.writeFileSync(path.join(out, `${tag}-export-900.png`), await exported.screenshot({ fullPage: true }));
        result["export-900"] = seenExport;
      }
      await closePages(browser);
    }
  }
  fs.writeFileSync(path.join(out, `${tag}.json`), JSON.stringify(result, null, 1));
});
