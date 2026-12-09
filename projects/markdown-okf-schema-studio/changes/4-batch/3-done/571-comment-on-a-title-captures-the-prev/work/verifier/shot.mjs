// usage: node shot.mjs <worktree root> <label> <outdir>
import { pathToFileURL } from "node:url";
import path from "node:path";
const [root, label, outDir] = process.argv.slice(2);
const imp = (p) => import(pathToFileURL(path.join(root, p)).href);
const { buildPage, openPage } = await imp("out/test/page/chromiumPage.js");
const { planNewThread } = await imp("out/src/core/comments/inFilePlacement.js");
const { applyTextEdits } = await imp("out/src/core/edits/textEdit.js");
const { postedDocumentThreads } = await imp("out/src/session/features/documentComments.js");
const { chromium } = await import(pathToFileURL(path.join(root, "node_modules/playwright-core/index.mjs")).href);
const THREAD = { id: "t_1", resolved: false, comments: [{ id: "c_1", author: "Ada", createdAt: "2026-12-04T00:00:00.000Z", body: "Please reword this title." }] };
const source = "# Design notes\n\nThe scanner prints its findings to the console and to a report file.\n\n## References for implementation and review\n\nSee the guide for the details.\n";
const browser = await chromium.launch();
const page0 = await openPage(browser, await buildPage(source));
await page0.evaluate(() => {
  const el = [...document.querySelectorAll("#sphinx-myst-preview-content h2")].find((e) => e.textContent.trim() === "References for implementation and review");
  const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let n = w.nextNode(); while (n.textContent.trim() === "") n = w.nextNode();
  const r = document.createRange(); r.setStart(n, 0); r.setEnd(n, n.textContent.length);
  getSelection().removeAllRanges(); getSelection().addRange(r);
});
await page0.click("[data-okf-comment-create]");
await page0.fill("[data-okf-comment-compose-input]", "Please reword this title.");
await page0.click("[data-okf-comment-compose-save]");
const created = await page0.waitForFunction(() => window.__posted.find((m) => m.type === "previewCommentCreate"));
const selection = (await created.jsonValue()).selection;
const placed = await planNewThread(source, selection, THREAD);
const written = applyTextEdits(source, placed.edits);
console.log(label, JSON.stringify(written));
const pagePath = await buildPage(written);
for (const mode of ["light", "dark"]) {
  const page = await browser.newPage({ viewport: { width: 800, height: 560 }, colorScheme: mode });
  await page.addInitScript((mode) => {
    const posted = []; window.__posted = posted;
    window.acquireVsCodeApi = () => ({ getState: () => ({}), setState: () => {}, postMessage: (m) => posted.push(m) });
    document.addEventListener("DOMContentLoaded", () => { document.body.classList.add(mode === "dark" ? "vscode-dark" : "vscode-light"); });
  }, mode);
  await page.goto(pathToFileURL(pagePath).href);
  await page.waitForFunction(() => window.__posted.some((m) => m.type === "previewReady"));
  const ready = (await page.evaluate(() => window.__posted)).find((m) => m.type === "previewReady");
  await page.evaluate((data) => window.dispatchEvent(new MessageEvent("message", { data })), { type: "previewComments", documentId: ready.documentId, revision: ready.revision, requestId: ready.requestId, threads: await postedDocumentThreads(written) });
  await page.waitForSelector("mark[data-okf-comment-thread=t_1]");
  await page.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))));
  console.log(label, mode, JSON.stringify(await page.evaluate(() => [...document.querySelectorAll("mark[data-okf-comment-thread=t_1]")].map((m) => m.textContent))));
  await page.evaluate(([label, src, mode]) => {
    const pre = document.createElement("pre");
    pre.textContent = `${label} - Markdown file as written:\n` + src;
    pre.style.cssText = "margin:0;padding:8px 16px;font:12px monospace;white-space:pre-wrap;border-bottom:2px solid #888;" + (mode === "dark" ? "background:#222;color:#ddd" : "background:#f3f3f3;color:#222");
    document.body.prepend(pre);
  }, [label, written.replaceAll("<!-- COMMENT:t_1:", "<!-- C:"), mode]);
  await page.screenshot({ path: path.join(outDir, `heading-comment-${label}-${mode}.png`) });
  await page.close();
}
await browser.close();
