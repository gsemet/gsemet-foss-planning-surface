// Verifier probe: the structure of the posted pull request description, read on GitHub without a sign-in.
// usage: node render.mjs <worktree>
import { createRequire } from "node:module";
import { join, resolve } from "node:path";

const require = createRequire(join(resolve(process.argv[2]), "package.json"));
const { chromium } = require("playwright-core");

const browser = await chromium.launch({ headless: true });
const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
await page.goto("https://github.com/gsemet/markdown-okf-schema-studio/pull/785", { waitUntil: "domcontentloaded" });
const body = page.locator(".comment-body").first();
await body.waitFor({ state: "attached", timeout: 30000 });

const images = body.locator("img");
for (let i = 0; i < (await images.count()); i++) {
  const image = images.nth(i);
  await image.evaluate((e) => { e.loading = "eager"; e.scrollIntoView({ block: "center" }); });
  await page.waitForFunction((e) => e.complete && e.naturalWidth > 0, await image.elementHandle(), { timeout: 60000 }).catch(() => {});
  console.log("img", await image.evaluate((e) => `${(e.getAttribute("data-canonical-src") || e.src).split("/").pop()} complete=${e.complete} ${e.naturalWidth}x${e.naturalHeight} shown=${e.width}x${e.height}`));
}
console.log(await body.evaluate((root) => {
  const out = [];
  for (const e of root.querySelectorAll("h1,h2,h3,details,summary,ul,p")) {
    const fold = e.closest("details") ? "[fold] " : "";
    if (e.tagName === "UL") out.push(`${fold}ul ${e.children.length} items, ${e.querySelectorAll("input[type=checkbox]:checked").length} checked`);
    else if (e.tagName === "DETAILS") out.push(`details open=${e.open}`);
    else out.push(`${fold}${e.tagName.toLowerCase()} ${e.textContent.trim().slice(0, 60)}`);
  }
  out.push(`raw markdown left in the text: ${/(\*\*|^#{1,3} |\]\(http|<\/?details)/m.test(root.innerText)}`);
  return out.join("\n");
}));
await browser.close();
