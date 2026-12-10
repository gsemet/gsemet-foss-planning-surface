// Verifier probe: node probe.js <compiled worktree root> <out dir name> <cases module> <result json>
// Real page (Chromium): select, Comment, Save; the host planner writes the thread; the written text
// is shown with its threads. Records the highlighted pieces, badges and note heights.
const fs = require("node:fs");
const path = require("node:path");
const [root, outName, casesFile, resultFile] = process.argv.slice(2);
const req = (p) => require(path.resolve(root, outName, p));
const { buildPage, drawn, launch, openPage } = req("test/page/chromiumPage.js");
const { planNewThread } = req("src/core/comments/inFilePlacement.js");
const { applyTextEdits } = req("src/core/edits/textEdit.js");
const { postedDocumentThreads } = req("src/session/features/documentComments.js");
const CASES = require(path.resolve(casesFile));

const THREAD = { id: "t_1", resolved: false, comments: [{ id: "c_1", author: "Ada", createdAt: "2026-12-04T00:00:00.000Z", body: "About this." }] };

// how: { word, nth } | { from, to } | { from, img: true } | { img: true } ; scope: CSS for height
async function select(page, how) {
  return page.evaluate((how) => {
    const content = document.querySelector("#sphinx-myst-preview-content");
    const find = (w, nth = 0) => {
      const walker = document.createTreeWalker(content, NodeFilter.SHOW_TEXT);
      let seen = 0;
      for (let node = walker.nextNode(); node; node = walker.nextNode()) {
        for (let at = node.textContent.indexOf(w); at >= 0; at = node.textContent.indexOf(w, at + 1)) {
          if (seen === nth) return [node, at];
          seen += 1;
        }
      }
      throw new Error("not on page: " + w);
    };
    const range = document.createRange();
    const imgs = content.querySelectorAll("img");
    const img = imgs[how.imgNth || 0];
    if (how.word) {
      const [node, at] = find(how.word, how.nth);
      range.setStart(node, at);
      range.setEnd(node, at + how.word.length);
    } else {
      if (how.from) { const [node, at] = find(how.from, how.nth); range.setStart(node, at); }
      else range.setStart(img.parentNode, [...img.parentNode.childNodes].indexOf(img));
      if (how.to) { const [node, at] = find(how.to, how.toNth); range.setEnd(node, at + how.to.length); }
      else range.setEnd(img.parentNode, [...img.parentNode.childNodes].indexOf(img) + 1);
    }
    window.getSelection().removeAllRanges();
    window.getSelection().addRange(range);
    return window.getSelection().toString();
  }, how);
}

const height = (page, selector) => page.evaluate((s) => {
  const el = document.querySelector("#sphinx-myst-preview-content " + s);
  return el ? Math.round(el.getBoundingClientRect().height * 100) / 100 : null;
}, selector);

(async () => {
  const browser = await launch({ skip: (m) => { throw new Error(m); } });
  const results = {};
  for (const [name, source, how, scope] of CASES) {
    const result = { source };
    try {
      const pagePath = await buildPage(source);
      fs.writeFileSync(path.join(path.dirname(pagePath), "a.png"), Buffer.from("iVBORw0KGgoAAAANSUhEUgAAACgAAAAYCAIAAAAH5iiXAAAAJElEQVR42u3NAQkAAAwDoEVf9MU4HC1geiRisVgsFovFYvGfeGn/oEzmVAbtAAAAAElFTkSuQmCC", "base64"));
      const page = await openPage(browser, pagePath);
      await page.waitForFunction(() => [...document.images].every((img) => img.complete));
      await drawn(page);
      const before = scope ? await height(page, scope) : undefined;
      let selection;
      if (how.offsets) {
        // The passage is a source range (a comment moved from a comments file): the tag alone.
        const at = source.indexOf(how.offsets);
        selection = { kind: "offsets", start: at, end: at + how.offsets.length };
        result.selected = how.offsets;
      } else {
        if (how.click) await page.click(how.click);
        result.selected = await select(page, how);
        await page.click("[data-okf-comment-create]", { timeout: 5000 });
        await page.fill("[data-okf-comment-compose-input]", "About this.");
        await page.click("[data-okf-comment-compose-save]");
        const created = await page.waitForFunction(() => window.__posted.find((m) => m.type === "previewCommentCreate"), null, { timeout: 10000 });
        ({ selection } = await created.jsonValue());
      }
      const placed = await planNewThread(source, selection, THREAD);
      if (!placed.edits) { result.refused = placed.refused; results[name] = result; continue; }
      const written = applyTextEdits(source, placed.edits);
      result.written = written.slice(0, written.indexOf("<!-- COMMENT:t_1:thread"));
      const shown = await openPage(browser, await buildPage(written, undefined, pagePath));
      const ready = (await shown.evaluate(() => window.__posted)).find((m) => m.type === "previewReady");
      await shown.evaluate((data) => { window.dispatchEvent(new MessageEvent("message", { data })); }, {
        type: "previewComments", documentId: ready.documentId, revision: ready.revision, requestId: ready.requestId,
        threads: await postedDocumentThreads(written),
      });
      await shown.waitForSelector("[data-okf-comment-thread=t_1], [data-okf-comment-badge]", { timeout: 10000, state: "attached" }).catch(() => { result.nothingShown = true; });
      await shown.waitForFunction(() => [...document.images].every((img) => img.complete));
      await drawn(shown);
      result.highlight = await shown.evaluate(() => [...document.querySelectorAll("#sphinx-myst-preview-content [data-okf-comment-thread=t_1]")]
        .map((el) => el.tagName === "IMG" ? "<img>" : el.tagName === "MARK" ? el.textContent : "<" + el.tagName.toLowerCase() + ">")
        .filter((t) => t.trim() !== ""));
      result.badges = await shown.evaluate(() => document.querySelectorAll("[data-okf-comment-badge]").length);
      if (scope) result.height = [before, await height(shown, scope)];
      await shown.close();
      await page.close();
    } catch (error) {
      result.error = String(error).split("\n")[0].slice(0, 300);
    }
    results[name] = result;
  }
  await browser.close();
  fs.writeFileSync(resultFile, JSON.stringify(results, null, 1));
  for (const [name, r] of Object.entries(results)) {
    console.log(`${name}: sel=${JSON.stringify(r.selected)} hl=${JSON.stringify(r.highlight)} badges=${r.badges}`
      + (r.height ? ` h=${r.height.join("->")}` : "") + (r.refused ? ` refused=${r.refused}` : "") + (r.error ? ` error=${r.error}` : ""));
  }
})();
