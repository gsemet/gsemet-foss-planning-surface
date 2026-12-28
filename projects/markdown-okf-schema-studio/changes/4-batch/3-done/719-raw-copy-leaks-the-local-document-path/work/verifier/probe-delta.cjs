// Verifier probe for CR-719. Run with cwd = a built checkout:
//   node --import ./scripts/register-myst-patches.mjs <this file>
// Real page builder, real Ctrl+C / Ctrl+V / mouse drags in headless Chromium, real export request.
// It never prints a real path: leaks are reported by token NAME, excerpts are masked.
"use strict";
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");

const ROOT = process.cwd();
const req = (p) => require(path.join(ROOT, p));
const { buildPage, openPage, launch, hintOver, drawn } = req("out/test/page/chromiumPage.js");
const { hostSays, posted } = req("out/test/page/textGripsPage.js");
const { htmlToMarkdown } = req("out/src/core/paste/htmlToMarkdown.js");
const { buildHtmlExport, collectImageSources } = req("out/src/core/export/htmlExport.js");

const CONTENT = "#sphinx-myst-preview-content";
const base = fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(), "vr719zz-")));
const docDir = path.join(base, "Marmot Notes é");

const TOKENS = {
  tmpFolder: "vr719zz",
  inventedFolder: "marmot",
  loginName: os.userInfo().username,
  homeLastPart: path.basename(os.homedir()),
  homeDir: os.homedir().replaceAll("\\", "/"),
  fileScheme: "file:",
  appData: "appdata",
};

function norm(value) {
  let out = String(value);
  // data: URLs in base64 are decoded and appended.
  for (const m of out.matchAll(/data:[^,"' )]*;base64,([A-Za-z0-9+/=]+)/g)) out += " " + Buffer.from(m[1], "base64").toString("utf8");
  for (let i = 0; i < 3; i++) {
    out = out.replace(/(?:%[0-9a-fA-F]{2})+/g, (s) => { try { return decodeURIComponent(s); } catch { return s; } });
  }
  return out.replaceAll("&amp;", "&").replaceAll("\\", "/").normalize("NFC").toLowerCase();
}
const leaks = (value) => {
  const text = norm(value);
  return Object.entries(TOKENS).filter(([, t]) => t && text.includes(norm(t))).map(([name]) => name);
};
function mask(value) {
  let text = norm(value);
  for (const [name, t] of Object.entries(TOKENS).sort((a, b) => b[1].length - a[1].length)) {
    if (name !== "fileScheme") text = text.split(norm(t)).join(`<${name}>`);
  }
  return text;
}
const dataAttributes = (html) => [...new Set([...String(html).matchAll(/<[^<>]*?\s(data-[\w:-]+)(?=[\s=/>])/g)].map((m) => m[1]))];

const PICTURE = '<svg xmlns="http://www.w3.org/2000/svg" width="40" height="40"><rect width="40" height="40"/></svg>\n';
const FILES = {
  "pic.svg": PICTURE, "linked.svg": PICTURE, "img dir/pic two.svg": PICTURE,
  "flow.puml": "@startuml\nAlice -> Bob: hi\n@enduml\n",
  "parts/inner.md": "Included words here.\n\n![Included picture](../pic.svg)\n\n```{plantuml}\n@startuml\nC -> D\n@enduml\n```\n",
  "other.md": "# Other\n",
};
const SOURCE = [
  "# Heading", "", "Intro **bold** _it_ words with `code`.", "",
  "| Name | Value |\n| ---- | ----- |\n| one  | first |\n| two  | second |", "",
  "- alpha\n- beta", "", "![Local picture](pic.svg)", "", "![Spaced picture](<img dir/pic two.svg>)", "",
  "[![Linked picture](linked.svg)](https://example.com/page)", "",
  "```{figure} pic.svg\n:alt: Figure picture\n\nCaption words.\n```", "",
  '<img src="pic.svg" alt="Raw picture" srcset="pic.svg 1x, linked.svg 2x">', "",
  '<picture><source srcset="pic.svg" media="(min-width: 1px)"><img src="linked.svg" alt="Sourced picture"></picture>', "",
  '<video poster="pic.svg" src="clip.mp4"></video>', "",
  '<div style="background-image:url(pic.svg)">styled words</div>', "",
  "```{plantuml} flow.puml\n```", "", "```{mermaid}\ngraph TD; A-->B\n```", "",
  "```{include} parts/inner.md\n```", "", "```{include} parts/missing.md\n```", "",
  "![Missing picture](nowhere.png)", "", "```{plantuml} nowhere.puml\n```", "", "```{literalinclude} nowhere.py\n```", "",
  "```{mermaid} nowhere.mmd\n```", "",
  "A [web link](https://example.com/web), a [local link](other.md), a [heading link](#heading), a [mail](mailto:a@example.com).", "",
  "A wiki [[other]] link and a {download}`download <other.md>` role.", "",
  "```{contents}\n```", "", "## Second", "", "```python\nprint('x')\n```", "", "<vscode-only>", "> [!NOTE]", "> Alert words with ![Alert picture](pic.svg) and an [alert link](other.md).", "</vscode-only>", "", "```{csv-table}", "![Csv picture](pic.svg), cell words", "```", "", "::::{grid} 2", ":::{grid-item-card} Card title", ":link: other.md", "![Card picture](pic.svg)", ":::", "::::", "", "Closing line.", "",
].join("\n");

const results = [];
function record(label, formats, extra = {}) {
  const found = {};
  const attrs = {};
  for (const [type, value] of Object.entries(formats)) {
    const hit = leaks(value);
    if (hit.length) {
      const text = mask(value);
      const at = Math.max(0, text.search(/<tmpfolder>|<inventedfolder>|<loginname>|<homedir>|<homelastpart>|<appdata>|file:/i) - 90);
      found[type] = { hit, excerpt: text.slice(at, at + 200) };
    }
    if (type === "text/html") { const a = dataAttributes(value); if (a.length) attrs[type] = a; }
  }
  results.push({ label, types: Object.keys(formats), leaks: found, dataAttributes: attrs["text/html"] ?? [], ...extra });
}

async function clipboardAfterCtrlC(page) {
  await page.keyboard.press("Control+c");
  await page.evaluate(() => {
    const sink = document.createElement("div");
    sink.id = "vr-sink";
    sink.contentEditable = "true";
    sink.style.cssText = "position:fixed;left:0;bottom:0;width:100px;height:40px;z-index:2147483647";
    sink.addEventListener("paste", (e) => {
      e.preventDefault(); e.stopPropagation();
      const d = e.clipboardData;
      const out = {};
      for (const t of d.types) out[t] = t === "Files" ? [...d.files].map((f) => f.name).join(",") : d.getData(t);
      window.__pasted = out;
    });
    document.body.append(sink);
    window.__pasted = undefined;
    window.__sel = window.getSelection().rangeCount ? window.getSelection().getRangeAt(0).cloneRange() : null;
    sink.focus();
  });
  await page.keyboard.press("Control+v");
  const out = await (await page.waitForFunction(() => window.__pasted, undefined, { timeout: 15000 })).jsonValue();
  await page.evaluate(() => { document.getElementById("vr-sink").remove(); window.getSelection().removeAllRanges(); });
  return out;
}
async function sentinel(page) {
  await page.evaluate(() => {
    const t = document.createElement("textarea");
    document.body.append(t); t.value = "SENTINEL"; t.focus(); t.select();
    document.execCommand("copy"); t.remove(); document.activeElement?.blur?.();
  });
}
async function select(page, from, to = from) {
  await page.evaluate(([a, b]) => {
    const s = document.querySelector(a), e = document.querySelector(b);
    const r = document.createRange(); r.setStart(s, 0); r.setEnd(e, e.childNodes.length);
    window.getSelection().removeAllRanges(); window.getSelection().addRange(r);
  }, [from, to]);
}
async function ensureZone(page) {
  await page.evaluate(() => {
    let zone = document.getElementById("vr-zone");
    if (!zone) {
      zone = document.createElement("div");
      zone.id = "vr-zone";
      zone.style.cssText = "position:fixed;right:0;bottom:0;width:140px;height:90px;z-index:2147483647;user-select:none;background:#eee";
      zone.addEventListener("dragover", (e) => e.preventDefault());
      zone.addEventListener("drop", (e) => {
        e.preventDefault(); e.stopPropagation();
        const d = e.dataTransfer, out = {};
        for (const t of d.types) out[t] = t === "Files" ? [...d.files].map((f) => f.name).join(",") : d.getData(t);
        window.__dropped = out;
      });
      document.body.append(zone);
    }
    window.__dropped = undefined;
  });
  return page.locator("#vr-zone").boundingBox();
}
async function drag(page, from, key) {
  const z = await ensureZone(page);
  if (key) await page.keyboard.down(key);
  await page.mouse.move(from.x, from.y);
  await page.mouse.down();
  await page.mouse.move(from.x + 6, from.y + 8, { steps: 3 });
  await page.mouse.move(z.x + z.width / 2, z.y + z.height / 2, { steps: 12 });
  await page.mouse.up();
  if (key) await page.keyboard.up(key);
  try {
    return await (await page.waitForFunction(() => window.__dropped, undefined, { timeout: 4000 })).jsonValue();
  } catch { return undefined; }
}
const live = (page) => page.evaluate(() => ({
  sourceFile: document.querySelectorAll("[data-sphinx-source-file$='doc.md']").length,
  previewDocument: document.querySelectorAll("[data-sphinx-preview-document^='file:']").length,
  plantumlBase: document.querySelectorAll("[data-plantuml-base]").length,
  localSrc: [...document.querySelectorAll("#sphinx-myst-preview-content img")].filter((i) => (i.getAttribute("src") || "").startsWith("file:")).length,
}));

(async () => {
  fs.mkdirSync(docDir, { recursive: true });
  for (const [name, text] of Object.entries(FILES)) {
    fs.mkdirSync(path.dirname(path.join(docDir, name)), { recursive: true });
    fs.writeFileSync(path.join(docDir, name), text);
  }
  const pagePath = await buildPage(SOURCE, undefined, path.join(docDir, "seed.html"), FILES);
  const browser = await launch({ skip: (m) => { throw new Error(m); } });
  const errors = [];
  const summary = {};
  try {
    const fresh = async (withSource) => {
      const page = await openPage(browser, pagePath, async (tab) => { tab.on("pageerror", (e) => errors.push(mask(e.message))); });
      await page.setViewportSize({ width: 900, height: 700 });
      await page.waitForFunction(() => [...document.images].every((i) => i.complete), undefined, { timeout: 30000 });
      await hintOver(page);
      if (withSource) await hostSays(page, { type: "previewSourceText", text: SOURCE });
      await drawn(page);
      return page;
    };

    // ---- copies
    let page = await fresh(true);
    const before = await live(page);
    summary.liveBefore = before;
    summary.livePageLeaks = leaks(await page.content());

    await sentinel(page);
    await select(page, CONTENT);
    let clip = await clipboardAfterCtrlC(page);
    record("C1 raw copy of the content (real Ctrl+C, Ctrl+V)", clip, { plainIsSource: (clip["text/plain"] || "").replaceAll("\r\n", "\n") === SOURCE });
    const rawHtml = clip["text/html"] || "";
    await sentinel(page);
    await page.keyboard.press("Control+a");
    clip = await clipboardAfterCtrlC(page);
    record("C1 raw copy after real Ctrl+A (whole page)", clip, { plainIsSource: (clip["text/plain"] || "").replaceAll("\r\n", "\n") === SOURCE, htmlHasScript: /<script/i.test(clip["text/html"] || "") });
    await page.context().close();

    page = await fresh(false);
    await sentinel(page);
    await select(page, CONTENT);
    let shown = await page.evaluate(() => window.getSelection().toString());
    clip = await clipboardAfterCtrlC(page);
    record("C2 no source text yet", clip, { plainIsShown: (clip["text/plain"] || "").replaceAll("\r\n", "\n") === shown.replaceAll("\r\n", "\n") });
    await sentinel(page);
    await page.keyboard.press("Control+a");
    clip = await clipboardAfterCtrlC(page);
    record("C2 no source text, Ctrl+A", clip, { htmlHasScript: /<script/i.test(clip["text/html"] || "") });
    await page.context().close();

    page = await fresh(true);
    await page.evaluate((root) => {
      const chip = document.createElement("span");
      chip.className = "okf-chip";
      chip.setAttribute("data-sphinx-source-file", document.querySelector("[data-sphinx-source-file]").getAttribute("data-sphinx-source-file"));
      chip.textContent = "chip words";
      document.querySelector(root).append(chip);
    }, CONTENT);
    await sentinel(page);
    await select(page, `${CONTENT} .okf-chip`);
    clip = await clipboardAfterCtrlC(page);
    record("C2 selection in chrome only", clip, { plain: clip["text/plain"] });
    await page.click("[data-sphinx-preview-edit-toggle]");
    await page.click(`${CONTENT} p[data-line]`, { modifiers: ["Shift"] });
    await page.waitForSelector("[data-sphinx-preview-block-selected]");
    await sentinel(page);
    await select(page, `${CONTENT} table`);
    shown = await page.evaluate(() => window.getSelection().toString());
    clip = await clipboardAfterCtrlC(page);
    record("C2 block selection active, keyboard Ctrl+C (block copy)", clip, { plain: mask(clip["text/plain"] || "") });
    await sentinel(page);
    await select(page, `${CONTENT} table`);
    shown = await page.evaluate(() => window.getSelection().toString());
    await page.waitForSelector("[data-sphinx-preview-block-selected]");
    const menu = await page.evaluate(() => {
      let out;
      window.addEventListener("copy", (e) => { out = { "text/plain": e.clipboardData.getData("text/plain"), "text/html": e.clipboardData.getData("text/html"), prevented: String(e.defaultPrevented) }; }, { once: true });
      document.execCommand("copy");
      return out;
    });
    record("C2 block selection active, menu Copy", menu, { prevented: menu.prevented, plainIsShown: menu["text/plain"].replaceAll("\r\n", "\n") === shown.replaceAll("\r\n", "\n") });
    await page.context().close();

    page = await fresh(true);
    await page.dispatchEvent("[data-sphinx-preview-sbs-toggle]", "click");
    await hostSays(page, { type: "previewBaselineDiff", html: '<p data-line="3" data-end-line="3">Words of the last commit only</p>', hunks: [{ baseStart: 3, baseEnd: 3, start: 3, end: 3 }], available: true });
    await page.waitForSelector("[data-okf-sbs-side=base]");
    await sentinel(page);
    await select(page, "[data-okf-sbs-side=base]", `${CONTENT} table`);
    clip = await clipboardAfterCtrlC(page);
    record("C2 edge in the old side of a card", clip, { htmlHasOldSide: (clip["text/html"] || "").includes("last commit only") });
    await page.context().close();

    // ---- text control stays native
    page = await fresh(true);
    await page.evaluate((root) => {
      const f = document.createElement("textarea"); f.value = "a field value"; f.id = "vr-field";
      document.querySelector(root).append(f);
      window.addEventListener("copy", (e) => { window.__prevented = e.defaultPrevented; });
    }, CONTENT);
    await page.focus("#vr-field");
    await page.locator("#vr-field").selectText();
    await page.keyboard.press("Control+c");
    summary.textControlCopyPrevented = await page.evaluate(() => window.__prevented);
    await page.context().close();

    // ---- drags of selected text
    page = await fresh(true);
    const pointIn = (selector) => page.evaluate((sel) => {
      const el = document.querySelector(sel);
      el.scrollIntoView({ block: "center" });
      const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
      const node = walker.nextNode();
      const r = document.createRange(); r.setStart(node, 0); r.setEnd(node, Math.min(4, node.length));
      const b = r.getClientRects()[0];
      return { x: b.x + b.width / 2, y: b.y + b.height / 2 };
    }, selector);
    await select(page, `${CONTENT} > p[data-line]`, `${CONTENT} table`);
    let from = await pointIn(`${CONTENT} > p[data-line]`);
    let dropped = await drag(page, from);
    record("C3 drag of selected text (paragraph and table)", dropped ?? {}, { dropped: !!dropped });
    await select(page, CONTENT);
    from = await pointIn(`${CONTENT} > p[data-line]`);
    dropped = await drag(page, from);
    record("C3 drag of all the content selected", dropped ?? {}, { dropped: !!dropped });
    await page.evaluate(() => window.getSelection().removeAllRanges());

    // ---- drags of every link and image of the content, nothing selected
    const targets = await page.evaluate((root) => [...document.querySelectorAll(`${root} a[href], ${root} img`)].map((el, i) => {
      el.setAttribute("data-vr-target", String(i));
      return { i, tag: el.tagName.toLowerCase(), name: el.getAttribute("alt") || el.textContent.trim().slice(0, 30) || el.className, hrefKind: el.tagName === "A" ? (el.getAttribute("href") || "").replace(/^([a-z]+:|#)?.*$/is, "$1") || "relative" : "" };
    }), CONTENT);
    for (const t of targets) {
      const sel = `[data-vr-target="${t.i}"]`;
      await page.evaluate(() => window.getSelection().removeAllRanges());
      const loc = page.locator(sel);
      const box = await loc.scrollIntoViewIfNeeded({ timeout: 3000 }).then(() => loc.boundingBox()).catch(() => null);
      if (!box || box.width < 2 || box.height < 2) { results.push({ label: `drag ${t.tag} ${t.name}`, skipped: "not visible" }); continue; }
      const point = t.tag === "img" ? { x: box.x + box.width / 2, y: box.y + box.height / 2 }
        : await page.evaluate((s) => { const r = document.querySelector(s).getClientRects()[0]; return { x: r.x + Math.min(r.width / 2, 12), y: r.y + r.height / 2 }; }, sel);
      let d = await drag(page, point, t.tag === "img" ? "Control" : undefined);
      if (!d && t.tag === "img") d = await drag(page, point);
      record(`C3 drag ${t.tag}[${t.hrefKind}] "${mask(t.name)}"`, d ?? {}, { dropped: !!d, plain: d ? mask(d["text/plain"] ?? "").slice(0, 80) : undefined, uris: d ? mask(d["text/uri-list"] ?? "") : undefined });
    }
    // ---- live page and block editor after copies and drags
    await select(page, `${CONTENT} > p[data-line]`);
    await page.keyboard.press("Control+c");
    summary.liveAfter = await live(page);
    await page.evaluate(() => window.getSelection().removeAllRanges());
    await page.click("[data-sphinx-preview-edit-toggle]");
    await page.click(`${CONTENT} > p[data-line]`);
    await page.waitForFunction(() => window.__posted.some((m) => m.type === "previewEditOpen"), undefined, { timeout: 15000 });
    summary.clickOpensEditor = true;
    await page.context().close();

    // ---- C5 paste back: real Ctrl+C of a raw copy, real Ctrl+V into the block editor
    page = await fresh(true);
    await sentinel(page);
    await select(page, `${CONTENT} > p[data-line]`, `${CONTENT} img[alt="Local picture"]`);
    await page.keyboard.press("Control+c");
    await page.evaluate(() => window.getSelection().removeAllRanges());
    await page.click("[data-sphinx-preview-edit-toggle]");
    await page.click(`${CONTENT} > p:last-of-type`);
    await page.waitForFunction(() => window.__posted.some((m) => m.type === "previewEditOpen"), undefined, { timeout: 15000 });
    const open = (await posted(page, "previewEditOpen"))[0];
    await hostSays(page, { type: "previewEditSource", documentId: open.documentId, revision: open.revision, requestId: open.requestId, editId: open.editId, originalText: "Closing line.\n" });
    const editor = await page.waitForSelector("textarea", { timeout: 8000 }).catch(() => null);
    if (editor) {
      await editor.focus();
      await page.keyboard.press("Control+a");
      await page.keyboard.press("Control+v");
      await page.waitForFunction(() => window.__posted.some((m) => m.type === "previewPasteHtml"), undefined, { timeout: 8000 }).catch(() => undefined);
      const paste = (await posted(page, "previewPasteHtml"))[0];
      if (paste) {
        const md = htmlToMarkdown(paste.html);
        record("C5 paste into the block editor (html sent to the host and its Markdown)", { "text/html": paste.html, markdown: md }, { markdown: md.length, pasted: mask(md) });
      } else summary.c5 = "no previewPasteHtml posted";
    } else summary.c5 = "no editor";
    summary.c5FromRawCopyHtml = mask(htmlToMarkdown(rawHtml)).slice(0, 700);
    await page.context().close();

    // ---- export: real Export button, the page's snapshot, the host's builder
    page = await fresh(true);
    await page.click("[data-sphinx-preview-export]");
    await page.waitForFunction(() => window.__posted.some((m) => m.type === "previewExportHtml"), undefined, { timeout: 20000 });
    const message = (await posted(page, "previewExportHtml"))[0];
    const images = new Map();
    for (const src of collectImageSources(message.snapshot)) {
      try { images.set(src, "data:image/svg+xml;base64," + fs.readFileSync(require("node:url").fileURLToPath(src)).toString("base64")); } catch { /* missing */ }
    }
    const built = buildHtmlExport(message.snapshot, { stem: "doc", maxContentWidth: 900, imageData: (s) => images.get(s) });
    const body = built.html.slice(built.html.indexOf("<body"));
    record("C4 exported file (whole)", { "text/html": built.html }, { snapshotHadLeak: leaks(message.snapshot.contentHtml).length > 0, snapshotHadPlantumlBase: message.snapshot.contentHtml.includes("data-plantuml-base"), exportHasPlantumlBase: body.includes("data-plantuml-base") });
    await page.context().close();
  } finally {
    await browser.close();
    fs.rmSync(base, { recursive: true, force: true, maxRetries: 5 });
  }
  console.log(JSON.stringify({ summary, errors }));
  for (const r of results) console.log(JSON.stringify(r));
})().catch((e) => { console.error(mask(e.stack || e)); fs.rmSync(base, { recursive: true, force: true }); process.exitCode = 1; });
