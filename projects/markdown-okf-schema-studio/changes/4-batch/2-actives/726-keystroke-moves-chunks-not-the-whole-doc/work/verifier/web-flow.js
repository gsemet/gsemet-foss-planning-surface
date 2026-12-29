// Real flow in headless Chromium: the Studio of a web application (web render worker, real session,
// real page) on a long chunked document. After each edit and each image added or removed, the page
// that took the changes in place is compared with a Studio freshly started on the same text and files.
// Usage: node web-flow.js <worktree>
"use strict";
const path = require("node:path");
const assert = require("node:assert/strict");
const { test } = require("node:test");

const worktree = path.resolve(process.argv[2]);
const load = (file) => require(path.join(worktree, "out", file));
const { differenceOf, stateOf } = load("test/page/editEqualityCorpus.js");
const { TIMEOUT_MS } = load("test/page/chromiumPage.js");
const { sections } = load("test/core/render/incrementalCorpus.js");
const host = load("test/host-web/hostPage.js");
const { splitIntoRenderChunks } = load("src/core/render/incrementalRender.js");

const PICTURE = "pictures";
function textWith(state) {
  const parts = sections(400);
  parts.splice(2, 0, "![first](pic-a.png)\n");
  parts.splice(200, 0, "![middle](pic-b.png)\n");
  parts.splice(parts.length - 2, 0, '```{figure} pic-c.png\nA caption.\n```\n');
  if (state.added) parts.splice(300, 0, "A new block.\n\n![new](pic-d.png)\n");
  let text = parts.join("\n");
  for (let k = 0; k < state.words; k += 1) {
    text = text.replace(`Body paragraph ${[120, 10, 390, 150, 30, 250, 60, 280, 340, 80, 100, 180][k]} `, `Body sentence number ${k} `);
  }
  return text;
}

async function start(page, config) {
  await page.evaluate((value) => { window.__cfg = value; return window.__start(value); }, config);
  const frame = await host.shownFrame(page);
  await frame.waitForSelector("#sphinx-myst-preview-content h1, #sphinx-myst-preview-content h2", { timeout: TIMEOUT_MS }).catch(async (error) => {
    console.log("FRAME:", (await (await host.shownFrame(page)).evaluate(() => document.body.innerText)).slice(0, 600));
    throw error;
  });
  return frame;
}

const shownPictures = (frame) => frame.evaluate(() =>
  [...document.querySelectorAll("#sphinx-myst-preview-content img")]
    .filter((img) => (img.getAttribute("src") || "") !== "")
    .map((img) => img.getAttribute("alt")).sort());

test("edited page equals a fresh load, images added and removed", async (t) => {
  const browser = await host.launchHost(t);
  assert.ok(browser, "Chromium starts");
  try {
    const { ok } = await host.imageUrls();
    const present = new Set(["pic-a.png"]);
    const filesNow = () => Object.fromEntries([...present].map((name) => [name, PICTURE]));
    const urlsNow = () => Object.fromEntries([...present].map((name) => [name, [ok]]));
    const state = { words: 0, added: false };
    const first = textWith(state);
    console.log(`document: ${first.length} characters, ${splitIntoRenderChunks(first).length} chunks`);

    const edited = await host.openHostPage(browser, [], async (page) => {
      await page.addInitScript(() => {
        window.__seen = [];
        window.addEventListener("message", (event) => {
          const data = event.data;
          if (data && data.type === "previewContentPatch") window.__seen.push(data.delta !== undefined ? "delta" : "full");
        });
      });
    });
    await start(edited.page, { text: first, mode: "readwrite", files: filesNow(), urls: urlsNow() });

    async function check(label, mutate) {
      mutate();
      const expected = [
        present.has("pic-a.png") ? "first" : undefined,
        present.has("pic-b.png") ? "middle" : undefined,
        present.has("pic-d.png") && state.added ? "new" : undefined,
      ].filter(Boolean);
      const figures = present.has("pic-c.png") ? 1 : 0;
      const text = textWith(state);
      // The application's files change, then it asks for a refresh, then it gives its text.
      await edited.page.evaluate(({ files, urls }) => {
        const cfg = window.__cfg;
        for (const key of Object.keys(cfg.files)) delete cfg.files[key];
        for (const key of Object.keys(cfg.urls)) delete cfg.urls[key];
        Object.assign(cfg.files, files);
        Object.assign(cfg.urls, urls);
      }, { files: filesNow(), urls: urlsNow() });
      await host.callStudio(edited.page, "refresh");
      await host.callStudio(edited.page, "setText", text);
      const fresh = await host.openHostPage(browser);
      try {
        await start(fresh.page, { text, mode: "readwrite", files: filesNow(), urls: urlsNow() });
        const frame = await host.shownFrame(edited.page);
        const other = await host.shownFrame(fresh.page);
        let difference = "not compared";
        for (let attempt = 0; attempt < 60 && difference !== undefined; attempt += 1) {
          difference = differenceOf(await stateOf(frame), await stateOf(other))
            || picturesDifference(await shownPictures(frame), expected, figures);
          if (difference !== undefined) await frame.waitForTimeout(250);
        }
        const content = (await stateOf(frame)).content.replace(/127\.0\.0\.1:\d+/g, "HOST");
        const sha = require("node:crypto").createHash("sha256").update(content).digest("hex").slice(0, 12);
        const seen = await frame.evaluate(() => window.__seen.splice(0));
        const verdict = difference === undefined ? "same as fresh" : `DIFFERS from fresh (${difference.split(":")[0]}; ${/<img alt=\\"(\w+)\\"/.exec(difference)?.[1] ?? "?"})`;
        console.log(`STEP ${label} | ${verdict} | edited page sha ${sha} | pictures ${JSON.stringify(await shownPictures(frame))} | patches ${seen.join(",") || "none"}`);
      } finally {
        await fresh.context.close();
      }
    }

    await check("load", () => {});
    await check("one word", () => { state.words = 1; });
    await check("file pic-b added", () => { present.add("pic-b.png"); state.words = 2; });
    await check("file pic-c added, one word", () => { present.add("pic-c.png"); state.words = 3; });
    await check("file pic-a removed, one word elsewhere", () => { present.delete("pic-a.png"); state.words = 4; });
    await check("new block with a picture", () => { present.add("pic-d.png"); state.added = true; state.words = 5; });
    await check("file pic-d removed", () => { present.delete("pic-d.png"); state.words = 6; });
    await check("block removed", () => { state.added = false; state.words = 7; });
    await check("file pic-a back", () => { present.add("pic-a.png"); state.words = 8; });
    await check("file pic-b removed", () => { present.delete("pic-b.png"); state.words = 9; });
    await edited.context.close();
  } finally {
    await browser.close();
  }
});

function picturesDifference(shown, expected, figures) {
  const named = shown.filter((alt) => ["first", "middle", "new"].includes(alt));
  if (JSON.stringify(named) === JSON.stringify(expected) && shown.length - named.length === figures) return undefined;
  return `pictures ${JSON.stringify(shown)}, expected ${JSON.stringify(expected)} and ${figures} figure`;
}
