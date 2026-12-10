// node probe-flow.js <compiled root> <out dir> [shot dir]: the real flow of a new comment, a code block
// included: Chromium page of the built preview, select, Comment, Save; the posted message goes through the
// real CommentsController (comments harness); the written text is rendered and its posted threads shown.
const path = require("node:path");
const [root, outName] = process.argv.slice(2);
const req = (p) => require(path.resolve(root, outName, p));
const { buildPage, drawn, launch, openPage } = req("test/page/chromiumPage.js");
const { setup, results } = req("test/session/commentHarness.js");
const { postedDocumentThreads } = req("src/session/features/documentComments.js");
const { readThreadSource } = req("src/core/comments/inFileSource.js");

const FN = "x[^1]\n\n";
const CODE = "```py\nfirst = 1\nanswer = 42\n```\n";
const inCode = (word) => ({ word, scope: "pre" });
const CASES = [
  ["code-top", "# Title\n\n" + CODE, inCode("answer")],
  ["code-after-math-para", "plain words\n$$\nx = 1\n$$\n\n" + CODE, inCode("answer")],
  ["code-in-note", ":::{note}\nwords first\n\n" + CODE + ":::\n", inCode("answer")],
  ["code-in-quote", "> words first\n>\n> ```py\n> first = 1\n> answer = 42\n> ```\n", inCode("answer")],
  ["code-in-tight-item", "- first words here\n  and second line\n  ```py\n  answer = 42\n  ```\n- two\n", inCode("answer")],
  ["code-in-footnote", FN + "[^1]: The note.\n\n    ```py\n    answer = 42\n    ```\n", inCode("answer")],
  ["code-under-indented-heading", "1. item\n\n    ## Head title\n\n" + CODE, inCode("answer")],
  ["code-then-img-in-note", ":::{note}\n" + CODE + "\n<!-- c -->\n<img src=\"a.png\" alt=\"alt\">\n:::\n", inCode("answer")],
  ["code-after-backslash", "some words here\\\n\n" + CODE, inCode("42")],
  ["two-same-blocks-second", CODE + "\n" + CODE, { word: "answer", scope: "pre", scopeNth: 1 }],
  ["prose-tight-item", "- first words here\n  and second line\n- two\n", { word: "second" }],
  ["prose-footnote", FN + "[^1]: The first note.\n", { word: "first" }],
  ["prose-quoted-table", "> | alpha | bravo |\n> | --- | --- |\n> | one | two |\n", { word: "two" }],
  ["prose-before-math", "plain words\n$$\nx = 1\n$$\n", { word: "words" }],
  ["prose-indented-heading", "1. item\n\n    ## Head title\n", { word: "title" }],
  ["prose-backslash", "some plain words here\\\n<div>raw</div>\n", { word: "plain" }],
  ["prose-beside-code", "- run `just\n  check` now please\n- two\n\n" + CODE, { word: "please" }],
];

async function select(page, how) {
  return page.evaluate((how) => {
    const content = document.querySelector("#sphinx-myst-preview-content");
    const scope = how.scope ? content.querySelectorAll(how.scope)[how.scopeNth || 0] : content;
    const walker = document.createTreeWalker(scope, NodeFilter.SHOW_TEXT);
    for (let node = walker.nextNode(); node; node = walker.nextNode()) {
      const at = node.textContent.indexOf(how.word);
      if (at < 0) continue;
      const range = document.createRange();
      range.setStart(node, at);
      range.setEnd(node, at + how.word.length);
      window.getSelection().removeAllRanges();
      window.getSelection().addRange(range);
      return window.getSelection().toString();
    }
    throw new Error("not on page: " + how.word);
  }, how);
}

(async () => {
  const browser = await launch({ skip: (m) => { throw new Error(m); } });
  for (const [name, source, how] of CASES) {
    try {
      const pagePath = await buildPage(source);
      const page = await openPage(browser, pagePath);
      const codeBefore = await page.evaluate(() => [...document.querySelectorAll("#sphinx-myst-preview-content pre")].map((e) => e.textContent));
      const selected = await select(page, how);
      await page.click("[data-okf-comment-create]", { timeout: 5000 });
      await page.fill("[data-okf-comment-compose-input]", "About this.");
      await page.click("[data-okf-comment-compose-save]");
      const created = await page.waitForFunction(() => window.__posted.find((m) => m.type === "previewCommentCreate"), null, { timeout: 10000 });
      const message = await created.jsonValue();
      const s = setup();
      const document_ = s.openDocument(source);
      const preview = s.preview();
      await s.send("previewCommentCreate", { ...message, revision: document_.revision }, preview);
      const result = results(s);
      const written = document_.getText();
      const threads = (await readThreadSource(written)).threads;
      if (!threads.length) { console.log(`${name}: sel=${JSON.stringify(selected)} result=${JSON.stringify(result)}`); continue; }
      const shown = await openPage(browser, await buildPage(written, undefined, pagePath));
      const ready = (await shown.evaluate(() => window.__posted)).find((m) => m.type === "previewReady");
      await shown.evaluate((data) => { window.dispatchEvent(new MessageEvent("message", { data })); }, {
        type: "previewComments", documentId: ready.documentId, revision: ready.revision, requestId: ready.requestId,
        threads: await postedDocumentThreads(written),
      });
      await shown.waitForSelector("[data-okf-comment-thread], [data-okf-comment-badge]", { timeout: 10000, state: "attached" }).catch(() => {});
      await drawn(shown);
      const state = await shown.evaluate(() => ({
        hl: [...document.querySelectorAll("#sphinx-myst-preview-content [data-okf-comment-thread]")]
          .map((el) => el.tagName === "IMG" ? "<img>" : el.tagName === "MARK" ? el.textContent + (el.closest("pre") ? " @pre" : "") : "<" + el.tagName.toLowerCase() + ">")
          .filter((t) => t.trim() !== ""),
        badges: document.querySelectorAll("[data-okf-comment-badge]").length,
        code: [...document.querySelectorAll("#sphinx-myst-preview-content pre")].map((e) => e.textContent),
      }));
      const lines = written.slice(0, written.indexOf("<!-- COMMENT:" + threads[0].id + ":thread")).replaceAll(threads[0].id, "ID");
      console.log(`${name}: sel=${JSON.stringify(selected)} target=${JSON.stringify(message.target && { block: message.target.block, text: message.target.text })} ok=${JSON.stringify(result)} hl=${JSON.stringify(state.hl)} badges=${state.badges} codeUnchanged=${JSON.stringify(state.code) === JSON.stringify(codeBefore)}`);
      console.log(`    written=${JSON.stringify(lines.slice(0, 400))}`);
      await shown.close();
      await page.close();
    } catch (error) {
      console.log(`${name}: error=${String(error).split("\n")[0].slice(0, 300)}`);
    }
  }
  await browser.close();
})();
