// C2: for each of the eight table use case pages of the built site, the files under "Tested by" and
// "Accepted by" of every path, read in Chromium. Usage: node sitecheck.js <repo> <out-dir>
const path = require("node:path");
const { pathToFileURL } = require("node:url");

const [repo, out] = process.argv.slice(2);
const { chromium } = require(path.join(repo, "node_modules", "playwright-core"));

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1000, height: 800 } });
  let paths = 0;
  let complete = 0;
  for (let number = 1; number <= 8; number += 1) {
    const id = `StRS-MDOKFSTUDIO-TABLE-00${number}`;
    await page.goto(pathToFileURL(path.join(repo, "out", "site", "requirements", "tables", id, "index.html")).href);
    const rows = await page.locator(".path-row").evaluateAll((elements) => elements.map((row) => ({
      path: row.querySelector(".sid").textContent,
      columns: Array.from(row.querySelectorAll("section"), (section) => ({
        title: section.querySelector("h3").childNodes[0].textContent.trim(),
        files: Array.from(section.querySelectorAll("ul.files a"), (a) => a.textContent),
      })),
    })));
    for (const row of rows) {
      paths += 1;
      const by = Object.fromEntries(row.columns.map((column) => [column.title, column.files]));
      if ((by["Tested by"] || []).length && (by["Accepted by"] || []).length) complete += 1;
      console.log(`${id}#${row.path} ${JSON.stringify(by)}`);
    }
    if (number === 5) {
      const box = await page.locator(".path-row").first().boundingBox();
      const last = await page.locator(".path-row").last().boundingBox();
      await page.screenshot({
        path: path.join(out, "c2-table-005-paths.png"),
        fullPage: true,
        clip: { x: 0, y: Math.max(0, box.y - 120), width: 1000, height: last.y + last.height - box.y + 140 },
      });
    }
  }
  console.log(`paths ${paths}, with a file in both columns ${complete}`);
  await browser.close();
})();
