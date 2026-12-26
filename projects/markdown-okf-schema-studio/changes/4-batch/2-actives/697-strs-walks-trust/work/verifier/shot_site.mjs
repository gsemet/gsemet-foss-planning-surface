// Verifier: screenshot the "Paths" part of a built use case page. Usage: node shot_site.mjs <repository> <page.html> <png>
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";
import * as path from "node:path";

const [repository, page, png] = process.argv.slice(2);
const { chromium } = createRequire(path.join(repository, "package.json"))("playwright-core");
const browser = await chromium.launch();
try {
  const tab = await browser.newPage({ viewport: { width: 1200, height: 900 } });
  await tab.goto(pathToFileURL(page).href);
  const rows = tab.locator(".path-row");
  const first = await rows.first().boundingBox();
  const last = await rows.last().boundingBox();
  await tab.screenshot({ path: png, fullPage: true, clip: { x: 0, y: first.y - 60, width: 1200, height: last.y + last.height - first.y + 80 } });
} finally {
  await browser.close();
}
