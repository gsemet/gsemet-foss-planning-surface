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
  "```{contents}\n```", "", "## Second", "", "```python\nprint('x')\n```", "", "Closing line.", "",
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
async function clipboardAfterCtrlC_noCopy(page) {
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

    const page = await openPage(browser, pagePath);
    await page.setViewportSize({ width: 900, height: 700 });
    await hintOver(page);
    await hostSays(page, { type: "previewSourceText", text: SOURCE });
    await sentinel(page);
    await select(page, `${CONTENT} table`);
    await page.keyboard.press("Control+x");
    let clip = await clipboardAfterCtrlC_noCopy(page);
    record("Ctrl+X on a content selection in reading mode", clip, { plain: mask(clip["text/plain"] || "") });
    await sentinel(page);
    await select(page, `${CONTENT} table`);
    await page.evaluate(() => document.execCommand("cut"));
    clip = await clipboardAfterCtrlC_noCopy(page);
    record("execCommand cut (menu Cut)", clip, { plain: mask(clip["text/plain"] || "") });
  } finally {
    await browser.close();
    fs.rmSync(base, { recursive: true, force: true, maxRetries: 5 });
  }
  console.log(JSON.stringify({ summary, errors }));
  for (const r of results) console.log(JSON.stringify(r));
})().catch((e) => { console.error(mask(e.stack || e)); fs.rmSync(base, { recursive: true, force: true }); process.exitCode = 1; });
