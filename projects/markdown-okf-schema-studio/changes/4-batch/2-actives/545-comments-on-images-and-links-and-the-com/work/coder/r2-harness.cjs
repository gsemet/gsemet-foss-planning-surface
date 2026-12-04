const root = process.cwd().replace(/\\/g, "/");
const fs = require("fs"), path = require("path");
const { planNewThread } = require(`${root}/out/src/core/comments/inFilePlacement.js`);
const { applyTextEdits } = require(`${root}/out/src/core/edits/textEdit.js`);
const { postedDocumentThreads } = require(`${root}/out/src/session/features/documentComments.js`);
const { buildPage, drawn, launch, openPage } = require(`${root}/out/test/page/chromiumPage.js`);
const THREAD = { id: "t_1", resolved: false, comments: [{ id: "c_1", author: "Ada", createdAt: "2026-12-04T00:00:00.000Z", body: "About this." }] };
const PIC = "iVBORw0KGgoAAAANSUhEUgAAACgAAAAYCAIAAAAH5iiXAAAAJElEQVR42u3NAQkAAAwDoEVf9MU4HC1geiRisVgsFovFYvGfeGn/oEzmVAbtAAAAAElFTkSuQmCC";

async function run(cases) {
  const browser = await launch({ skip: () => console.log("SKIP") });
  for (const [name, source, from, to] of cases) {
    try {
      const pagePath = await buildPage(source);
      fs.writeFileSync(path.join(path.dirname(pagePath), "a.png"), Buffer.from(PIC, "base64"));
      const page = await openPage(browser, pagePath);
      const ok = await page.evaluate(([from, to]) => {
        const content = document.querySelector("#sphinx-myst-preview-content");
        const point = (spec, isEnd) => {
          const [what, side] = spec.split("|");
          if (what.startsWith("img#")) {
            const img = content.querySelectorAll("img")[+what.slice(4)];
            if (!img) return null;
            const i = [...img.parentNode.childNodes].indexOf(img);
            return [img.parentNode, side === "before" ? i : i + 1];
          }
          const w = document.createTreeWalker(content, NodeFilter.SHOW_TEXT);
          let n;
          while ((n = w.nextNode())) {
            const at = n.textContent.indexOf(what);
            if (at >= 0) return [n, side === undefined ? at + (isEnd ? what.length : 0) : at + +side];
          }
          return null;
        };
        const a = point(from, false), b = point(to, true);
        if (!a || !b) return false;
        const r = document.createRange();
        r.setStart(...a); r.setEnd(...b);
        window.getSelection().removeAllRanges(); window.getSelection().addRange(r);
        return true;
      }, [from, to || from]);
      if (!ok) { console.log(name, "NO POINT", await page.evaluate(() => document.querySelector("#sphinx-myst-preview-content").innerHTML.slice(0, 900))); await page.close(); continue; }
      try { await page.click("[data-okf-comment-create]", { timeout: 4000 }); }
      catch { console.log(name, "NO COMMENT BUTTON"); await page.close(); continue; }
      await page.fill("[data-okf-comment-compose-input]", "About this.");
      await page.click("[data-okf-comment-compose-save]");
      const h = await page.waitForFunction(() => window.__posted.find((m) => m.type === "previewCommentCreate"));
      const selection = (await h.jsonValue()).selection;
      const placed = await planNewThread(source, selection, THREAD);
      if (process.env.SEL) console.log(name, JSON.stringify(selection), "exact", placed.exact);
      await page.close();
      if (!("edits" in placed)) { console.log(name, "REFUSED", JSON.stringify(placed)); continue; }
      const written = applyTextEdits(source, placed.edits);
      const short = written.replace(/<!-- COMMENT:t_1:thread[\s\S]*?\n-->\r?\n?/, "{T}\n").replace(/<!-- COMMENT:t_1:start -->/g, "[[").replace(/<!-- COMMENT:t_1:end -->/g, "]]");
      const shown = await openPage(browser, await buildPage(written, undefined, pagePath));
      const ready = await shown.evaluate(() => window.__posted.find((m) => m.type === "previewReady"));
      await shown.evaluate((d) => window.dispatchEvent(new MessageEvent("message", { data: d })), { type: "previewComments", documentId: ready.documentId, revision: ready.revision, requestId: ready.requestId, threads: await postedDocumentThreads(written) });
      await shown.waitForTimeout(400);
      await drawn(shown);
      const marks = await shown.evaluate(() => [...document.querySelectorAll("#sphinx-myst-preview-content [data-okf-comment-thread], #sphinx-myst-preview-content [data-okf-comment-badged], #sphinx-myst-preview-content [data-okf-comment-orphan]")]
        .map((e) => e.tagName === "IMG" ? "{img}" : e.tagName === "MARK" ? e.textContent : e.tagName === "BUTTON" ? "(badge-button)" : `<${e.tagName} ${[...e.attributes].map((a) => a.name).filter((n) => n.startsWith("data-okf-comment")).join(",")}>`).filter((s) => s.trim() !== ""));
      await shown.close();
      console.log(`${name}: ${JSON.stringify(short)}\n      marks ${JSON.stringify(marks)}`);
    } catch (e) { console.log(name, "ERROR", String(e).slice(0, 300)); }
  }
  await browser.close();
}
module.exports = run;
