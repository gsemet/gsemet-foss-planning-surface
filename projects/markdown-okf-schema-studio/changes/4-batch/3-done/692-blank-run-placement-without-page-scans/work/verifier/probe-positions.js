// CR-692 verifier probe: the DOM position of every blank-line block, in the embedded Studio in a real
// Chromium, over the page's own flows. Run once per build (base, head) and compare the two outputs.
//
// Usage: node probe-positions.js <root of the build> <root that has node_modules> <out.json>
"use strict";
const fs = require("node:fs");
const path = require("node:path");

const [root, modulesRoot, outFile] = process.argv.slice(2);
const { chromium } = require(path.join(modulesRoot, "node_modules", "playwright-core"));
const { startHostServer } = require(path.join(root, "out", "test", "host-web", "hostServer.js"));

const PAGE = `<!doctype html><html><head><meta charset="utf-8"><title>p</title></head><body style="margin:0">
<div id="studio" style="width:960px;height:640px"></div>
<script type="module">
import { createStudio } from "/host/index.js";
const app = { changes: [] };
window.__app = app;
window.__start = async (text) => {
  app.studio = await createStudio(document.getElementById("studio"), {
    path: "doc.md", text, mode: "readwrite", theme: "light",
    files: { async read(f) { return f === "doc.md" ? text : null; }, async list() { return []; }, async url() { return null; } },
    onChange: (t) => app.changes.push(t), onOpen: () => {},
  });
};
window.__ready = true;
</script></body></html>`;

// ---- documents ----------------------------------------------------------------------------------
const B = ["", "", ""]; // a separator and two shown blank lines
const CONTAINERS = {
  top: (k) => [`Top ${k} a.`, ...B, `Top ${k} b.`],
  quote: (k) => [`> Quote ${k} a.`, ">", ">", ">", `> Quote ${k} b.`],
  alert: (k) => ["> [!NOTE]", `> Alert ${k} a.`, ">", ">", ">", `> Alert ${k} b.`],
  note: (k) => ["```{note}", `Note ${k} a.`, ...B, `Note ${k} b.`, "```"],
  item: (k) => [`- Item ${k} a.`, ...B, `  Item ${k} b.`],
  between: (k) => [`- Between ${k} a.`, ...B, `- Between ${k} b.`],
  nestedList: (k) => [`- Outer ${k}`, "", `  - Inner ${k} a.`, ...B, `    Inner ${k} b.`, ...B, `  - Inner ${k} c.`],
  ordered: (k) => [`1. One ${k} a.`, ...B, `2. One ${k} b.`, ...B, `   One ${k} c.`],
  card: (k) => ["```{card} Card " + k, `Card ${k} a.`, ...B, `Card ${k} b.`, "```"],
  grid: (k) => ["````{grid} 2", "```{grid-item-card} G" + k, `Grid ${k} a.`, ...B, `Grid ${k} b.`, "```", "",
    "```{grid-item}", `Cell ${k} a.`, ...B, `Cell ${k} b.`, "```", "````"],
  noteList: (k) => ["```{note}", `- NL ${k} a.`, ...B, `  NL ${k} b.`, ...B, `- NL ${k} c.`, "```"],
  quoteList: (k) => [`> - QL ${k} a.`, ">", ">", ">", `>   QL ${k} b.`, ">", ">", ">", `> - QL ${k} c.`],
  listNote: (k) => [`- Holder ${k}`, "", "  ```{note}", `  LN ${k} a.`, ...B, `  LN ${k} b.`, "  ```"],
  listQuote: (k) => [`- Holder q ${k}`, "", `  > LQ ${k} a.`, "  >", "  >", "  >", `  > LQ ${k} b.`],
  noteQuote: (k) => ["````{note}", `> NQ ${k} a.`, ">", ">", ">", `> NQ ${k} b.`, ...B, "```{card}", `NQC ${k} a.`, ...B, `NQC ${k} b.`, "```", "````"],
  definitions: (k) => [`Term ${k}`, `: Def ${k} a.`, ...B, `  Def ${k} b.`],
  dropdownClosed: (k) => ["```{dropdown} Closed " + k, `DC ${k} a.`, ...B, `DC ${k} b.`, "```"],
  dropdownOpen: (k) => ["```{dropdown} Open " + k, ":open:", "", `DO ${k} a.`, ...B, `DO ${k} b.`, "```"],
  fence: (k) => ["```text", `fence ${k}`, "", "", "", "end", "```"],
  table: (k) => ["| a | b |", "|---|---|", `| ${k} | 2 |`, ...B, `After table ${k}.`],
  footnote: (k) => [`Foot ref ${k}[^f${k}].`, "", `[^f${k}]: Foot ${k} a.`, ...B, `    Foot ${k} b.`, ...B, `After foot ${k}.`],
  footInList: (k) => [`- FL ${k}[^g${k}].`, "", `  [^g${k}]: In list ${k} a.`, ...B, `      In list ${k} b.`],
  comment: (k) => ["<!--", `hidden ${k}`, "", "", "", "-->", "", `After comment ${k}.`],
  html: (k) => ["<details>", `<summary>Html ${k}</summary>`, "", `H ${k} a.`, ...B, `H ${k} b.`, "", "</details>"],
  tabs: (k) => ["````{tab-set}", "```{tab-item} T" + k, `Tab ${k} a.`, ...B, `Tab ${k} b.`, "```", "````"],
};
const NAMES = Object.keys(CONTAINERS);

function rng(seed) {
  let s = seed >>> 0;
  return () => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return s / 4294967296; };
}

/** The mixed document: every container once, two of them under headings a reader can fold. */
function mixed({ front, leading }) {
  const lines = [];
  if (front) lines.push("---", "title: Mixed", "type: note", "---");
  if (leading) lines.push("", "", "");
  lines.push("# Title", ...B, "Intro.", "");
  NAMES.forEach((name, index) => {
    if (index === 2) lines.push("## Section A", ...B);
    if (index === 8) lines.push("## Section B", "");
    lines.push(...CONTAINERS[name](index), ...B, `Sep ${index}.`, "");
  });
  lines.push("Last.");
  return lines.join("\n") + "\n";
}

function randomDoc(seed) {
  const r = rng(seed);
  const lines = [];
  if (r() < 0.4) lines.push("---", "title: R", "---");
  if (r() < 0.4) lines.push(...Array(1 + Math.floor(r() * 3)).fill(""));
  const count = 3 + Math.floor(r() * 9);
  for (let i = 0; i < count; i += 1) {
    if (r() < 0.2) lines.push(`## H${i}`, "");
    lines.push(...CONTAINERS[NAMES[Math.floor(r() * NAMES.length)]](i));
    lines.push(...Array(1 + Math.floor(r() * 3)).fill(""));
  }
  lines.push(`Random end ${seed}.`);
  if (r() < 0.3) lines.push("", "", "");
  return lines.join("\n") + "\n";
}

// ---- the page -----------------------------------------------------------------------------------
const dump = (frame) => frame.evaluate(() => {
  const content = document.querySelector("#sphinx-myst-preview-content");
  const rows = [];
  const walk = (element, depth) => {
    const tag = element.tagName.toLowerCase();
    if (tag === "svg" || tag === "script" || tag === "style") return;
    const cls = String(element.getAttribute("class") ?? "").trim();
    const line = element.getAttribute("data-sphinx-source-line");
    const attrs = ["open", "hidden", "data-okf-folded", "data-okf-fold"]
      .filter((name) => element.hasAttribute(name)).map((name) => `${name}=${element.getAttribute(name)}`);
    const text = element.childElementCount === 0 ? (element.textContent ?? "").trim().slice(0, 40) : "";
    rows.push(`${"  ".repeat(depth)}${tag}${cls ? "." + cls.split(/\s+/).join(".") : ""}${line ? "@" + line : ""}${attrs.length ? " [" + attrs.join(" ") + "]" : ""}${text ? ' "' + text + '"' : ""}`);
    if (cls.split(/\s+/).includes("sphinx-preview-blank-lines")) return;
    for (const child of element.children) walk(child, depth + 1);
  };
  walk(content, 0);
  return rows.join("\n");
});

const blankSummary = (tree) => {
  const stack = [];
  const holders = [];
  for (const row of tree.split("\n")) {
    const depth = (row.length - row.trimStart().length) / 2;
    const name = row.trim().split(/[@ ]/)[0];
    stack.length = depth;
    if (name.includes("sphinx-preview-blank-lines")) holders.push(stack.slice(1).join(" > ") || "(content)");
    stack[depth] = name;
  }
  return holders;
};

async function stable(page, frame) {
  let last = await dump(frame);
  for (let same = 0, tries = 0; same < 4 && tries < 100; tries += 1) {
    await page.waitForTimeout(150);
    const next = await dump(frame);
    same = next === last ? same + 1 : 0;
    last = next;
  }
  return last;
}

(async () => {
  const server = await startHostServer((url, response) => {
    if (url.pathname !== "/") return false;
    response.writeHead(200, { "content-type": "text/html" }).end(PAGE);
    return true;
  });
  const browser = await chromium.launch();
  const steps = [];
  const errors = [];

  async function session(text, act) {
    const context = await browser.newContext({ viewport: { width: 1000, height: 700 } });
    const page = await context.newPage();
    page.on("pageerror", (error) => errors.push(String(error)));
    await page.goto(server.origin + "/");
    await page.waitForFunction(() => window.__ready === true);
    await page.evaluate((value) => window.__start(value), text);
    const frame = await (await page.waitForSelector("#studio iframe")).contentFrame();
    await frame.waitForSelector("#sphinx-myst-preview-content p", { state: "attached" });
    await act(page, frame);
    await context.close();
  }

  const record = async (page, frame, name) => {
    const tree = await stable(page, frame);
    const holders = blankSummary(tree);
    steps.push({ name, blocks: holders.length, holders, tree });
    return tree;
  };
  const setText = async (page, frame, text, marker) => {
    await page.evaluate((value) => window.__app.studio.setText(value), text);
    if (marker) await frame.waitForFunction((wanted) => document.querySelector("#sphinx-myst-preview-content").textContent.includes(wanted), marker);
    await page.waitForTimeout(300);
  };
  const editToggle = async (frame, to) => {
    await frame.evaluate(() => document.querySelector("[data-sphinx-preview-edit-toggle]").click());
    await frame.waitForSelector(`[data-sphinx-preview-edit-toggle][data-edit-mode='${to}']`, { state: "attached" });
  };
  const jsClick = (frame, selector, index) => frame.evaluate(([s, i]) => {
    const found = document.querySelectorAll(s)[i];
    if (!found) return false;
    found.click();
    return true;
  }, [selector, index]);

  for (const variant of [{ front: false, leading: true }, { front: true, leading: false }, { front: true, leading: true }]) {
    const key = `front=${variant.front} leading=${variant.leading}`;
    const base = mixed(variant);
    await session(base, async (page, frame) => {
      await record(page, frame, `${key}: reading`);
      await editToggle(frame, "on");
      await record(page, frame, `${key}: edit on`);

      // Patches that touch a run.
      let text = base.replace("Note 3 b.", "Note 3 b changed.");
      await setText(page, frame, text, "Note 3 b changed.");
      await record(page, frame, `${key}: patch next to a run in an admonition`);
      text = text.replace("  Item 4 b.", "\n\n  Item 4 b grown.");
      await setText(page, frame, text, "Item 4 b grown.");
      await record(page, frame, `${key}: two more blank lines in a list item`);
      text = text.replace("Card 8 a.\n", "Card 8 a changed.\n");
      await setText(page, frame, text, "Card 8 a changed.");
      await record(page, frame, `${key}: patch in a card`);
      text = text.replace("Intro.", "Intro.\n\nAdded paragraph.\n\nAdded second.");
      await setText(page, frame, text, "Added second.");
      await record(page, frame, `${key}: lines added above`);
      text = text.replace("Added paragraph.\n\n", "");
      await setText(page, frame, text);
      await record(page, frame, `${key}: lines removed above`);

      // Sections folded and opened.
      const folds = await frame.evaluate(() => document.querySelectorAll("[data-okf-fold-toggle]").length);
      for (let index = folds - 1; index >= 0; index -= 1) {
        await jsClick(frame, "[data-okf-fold-toggle]", index);
        await record(page, frame, `${key}: section ${index} of ${folds} folded`);
        await jsClick(frame, "[data-okf-fold-toggle]", index);
        await record(page, frame, `${key}: section ${index} of ${folds} opened`);
      }
      // Dropdowns opened and closed.
      const dropdowns = await frame.evaluate(() => document.querySelectorAll("#sphinx-myst-preview-content details > summary").length);
      for (let index = 0; index < dropdowns; index += 1) {
        await jsClick(frame, "#sphinx-myst-preview-content details > summary", index);
        await record(page, frame, `${key}: dropdown ${index} of ${dropdowns} toggled`);
        await jsClick(frame, "#sphinx-myst-preview-content details > summary", index);
        await record(page, frame, `${key}: dropdown ${index} of ${dropdowns} toggled back`);
      }

      await editToggle(frame, "off");
      await record(page, frame, `${key}: edit off`);
      await editToggle(frame, "on");
      await record(page, frame, `${key}: edit on again`);

      // An open blank-line editor detached by a render: in a quote, a list item, a card, a nested list.
      const count = await frame.evaluate(() => document.querySelectorAll(".sphinx-preview-blank-lines").length);
      const picks = [0, 3, 6, 9, 12, 15, 19, 24, 30, 36].filter((i) => i < count);
      for (const pick of picks) {
        await setText(page, frame, text);
        await stable(page, frame);
        await jsClick(frame, ".sphinx-preview-blank-lines", pick);
        await page.waitForTimeout(250);
        const opened = await frame.evaluate(() => document.querySelectorAll("#sphinx-myst-preview-content textarea").length);
        const marker = `Rewritten ${pick}.`;
        const rewritten = text.replace("Intro.", marker).replace("Sep 0.", "Sep zero.").replace("Last.", `Last ${pick}.`);
        const state = () => frame.evaluate(([wanted]) => {
          const content = document.querySelector("#sphinx-myst-preview-content");
          return `rendered=${content.textContent.includes(wanted)} textareas=${content.querySelectorAll("textarea").length}`;
        }, [marker]);
        await setText(page, frame, rewritten);
        await record(page, frame, `${key}: open editor ${pick} (textareas ${opened}), text changed: ${await state()}`);
        await frame.evaluate(() => {
          const select = document.querySelector("select.sphinx-preview-edit-palette-mode");
          if (!select) return;
          select.selectedIndex = (select.selectedIndex + 1) % select.options.length;
          select.dispatchEvent(new Event("change", { bubbles: true }));
        });
        await page.waitForTimeout(500);
        await record(page, frame, `${key}: open editor ${pick}, palette mode changed: ${await state()}`);
        await page.evaluate(() => window.__app.studio.setTheme("dark"));
        await page.waitForTimeout(500);
        await record(page, frame, `${key}: open editor ${pick}, theme changed: ${await state()}`);
        await page.evaluate(() => window.__app.studio.setTheme("light"));
        await page.evaluate(() => window.__app.studio.refresh());
        await page.waitForTimeout(500);
        await record(page, frame, `${key}: open editor ${pick}, refreshed: ${await state()}`);
        await frame.evaluate(() => {
          const area = document.querySelector("#sphinx-myst-preview-content textarea");
          area?.dispatchEvent(new KeyboardEvent("keydown", { key: "Escape", bubbles: true }));
        });
        await page.waitForTimeout(250);
        await record(page, frame, `${key}: editor ${pick} closed by Escape`);
      }

      // The line each block stands for: its delete button, the change the application hears, then back.
      await setText(page, frame, text);
      await stable(page, frame);
      const total = await frame.evaluate(() => document.querySelectorAll(".sphinx-preview-blank-lines").length);
      const lines = [];
      for (let index = 0; index < total; index += 1) {
        const before = await page.evaluate(() => window.__app.changes.length);
        await jsClick(frame, ".sphinx-preview-blank-lines button", index);
        let changed;
        try {
          await page.waitForFunction((n) => window.__app.changes.length > n, before, { timeout: 4000 });
          changed = await page.evaluate(() => window.__app.changes.at(-1));
        } catch { lines.push("no change"); continue; }
        const was = text.split("\n");
        const now = changed.split("\n");
        const at = was.findIndex((line, i) => line !== now[i]);
        lines.push(`removed ${was.length - now.length} at or before line ${at + 1}`);
        await stable(page, frame);
        await setText(page, frame, text);
        await stable(page, frame);
      }
      steps.push({ name: `${key}: line of each block`, blocks: total, holders: [], tree: lines.join("\n") });
    });
  }

  await session(mixed({ front: false, leading: false }), async (page, frame) => {
    await editToggle(frame, "on");
    for (let seed = 1; seed <= 150; seed += 1) {
      const text = randomDoc(seed);
      await setText(page, frame, text, `Random end ${seed}.`);
      await record(page, frame, `random ${seed}: content rendered again`);
      if (seed % 3 === 0) {
        await editToggle(frame, "off");
        await editToggle(frame, "on");
        await record(page, frame, `random ${seed}: edit mode off and on`);
      }
      if (seed % 2 === 0) {
        await setText(page, frame, text.replace("a.", "a edited."), "a edited.").catch(() => {});
        await record(page, frame, `random ${seed}: small patch`);
      }
    }
  });

  fs.writeFileSync(outFile, JSON.stringify({ steps, errors }, null, 1));
  console.log(`steps ${steps.length}, blank blocks in all steps ${steps.reduce((n, s) => n + s.blocks, 0)}, page errors ${errors.length}`);
  await browser.close();
  await server.stop();
})().catch((error) => { console.error(error); process.exit(1); });
