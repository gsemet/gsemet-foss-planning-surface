// Verifier probe: the pushed documentation page and the pull request, read on GitHub without a sign-in.
// usage: node github.mjs <worktree> <evidence folder> <head sha>
import { createRequire } from "node:module";
import { join, resolve } from "node:path";

const [worktree, evidence, sha] = process.argv.slice(2);
const require = createRequire(join(resolve(worktree), "package.json"));
const { chromium } = require("playwright-core");
const repo = "https://github.com/gsemet/markdown-okf-schema-studio";
const NEW = ["discussions-in-markdown", "comment-edge-grips", "comment-picture-frame", "comment-whole-code-block"];

const browser = await chromium.launch({ headless: true });
const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
for (const [label, url] of [["github-page", `${repo}/blob/${sha}/docs/user/review-comments.md`], ["github-pr", `${repo}/pull/785`]]) {
  await page.goto(url, { waitUntil: "domcontentloaded" });
  const images = page.locator('article.markdown-body img, .comment-body img');
  await images.first().waitFor({ state: "attached", timeout: 30000 });
  const count = await images.count();
  console.log(`== ${label}: ${count} images in the text; old comment-thread.gif: ${await page.locator('img[src*="comment-thread/"], img[data-canonical-src*="comment-thread/"]').count()}`);
  for (let i = 0; i < count; i++) {
    const image = images.nth(i);
    const src = await image.evaluate((e) => `${e.getAttribute("data-canonical-src") ?? ""} ${e.getAttribute("src") ?? ""}`);
    const name = NEW.find((n) => src.includes(`${n}.gif`));
    if (!name) continue;
    await image.evaluate((e) => { e.loading = "eager"; e.scrollIntoView({ block: "center" }); });
    await page.waitForFunction((e) => e.complete && e.naturalWidth > 0, await image.elementHandle(), { timeout: 60000 }).catch(() => {});
    const size = await image.evaluate((e) => ({ complete: e.complete, natural: `${e.naturalWidth}x${e.naturalHeight}` }));
    console.log(name, JSON.stringify(size));
    await page.waitForTimeout(2500);
    if (!(await image.isVisible())) continue;
    await image.screenshot({ path: join(evidence, `${label}-${name}.png`), animations: "allow" });
  }
}
await browser.close();
