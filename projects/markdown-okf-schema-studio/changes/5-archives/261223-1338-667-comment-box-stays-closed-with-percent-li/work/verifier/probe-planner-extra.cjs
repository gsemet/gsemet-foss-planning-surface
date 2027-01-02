// Verifier probe: the selection the built page posts for a DOM range, then planNewThread.
// Every case: as written, without the % line, with a blank line before it; and as written with other
// threads before and after it in the document (1 and 30), the path CR-668 changed.
// Usage (from the worktree root): node --import ./scripts/register-myst-patches.mjs <this> <treeRoot>
"use strict";
const path = require("node:path");
const root = path.resolve(process.argv[2]);
const req = (p) => require(path.join(root, "out", p));
const { buildPage, drawn, openPage } = req("test/page/chromiumPage.js");
const { posted } = req("test/page/textGripsPage.js");
const { planNewThread } = req("src/core/comments/inFilePlacement.js");
const { chromium } = require(require.resolve("playwright-core", { paths: [root] }));

const A = "Alpha words here.";
const T = "| Head one | Head two |\n| --- | --- |\n| Cell alpha | Cell beta |\n";
const C = "% c";

// [expected ("refused"|"placed"), name, source, first word(s) of the passage, last (default: first)]
const R = "refused", P = "placed";
const cases = require("./cases-extra.cjs");

const variants = (source) => {
  const lines = source.split("\n");
  const at = lines.findIndex((l) => /^[\s>]*% c\r?$/.test(l));
  const without = lines.filter((_, i) => i !== at).join("\n");
  const topLevel = lines[at] === C;
  const blank = topLevel ? [...lines.slice(0, at), "", ...lines.slice(at)].join("\n") : undefined;
  return { without, blank };
};

const thr = (i) => `Prior <!-- COMMENT:p${i}:start -->text${i}<!-- COMMENT:p${i}:end --> here.\n\n<!-- COMMENT:p${i}:thread\n<comment id="c_p${i}" name="Ada" date="2026-12-09T09:29:45.615Z">\nb\n</comment>\n-->\n\n`;
const withThreads = (source, n) => Array.from({ length: n }, (_, i) => thr(i)).join("") + source
  + "\n" + Array.from({ length: n }, (_, i) => thr(1000 + i)).join("");

async function plan(browser, source, first, last) {
  const page = await openPage(browser, await buildPage(source));
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  try {
    const selected = await page.evaluate(({ first: f, last: l }) => {
      const content = document.querySelector("#sphinx-myst-preview-content");
      const walker = document.createTreeWalker(content, NodeFilter.SHOW_TEXT);
      const find = (needle, from) => {
        for (let n = walker.currentNode === content ? walker.nextNode() : walker.currentNode; n; n = walker.nextNode()) {
          const at = n.data.indexOf(needle);
          if (at >= 0) return [n, at];
        }
        throw new Error("no text " + needle);
      };
      const a = find(f);
      const b = l === f ? a : find(l);
      const range = document.createRange();
      range.setStart(a[0], a[1]);
      range.setEnd(b[0], b[1] + l.length);
      a[0].parentElement.scrollIntoView({ block: "center" });
      getSelection().removeAllRanges();
      getSelection().addRange(range);
      return getSelection().toString();
    }, { first, last });
    await drawn(page);
    await page.click("[data-okf-comment-create]", { timeout: 4000 });
    await page.fill("[data-okf-comment-compose-input]", "b", { timeout: 4000 });
    await page.click("[data-okf-comment-compose-save]", { timeout: 4000 });
    const [message] = await posted(page, "previewCommentCreate");
    const placed = await planNewThread(source, message.selection, {
      id: "t_new", resolved: false, comments: [{ id: "c_new", author: "Ada", createdAt: "2026-12-23T00:00:00.000Z", body: "b" }],
    });
    return { result: "edits" in placed ? "placed" : "refused", detail: "edits" in placed ? undefined : JSON.stringify(placed), selected, errors };
  } catch (error) {
    return { result: "error", detail: error.message.split("\n")[0], errors };
  } finally {
    await page.close();
  }
}

(async () => {
  const browser = await chromium.launch();
  let differ = 0, run = 0;
  const details = new Set();
  for (const [expected, name, source, first, last = first] of cases) {
    const got = {};
    const { without, blank } = variants(source);
    const list = [["as written", source, expected], ["without %", without, "placed"]];
    if (expected === R && blank !== undefined) list.push(["blank before %", blank, "placed"]);
    list.push(["1 other thread each side", withThreads(source, 1), expected]);
    list.push(["30 other threads each side", withThreads(source, 30), expected]);
    const bad = [];
    if (process.argv[3] === "only30") list.splice(0, list.length - 1);
    for (const [variant, text, want] of list) {
      const r = await plan(browser, text, first, last);
      run++;
      got[variant] = r.result;
      if (r.result === "refused") details.add(r.detail);
      if (r.result !== want || r.errors.length) bad.push({ variant, want, ...r });
    }
    differ += bad.length;
    console.log(`${bad.length ? "DIFFERS" : "as said"} | ${expected} | ${name} | ${JSON.stringify(got)}${bad.length ? " | " + JSON.stringify(bad) : ""}`);
  }
  console.log(`cases ${cases.length}, probes ${run}, differing ${differ}`);
  console.log("refusal values:", [...details]);
  await browser.close();
})();
