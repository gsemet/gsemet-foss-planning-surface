// CR-692 verifier probe: in the built preview page in a real Chromium, content patches in a row on a
// chunked document (no footnote, which turns chunking off), so that delta patches are planned.
// Derived from probe-detached.js: (1) an open blank-line editor
// detached by a whole content replacement, for every blank-line block of the mixed document; (2) delta
// and whole content patches in a row. After each, the DOM position of every blank-line block and the
// line it stands for. Run once per build and compare the outputs.
//
// Usage: node probe-detached.js <root of the build> <root that has node_modules> <out.json>
"use strict";
const fs = require("node:fs");
const path = require("node:path");

const [root, modulesRoot, outFile] = process.argv.slice(2);
const load = (...parts) => require(path.join(root, "out", ...parts));
const { chromium } = require(path.join(modulesRoot, "node_modules", "playwright-core"));
const { buildPage, openPage, drawn, recordOfPage } = load("test", "page", "chromiumPage.js");
const { planContentPatch } = load("src", "core", "preview", "contentPatch.js");
const { planContentPatchDelta } = load("src", "core", "preview", "contentPatchDelta.js");

// The documents are those of probe-positions.js.
const source = fs.readFileSync(path.join(__dirname, "probe-positions.js"), "utf8");
const section = source.slice(source.indexOf("const B ="), source.indexOf("// ---- the page"));
const { mixed } = new Function(section + "; return { mixed, randomDoc };")();

const dump = (page) => page.evaluate(() => {
  const content = document.querySelector("#sphinx-myst-preview-content");
  const rows = [];
  const walk = (element, depth) => {
    const tag = element.tagName.toLowerCase();
    if (tag === "svg" || tag === "script" || tag === "style") return;
    const cls = String(element.getAttribute("class") ?? "").trim();
    if (/sphinx-preview-(insert-point|move|delete|edit-palette)/.test(cls)) return;
    const line = element.getAttribute("data-sphinx-source-line");
    rows.push(`${"  ".repeat(depth)}${tag}${cls ? "." + cls.split(/\s+/).join(".") : ""}${line ? "@" + line : ""}`);
    if (cls.includes("sphinx-preview-blank-lines") || cls.includes("block-editor-host")) return;
    for (const child of element.children) walk(child, depth + 1);
  };
  walk(content, 0);
  return rows.join("\n");
});

/** The line of each blank-line block, from the request its delete button posts; the request is refused. */
async function lines(page) {
  const count = await page.evaluate(() => document.querySelectorAll(".sphinx-preview-blank-lines").length);
  const found = [];
  for (let index = 0; index < count; index += 1) {
    found.push(await page.evaluate((i) => {
      const before = window.__posted.length;
      document.querySelectorAll(".sphinx-preview-blank-lines")[i].querySelector("button").click();
      const request = window.__posted.slice(before).find((message) => message.type === "previewBlankRunDelete");
      if (!request) return "no request";
      window.dispatchEvent(new MessageEvent("message", { data: {
        type: "previewBlocksResult", documentId: request.documentId, revision: request.revision, requestId: request.requestId,
        op: "delete-blank-lines", ok: false,
      } }));
      return request.line;
    }, index));
  }
  return found.join(",");
}

const send = (page, extra) => page.evaluate((data) => {
  const ready = window.__posted.find((message) => message.type === "previewReady");
  const seen = window.__revision ?? { revision: ready.revision, requestId: ready.requestId };
  const next = { revision: seen.revision + 1, requestId: seen.requestId + 1 };
  window.__revision = next;
  window.dispatchEvent(new MessageEvent("message", { data: {
    type: "previewContentPatch", documentId: ready.documentId, ...seen, next, status: "success", label: "ok", diagnostics: [], ...data,
  } }));
}, extra);

const failures = (page) => page.evaluate(() => window.__posted.filter((m) => m.type === "previewContentPatchFailed").length);

(async () => {
  const browser = await chromium.launch();
  const steps = [];
  const errors = [];
  const open = async (pagePath) => {
    const page = await openPage(browser, pagePath);
    page.on("pageerror", (error) => errors.push(String(error)));
    await page.evaluate(() => document.querySelector("[data-sphinx-preview-edit-toggle]").click());
    await page.waitForSelector("[data-sphinx-preview-edit-toggle][data-edit-mode='on']", { state: "attached" });
    await drawn(page);
    return page;
  };

  const { sections } = load("test", "core", "render", "incrementalCorpus.js");
  // Filler sections after the containers, so the page is chunked and a delta can be planned.
  const text = `${mixed({ front: false, leading: true })}\n${sections(40).join("\n\n")}\n`;
  const swapped = text.replace("Intro.", "Intro.\n\nAdded above.").replace("Last.", "Last changed.").replace("Sep 0.", "Sep zero.");
  const oldPath = await buildPage(text);
  const newPath = await buildPage(swapped, undefined, oldPath);
  const whole = planContentPatch(fs.readFileSync(oldPath, "utf8"), fs.readFileSync(newPath, "utf8"));
  if (!whole) throw new Error("no whole content patch");

  let detached = 0;
  const total = 0;

  // Patches in a row, delta when the planner makes one.
  const edits = [
    ["next to a run", (t) => t.replace("Note 3 b.", "Note 3 b changed.")],
    ["far from runs", (t) => t.replace("Sep 5.", "Sep five.")],
    ["lines added above", (t) => t.replace("Intro.", "Intro.\n\nMore.\n\nStill more.")],
    ["blank lines added in an item", (t) => t.replace("  Item 4 b.", "\n\n  Item 4 b.")],
    ["blank lines removed in a quote", (t) => t.replace("> Quote 1 a.\n>\n>\n>\n", "> Quote 1 a.\n>\n")],
    ["lines removed above", (t) => t.replace("More.\n\n", "")],
    ["a card changed", (t) => t.replace("Card 8 b.", "Card 8 b changed.")],
    ["tab changed", (t) => t.replace("Tab 24 b.", "Tab 24 b changed.")],
    ["dropdown changed", (t) => t.replace("DO 17 b.", "DO 17 b changed.")],
    ["last changed", (t) => t.replace("Last.", "Last!")],
    ["a late section changed", (t) => t.replace("Body paragraph 120 ", "Body paragraph one hundred and twenty ")],
    ["lines added at the top again", (t) => t.replace("Intro.", "Intro.\n\nTop again.")],
    ["a container removed", (t) => t.replace(/```\{note\}\nNote 3 a\.[\s\S]*?```\n/, "")],
    ["heading level changed", (t) => t.replace("## Section B", "### Section B")],
  ];
  const chunked = `${mixed({ front: false, leading: true }).replace(/\[\^[a-z0-9]+\]:?/g, "x")}\n${sections(150).join("\n\n")}\n`;
  const chunkedPath = await buildPage(chunked, undefined, oldPath);
  // buildPage writes every later page beside the first one over the same file: keep a copy to load.
  const startPath = path.join(path.dirname(chunkedPath), "start.html");
  fs.copyFileSync(chunkedPath, startPath);
  let current = chunked;
  let currentRecord = recordOfPage(chunkedPath);
  let currentHtml = fs.readFileSync(chunkedPath, "utf8");
  const page = await open(startPath);
  let kinds = { delta: 0, whole: 0 };
  for (const [what, edit] of edits) {
    const next = edit(current);
    if (next === current) throw new Error(`the edit "${what}" changes nothing`);
    const nextPath = await buildPage(next, undefined, oldPath);
    const nextHtml = fs.readFileSync(nextPath, "utf8");
    const record = recordOfPage(nextPath);
    const delta = planContentPatchDelta(currentRecord, record);
    const full = planContentPatch(currentHtml, nextHtml);
    if (!full) throw new Error(`no patch for "${what}"`);
    kinds[delta ? "delta" : "whole"] += 1;
    await send(page, delta ? { contentHtml: "", delta } : { contentHtml: full.contentHtml });
    await drawn(page);
    await page.waitForTimeout(200);
    steps.push({ name: `patch: ${what} (${delta ? "delta" : "whole"})`, state: await lines(page), tree: await dump(page), failed: await failures(page) });
    currentRecord = record;
    currentHtml = nextHtml;
    current = next;
  }
  fs.writeFileSync(outFile, JSON.stringify({ steps, errors, total, detached, kinds }, null, 1));
  console.log(`blocks ${total}, editors detached and put back ${detached}, patches ${JSON.stringify(kinds)}, steps ${steps.length}, page errors ${errors.length}`);
  await browser.close();
  process.exit(0);
})().catch((error) => { console.error(error); process.exit(1); });
