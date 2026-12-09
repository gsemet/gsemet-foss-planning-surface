// Verifier probe: renders one page with the real renderer and page runtime of a worktree, in Auto,
// and saves a screenshot. Usage: node --import ./scripts/register-myst-patches.mjs capture.mjs <worktree root> <out png>
import * as fs from "node:fs";
import * as path from "node:path";
import * as zlib from "node:zlib";
import { pathToFileURL } from "node:url";

const [root, outFile] = process.argv.slice(2);
const mod = (name) => import(pathToFileURL(path.join(root, "out", "test", "page", name)).href);
const { buildPage, launch, openPage, drawn } = await mod("chromiumPage.js");

const crcTable = Array.from({ length: 256 }, (_, n) => {
  let v = n;
  for (let b = 0; b < 8; b += 1) v = v & 1 ? 0xedb88320 ^ (v >>> 1) : v >>> 1;
  return v >>> 0;
});
const crc32 = (buf) => {
  let v = 0xffffffff;
  for (const byte of buf) v = crcTable[(v ^ byte) & 0xff] ^ (v >>> 8);
  return (v ^ 0xffffffff) >>> 0;
};
const chunk = (type, data) => {
  const body = Buffer.concat([Buffer.from(type, "ascii"), data]);
  const len = Buffer.alloc(4); len.writeUInt32BE(data.length);
  const crc = Buffer.alloc(4); crc.writeUInt32BE(crc32(body));
  return Buffer.concat([len, body, crc]);
};
// A coloured picture with a diagonal stripe pattern and a 6 px frame, so its size and ratio show.
const png = (width, height, [r, g, b]) => {
  const header = Buffer.alloc(13);
  header.writeUInt32BE(width, 0); header.writeUInt32BE(height, 4); header.set([8, 2, 0, 0, 0], 8);
  const rows = [];
  for (let y = 0; y < height; y += 1) {
    const row = Buffer.alloc(1 + width * 3);
    for (let x = 0; x < width; x += 1) {
      const frame = x < 6 || y < 6 || x >= width - 6 || y >= height - 6;
      const stripe = ((x + y) >> 5) & 1;
      const k = frame ? 0.25 : stripe ? 1 : 0.8;
      row.set([Math.round(r * k), Math.round(g * k), Math.round(b * k)], 1 + x * 3);
    }
    rows.push(row);
  }
  return Buffer.concat([
    Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]),
    chunk("IHDR", header), chunk("IDAT", zlib.deflateSync(Buffer.concat(rows))), chunk("IEND", Buffer.alloc(0)),
  ]);
};

const pictures = {
  diagram: [1000, 260, [230, 120, 60]],
  narrow: [300, 200, [60, 140, 220]],
  wide: [1000, 260, [60, 190, 120]],
};
const text = [
  "# Image paragraphs in Auto width",
  "A linked image alone in a paragraph, 1000 px wide (orange):",
  "[![diagram](diagram.png)](https://example.org/diagram)",
  "A paragraph of a narrow image (300 px, blue) then a wide one (1000 px, green):",
  "![narrow](narrow.png) ![wide](wide.png)",
  "Some text after the images, in the text column.",
].join("\n\n") + "\n";

const folder = await buildPage("A page whose folder takes the pictures.\n");
for (const [name, [w, h, rgb]] of Object.entries(pictures)) fs.writeFileSync(path.join(path.dirname(folder), `${name}.png`), png(w, h, rgb));
const pagePath = await buildPage(text, undefined, folder);
const browser = await launch({ skip: () => { throw new Error("no chromium"); } });
try {
  const page = await openPage(browser, pagePath);
  await page.setViewportSize({ width: 1200, height: 900 });
  await page.waitForFunction(() => [...document.querySelectorAll("#sphinx-myst-preview-content img")]
    .every((e) => e.complete && e.naturalWidth > 0));
  const mode = () => page.evaluate(() => document.documentElement.getAttribute("data-sphinx-preview-width"));
  while ((await mode()) !== "auto") {
    await page.evaluate(() => document.querySelector("[data-sphinx-preview-width-toggle]").click());
    await drawn(page);
  }
  for (let i = 0; i < 5; i += 1) await drawn(page);
  const facts = await page.evaluate(() => {
    const content = document.getElementById("sphinx-myst-preview-content");
    const style = getComputedStyle(content);
    return {
      mode: document.documentElement.getAttribute("data-sphinx-preview-width"),
      column: content.clientWidth - parseFloat(style.paddingLeft) - parseFloat(style.paddingRight),
      paragraphs: [...content.querySelectorAll(":scope > p")].filter((p) => p.querySelector("img")).map((p) => ({
        first: p.querySelector("img").alt,
        wide: p.hasAttribute("data-sphinx-preview-wide"),
        breakout: p.style.getPropertyValue("--sphinx-preview-breakout"),
        width: Math.round(p.getBoundingClientRect().width),
      })),
    };
  });
  console.log(JSON.stringify(facts));
  await page.screenshot({ path: outFile, fullPage: true });
} finally {
  await browser.close();
}
