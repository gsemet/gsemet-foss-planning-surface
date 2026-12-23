// Verifier probe: play the clip videos of the built site in headless Chromium (no VS Code window).
// usage: node play.mjs <worktree> <evidence folder>
import { createRequire } from "node:module";
import { existsSync } from "node:fs";
import { join, resolve } from "node:path";
import { pathToFileURL, fileURLToPath } from "node:url";

const [worktree, evidence] = process.argv.slice(2);
const require = createRequire(join(resolve(worktree), "package.json"));
const { chromium } = require("playwright-core");
const site = join(resolve(worktree), "out", "site");
const NEW = ["discussions-in-markdown", "comment-edge-grips", "comment-picture-frame", "comment-whole-code-block"];

const browser = await chromium.launch({ headless: true });
const page = await browser.newPage({ viewport: { width: 1100, height: 850 } });
for (const file of [join(site, "docs", "user", "review-comments.html"), join(site, "videos.html")]) {
  await page.goto(pathToFileURL(file).href);
  const label = file.endsWith("videos.html") ? "videos" : "review-comments";
  const all = page.locator("video");
  const count = await all.count();
  console.log(`== ${label}: ${count} videos, comment-thread sources: ${await page.locator('[src*="clips/comment-thread/"]').count()}`);
  for (let i = 0; i < count; i++) {
    const video = all.nth(i);
    const src = await video.evaluate((v) => v.getAttribute("src") ?? v.querySelector("source")?.getAttribute("src") ?? "");
    const name = NEW.find((n) => src.includes(`/${n}/`));
    if (!name) continue;
    await video.scrollIntoViewIfNeeded();
    const info = await video.evaluate(async (v) => {
      v.muted = true;
      v.preload = "auto";
      await v.play();
      const start = v.currentTime;
      await new Promise((done) => setTimeout(done, 1500));
      const advanced = v.currentTime - start;
      // seek near the end and wait past it: a looping video comes back to the start
      v.currentTime = v.duration - 0.4;
      await new Promise((done) => setTimeout(done, 1500));
      return {
        duration: v.duration, width: v.videoWidth, height: v.videoHeight, advanced: advanced.toFixed(2),
        afterEnd: v.currentTime.toFixed(2), ended: v.ended, paused: v.paused, loop: v.loop, autoplay: v.autoplay,
        poster: v.getAttribute("poster"), posterUrl: v.poster, error: v.error?.message ?? null,
      };
    });
    const posterFile = info.posterUrl && existsSync(fileURLToPath(info.posterUrl));
    delete info.posterUrl;
    console.log(name, JSON.stringify({ src, ...info, posterFile }));
    await video.evaluate((v, t) => new Promise((done) => { v.pause(); v.onseeked = done; v.currentTime = t; }), 3);
    await video.screenshot({ path: join(evidence, `${label}-${name}.png`) });
  }
}
await browser.close();
