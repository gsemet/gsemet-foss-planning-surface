// CR-545 Verifier probe: a real mouse selection in the shipped page (headless Chromium, the shipped page
// bundle and renderer of one tree), Comment, Save; the tree's host planner writes the thread; the written
// text is shown again and compared with the source's page.
// node --import ./scripts/register-myst-patches.mjs <this> <tree root> <cases.cjs> <out.json> [filter]
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { createRequire } = require("node:module");

const ROOT = path.resolve(process.argv[2]);
const CASES = require(path.resolve(process.argv[3]));
const OUT = path.resolve(process.argv[4]);
const FILTER = process.argv[5] ? new RegExp(process.argv[5]) : null;
const req = createRequire(ROOT + "/package.json");
const out = (p) => require(path.join(ROOT, "out", p));
const { chromium } = req("playwright-core");
const MarkdownIt = req("markdown-it");
const { buildPage, openPage, drawn } = out("test/page/chromiumPage");
const { planNewThread } = out("src/core/comments/inFilePlacement");
const { applyTextEdits } = out("src/core/edits/textEdit");
const { postedDocumentThreads } = out("src/session/features/documentComments");
const { planDelete } = out("src/core/comments/inFileThreads");
const { readThreadSource } = out("src/core/comments/inFileSource");

const THREAD = { id: "t_1", resolved: false,
  comments: [{ id: "c_1", author: "Ada", createdAt: "2026-12-04T00:00:00.000Z", body: "About this." }] };
// A 40 by 24 grey picture, so images are drawn.
const PICTURE = "iVBORw0KGgoAAAANSUhEUgAAACgAAAAYCAIAAAAH5iiXAAAAJElEQVR42u3NAQkAAAwDoEVf9MU4HC1geiRisVgsFovFYvGfeGn/oEzmVAbtAAAAAElFTkSuQmCC";
const T = 8000;

/** The viewport point of a selection end: `{t, o, in, nth}` in a text node, `{img, side, in}` on an image. */
async function point(page, spec) {
  return page.evaluate((spec) => {
    const root = document.querySelector("#sphinx-myst-preview-content");
    const scopes = spec.in ? [...root.querySelectorAll(spec.in)] : [root];
    if (spec.img !== undefined) {
      const image = scopes.flatMap((s) => [...s.querySelectorAll("img")])[spec.img];
      if (!image) return { error: "no image" };
      const r = image.getBoundingClientRect();
      return { x: spec.side === "before" ? r.left - 1 : spec.side === "midright" ? r.left + r.width * 0.75
        : spec.side === "midleft" ? r.left + r.width * 0.25 : r.right + 1, y: r.top + r.height / 2, safe: false };
    }
    let seen = 0;
    for (const scope of scopes) {
      const walker = document.createTreeWalker(scope, NodeFilter.SHOW_TEXT);
      for (let node = walker.nextNode(); node; node = walker.nextNode()) {
        const at = node.data.indexOf(spec.t);
        if (at < 0 || seen++ < (spec.nth ?? 0)) continue;
        const offset = at + spec.o;
        const range = document.createRange();
        const atEnd = offset >= node.data.length;
        range.setStart(node, atEnd ? offset - 1 : offset);
        range.setEnd(node, atEnd ? offset : offset + 1);
        const r = range.getClientRects()[0];
        if (!r) return { error: "no rect for " + spec.t };
        return { x: atEnd ? r.right - 0.5 : r.left + 0.5, y: r.top + r.height / 2,
          safe: !node.parentElement.closest("a") };
      }
    }
    return { error: "text not found: " + spec.t };
  }, spec);
}

async function select(page, from, to, prog) {
  const a = await point(page, from);
  const b = await point(page, to);
  if (a.error || b.error) throw new Error(a.error || b.error);
  if (prog) {
    await page.evaluate(([from, to]) => {
      const end = (spec) => {
        const walker = document.createTreeWalker(document.querySelector("#sphinx-myst-preview-content"), NodeFilter.SHOW_TEXT);
        for (let node = walker.nextNode(); node; node = walker.nextNode()) {
          if (node.data.includes(spec.t)) return [node, node.data.indexOf(spec.t) + spec.o];
        }
        return null;
      };
      const range = document.createRange();
      const image = (spec) => document.querySelectorAll("#sphinx-myst-preview-content img")[spec.img];
      if (from.img !== undefined) range.setStartBefore(image(from)); else range.setStart(...end(from));
      if (to.img !== undefined) range.setEndAfter(image(to)); else range.setEnd(...end(to));
      window.getSelection().removeAllRanges();
      window.getSelection().addRange(range);
    }, [from, to]);
    await drawn(page);
    return page.evaluate(() => ({ text: window.getSelection().toString(), images: 0, byScript: true }));
  }
  // Drag from an end that is plain text: a drag that starts on a link or an image drags the object.
  const [start, end] = a.safe ? [a, b] : [b, a];
  await page.mouse.move(start.x, start.y);
  await page.mouse.down();
  await page.mouse.move((start.x + end.x) / 2, (start.y + end.y) / 2, { steps: 4 });
  await page.mouse.move(end.x, end.y, { steps: 8 });
  await page.mouse.up();
  await drawn(page);
  return page.evaluate(() => {
    const s = window.getSelection();
    if (!s.rangeCount || s.isCollapsed) return { text: "", images: 0 };
    const r = s.getRangeAt(0);
    const images = [...document.querySelectorAll("#sphinx-myst-preview-content img")].filter((i) => r.intersectsNode(i)).length;
    return { text: s.toString(), images };
  });
}

/** The content's DOM without marker elements and source-line attributes. */
const dom = (page) => page.evaluate(() => {
  const copy = document.querySelector("#sphinx-myst-preview-content").cloneNode(true);
  for (const e of copy.querySelectorAll("[data-okf-comment-start], [data-okf-comment-end]")) e.remove();
  for (const e of [copy, ...copy.querySelectorAll("*")]) {
    for (const a of [...e.attributes]) if (/(^|-)line$|^data-sphinx-source-/.test(a.name)) e.removeAttribute(a.name);
  }
  copy.normalize();
  return copy.innerHTML;
});
const picture = async (page) => (await page.locator("#sphinx-myst-preview-content").screenshot({ animations: "disabled" }));

const MARKERS = /<!--\s*COMMENT:[^\s:]+:(?:start|end|thread)\b[\s\S]*?-->/gu;
const plain = (source) => new MarkdownIt({ html: true }).render(source).replace(MARKERS, "")
  .replace(/>\s+</gu, "><").replace(/\n{2,}/gu, "\n").trim();

const highlights = async (page, written) => {
  const ready = (await page.evaluate(() => window.__posted)).find((m) => m.type === "previewReady");
  await page.evaluate((data) => { window.dispatchEvent(new MessageEvent("message", { data })); }, {
    type: "previewComments", documentId: ready.documentId, revision: ready.revision, requestId: ready.requestId,
    threads: await postedDocumentThreads(written),
  });
  await page.waitForSelector("[data-okf-comment-thread=t_1]", { timeout: T, state: "attached" }).catch(() => undefined);
  await drawn(page);
  return page.evaluate(() => [...document.querySelectorAll("[data-okf-comment-thread=t_1]")].map((e) => {
    if (e.tagName === "IMG") {
      const s = getComputedStyle(e);
      return `IMG(${e.getAttribute("alt")}) ${s.outlineStyle} ${s.outlineWidth}`;
    }
    if (e.tagName === "MARK") return e.textContent;
    return `${e.tagName}[${[...e.attributes].map((a) => a.name).filter((n) => n.startsWith("data-okf-comment")).join(",")}] ${(e.textContent || "").trim().slice(0, 60)}`;
  }).filter((x) => x.trim() !== "").concat(
    [...document.querySelectorAll("[data-okf-comment-badge]")].map((e) => "BADGE(" + (e.closest("[data-okf-comment-badged]")?.tagName ?? e.parentElement.tagName) + ")"),
    [...document.querySelectorAll("[data-okf-comment-orphan]")].map(() => "ORPHAN")));
};

/** What Ctrl+C puts on the clipboard: the page's own `copy` handler, given the source as the host gives it. */
async function copyMarkdown(page, text) {
  const ready = (await page.evaluate(() => window.__posted)).find((m) => m.type === "previewReady");
  return page.evaluate((data) => {
    window.dispatchEvent(new MessageEvent("message", { data }));
    return new Promise((resolve) => setTimeout(() => {
      let copied = null;
      let handled = false;
      const listen = (e) => { handled = e.defaultPrevented; copied = handled ? e.clipboardData.getData("text/plain") : null; };
      window.addEventListener("copy", listen);
      document.execCommand("copy");
      window.removeEventListener("copy", listen);
      resolve(handled ? copied : "(native copy)");
    }, 30));
  }, { type: "previewSourceText", documentId: ready.documentId, revision: ready.revision, requestId: ready.requestId, text });
}

/** The marker comments a plain reader shows as text. */
const visibleMarkers = (source) => (new MarkdownIt({ html: true }).render(source).match(/&lt;!--\s*COMMENT:/gu) ?? []).length;

/** Whether deleting the new thread gives the source back. */
async function deleted(source, written) {
  const read = await readThreadSource(written);
  const thread = read.threads.find((t) => t.id === "t_1");
  if (!thread) return "no thread read";
  const back = applyTextEdits(written, planDelete(written, thread));
  return back === source ? true : back;
}

async function run(browser, c) {
  const result = { name: c.name, source: c.source };
  const pagePath = await buildPage(c.source);
  fs.writeFileSync(path.join(path.dirname(pagePath), "a.png"), Buffer.from(PICTURE, "base64"));
  const page = await openPage(browser, pagePath);
  const pages = [page];
  try {
    await page.setViewportSize({ width: 900, height: 1400 });
    await page.waitForFunction(() => [...document.images].every((i) => i.complete));
    await drawn(page);
    // Some blocks (an admonition) take a drag only once the page has been at rest for a moment.
    await page.waitForTimeout(900);
    result.selected = await select(page, c.from, c.to, c.prog);
    result.copy = await copyMarkdown(page, c.source);
    try {
      await page.click("[data-okf-comment-create]", { timeout: 4000 });
    } catch {
      result.error = "no Comment button";
      return result;
    }
    await page.fill("[data-okf-comment-compose-input]", "About this.");
    await page.click("[data-okf-comment-compose-save]", { timeout: T });
    const created = await page.waitForFunction(() => window.__posted.find((m) => m.type === "previewCommentCreate"),
      undefined, { timeout: T });
    const selection = (await created.jsonValue()).selection;
    result.posted = selection.kind; result.selection = selection;
    const placed = await planNewThread(c.source, selection, THREAD);
    if (!("edits" in placed)) {
      result.refused = placed.refused;
      return result;
    }
    const written = applyTextEdits(c.source, placed.edits);
    result.exact = placed.exact;
    result.visible = visibleMarkers(written);
    result.deleteBack = await deleted(c.source, written);
    result.written = written.replace(/\n*<!-- COMMENT:t_1:thread[\s\S]*?-->\n?/u, "\n").replaceAll("<!-- COMMENT:t_1:start -->", "{S}").replaceAll("<!-- COMMENT:t_1:end -->", "{E}");

    // The render, apart from the marker elements: DOM and pixels of the content, no thread posted.
    const open = async (markdown) => {
      const p = await openPage(browser, await buildPage(markdown, undefined, pagePath));
      pages.push(p);
      await p.setViewportSize({ width: 900, height: 1400 });
      await p.waitForFunction(() => [...document.images].every((i) => i.complete));
      await drawn(p);
      return p;
    };
    const before = await open(c.source);
    const beforeDom = await dom(before);
    const beforePixels = await picture(before);
    const after = await open(written);
    const afterDom = await dom(after);
    const afterPixels = await picture(after);
    result.domSame = beforeDom === afterDom;
    result.domSameIgnoringSpace = beforeDom.replace(/\s+/gu, "") === afterDom.replace(/\s+/gu, "");
    result.pixelsSame = beforePixels.equals(afterPixels);
    if (!result.domSame) result.domDiff = { before: beforeDom, after: afterDom };
    result.plainSame = plain(c.source) === plain(written);
    result.marks = await highlights(after, written);
    return result;
  } catch (error) {
    result.error = String(error && error.message || error).split("\n")[0];
    return result;
  } finally {
    for (const p of pages) await p.close();
  }
}

(async () => {
  const browser = await chromium.launch();
  const results = [];
  try {
    for (const c of CASES) {
      if (FILTER && !FILTER.test(c.name)) continue;
      results.push(await run(browser, c));
    }
  } finally {
    await browser.close();
  }
  fs.writeFileSync(OUT, JSON.stringify(results, null, 1));
  for (const r of results) {
    console.log(`## ${r.name} copy=${JSON.stringify(r.copy)} visible=${r.visible} deleteBack=${JSON.stringify(r.deleteBack)}`);
    console.log(`## ${r.name}  source=${JSON.stringify(r.source)}`);
    console.log(`   selected=${JSON.stringify(r.selected && r.selected.text)} images=${r.selected && r.selected.images} posted=${r.posted}`);
    if (r.error || r.refused) console.log(`   ERROR ${r.error || r.refused}`);
    else {
      console.log(`   written=${JSON.stringify(r.written)}`);
      console.log(`   domSame=${r.domSame}${r.domSame ? "" : " (ignoring space " + r.domSameIgnoringSpace + ")"} pixelsSame=${r.pixelsSame} plainSame=${r.plainSame}`);
      console.log(`   marks=${JSON.stringify(r.marks)}`);
    }
  }
  console.log("chromium; tree " + ROOT);
  process.exit(0);
})().catch((e) => { console.error(e); process.exit(1); });
