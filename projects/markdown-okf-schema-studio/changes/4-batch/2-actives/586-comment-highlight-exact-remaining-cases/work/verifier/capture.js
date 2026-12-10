// Verifier capture: node capture.js <compiled worktree root> <before|after> <evidence dir>
// Real page (Chromium): select, Comment, Save; the worktree's host planner writes the thread; the
// written text is shown with its threads and screenshotted.
const fs = require("node:fs");
const path = require("node:path");
const [root, label, outDir] = process.argv.slice(2);
const req = (p) => require(path.resolve(root, "out", p));
const { buildPage, drawn, launch, openPage } = req("test/page/chromiumPage.js");
const { planNewThread } = req("src/core/comments/inFilePlacement.js");
const { applyTextEdits } = req("src/core/edits/textEdit.js");
const { postedDocumentThreads } = req("src/session/features/documentComments.js");

const THREAD = { id: "t_1", resolved: false, comments: [{ id: "c_1", author: "Ada", createdAt: "2026-12-04T00:00:00.000Z", body: "About this." }] };
const PICTURE = "iVBORw0KGgoAAAANSUhEUgAAACgAAAAYCAIAAAAH5iiXAAAAJElEQVR42u3NAQkAAAwDoEVf9MU4HC1geiRisVgsFovFYvGfeGn/oEzmVAbtAAAAAElFTkSuQmCC";
const IMG = '<img src="a.png" alt="alt text">';

const word = (w) => ({ word: w });
const toImage = (from, scope) => ({ from, scope });
const CASES = [
  ["img-note-under-html-comment", `Intro.\n\n:::{note}\nwords first\n\n<!-- c -->\n${IMG}\n:::\n\nAfter.\n`, toImage("words first", ".admonition")],
  ["img-note-under-math", `Intro.\n\n:::{note}\nwords first\n\n$$\nx = 1\n$$\n${IMG}\n:::\n\nAfter.\n`, toImage("words first", ".admonition")],
  ["img-note-plain", `Intro.\n\n:::{note}\nwords first\n\n${IMG}\n:::\n\nAfter.\n`, toImage("words first", ".admonition")],
  ["tight-two-line-item", "Intro.\n\n- first words here\n  and second line\n- two\n", word("second")],
  ["bare-table", "Intro.\n\nAlpha | Beta\n--- | ---\none | two\n", word("two")],
  ["quoted-table", "Intro.\n\n> | alpha | bravo |\n> | --- | --- |\n> | one | two |\n", word("two")],
  ["paragraph-before-math", "Intro.\n\nplain words\n$$\nx = 1\n$$\n", word("words")],
  ["footnote-words", "Intro.\n\nx[^1]\n\n[^1]: The first note.\n", word("first")],
  ["indented-heading", "Intro.\n\n1. item\n\n    ## Head title\n", word("title")],
  ["trailing-backslash", "Intro.\n\nsome plain words here\\\n<div>raw</div>\n", word("plain")],
];

async function select(page, how) {
  await page.evaluate((how) => {
    const content = document.querySelector("#sphinx-myst-preview-content");
    const find = (w) => {
      const walker = document.createTreeWalker(content, NodeFilter.SHOW_TEXT);
      let node = walker.nextNode();
      while (node && !node.textContent.includes(w)) node = walker.nextNode();
      return [node, node.textContent.indexOf(w)];
    };
    const range = document.createRange();
    if (how.word) {
      const [node, at] = find(how.word);
      range.setStart(node, at);
      range.setEnd(node, at + how.word.length);
    } else {
      const [node, at] = find(how.from);
      range.setStart(node, at);
      const img = content.querySelector("img");
      range.setEnd(img.parentNode, [...img.parentNode.childNodes].indexOf(img) + 1);
    }
    window.getSelection().removeAllRanges();
    window.getSelection().addRange(range);
  }, how);
}

const height = (page, selector) => page.evaluate((s) => {
  const el = document.querySelector("#sphinx-myst-preview-content " + s);
  return el ? el.getBoundingClientRect().height : null;
}, selector);

async function settle(page) {
  await page.waitForFunction(() => [...document.images].every((img) => img.complete));
  await drawn(page);
}

(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await launch({ skip: (m) => { throw new Error(m); } });
  const results = [];
  for (const [name, source, how] of CASES) {
    const result = { name, source };
    try {
      const pagePath = await buildPage(source);
      fs.writeFileSync(path.join(path.dirname(pagePath), "a.png"), Buffer.from(PICTURE, "base64"));
      const page = await openPage(browser, pagePath);
      await settle(page);
      if (how.scope) result.heightWithoutComment = await height(page, how.scope);
      await select(page, how);
      result.selected = await page.evaluate(() => window.getSelection().toString());
      await page.click("[data-okf-comment-create]", { timeout: 30000 });
      await page.fill("[data-okf-comment-compose-input]", "About this.");
      await page.click("[data-okf-comment-compose-save]");
      const created = await page.waitForFunction(() => window.__posted.find((m) => m.type === "previewCommentCreate"));
      const { selection } = await created.jsonValue();
      result.selectionKind = selection.kind;
      const placed = await planNewThread(source, selection, THREAD);
      if (!placed.edits) { result.refused = placed; results.push(result); continue; }
      const written = applyTextEdits(source, placed.edits);
      result.written = written.slice(0, written.indexOf("<!-- COMMENT:t_1:thread"));
      const shown = await openPage(browser, await buildPage(written, undefined, pagePath));
      const ready = (await shown.evaluate(() => window.__posted)).find((m) => m.type === "previewReady");
      await shown.evaluate((data) => { window.dispatchEvent(new MessageEvent("message", { data })); }, {
        type: "previewComments", documentId: ready.documentId, revision: ready.revision, requestId: ready.requestId,
        threads: await postedDocumentThreads(written),
      });
      await shown.waitForSelector("[data-okf-comment-thread=t_1], [data-okf-comment-badge]", { timeout: 30000, state: "attached" });
      await settle(shown);
      result.highlight = await shown.evaluate(() => [...document.querySelectorAll("#sphinx-myst-preview-content [data-okf-comment-thread=t_1]")]
        .map((el) => el.tagName === "IMG" ? "<img framed " + getComputedStyle(el).outlineStyle + ">" : el.tagName === "MARK" ? el.textContent : null)
        .filter((t) => t !== null && t.trim() !== ""));
      result.badges = await shown.evaluate(() => document.querySelectorAll("[data-okf-comment-badge]").length);
      if (how.scope) result.heightWithComment = await height(shown, how.scope);
      await shown.locator("#sphinx-myst-preview-content").screenshot({ path: path.join(outDir, `${label}-${name}.png`) });
      await shown.close();
      await page.close();
    } catch (error) {
      result.error = String(error).slice(0, 600);
    }
    results.push(result);
  }
  await browser.close();
  fs.writeFileSync(path.join(outDir, `${label}.json`), JSON.stringify(results, null, 1));
  for (const r of results) {
    console.log(`${label} ${r.name}: highlight=${JSON.stringify(r.highlight)} badges=${r.badges}`
      + (r.heightWithoutComment !== undefined ? ` height ${r.heightWithoutComment}->${r.heightWithComment}` : "")
      + (r.refused ? ` refused=${JSON.stringify(r.refused)}` : "") + (r.error ? ` error=${r.error}` : ""));
  }
})();
