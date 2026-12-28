// CR-730 verification: where the blank-line blocks are on generated documents with every container,
// with the page script of the current directory's src. Run from the base mirror, then from the head:
//   node --import ./scripts/register-myst-patches.mjs <this file> <label> <first seed> <documents>
// Writes placement-<label>.json beside this script: for each document and state, the position of
// every blank-line block (its path of child indexes from the content root) and a hash of the content.
import { createHash } from "node:crypto";
import * as fs from "node:fs";
import { createRequire } from "node:module";
import * as path from "node:path";
import { fileURLToPath } from "node:url";

const [label, firstText, countText, sizeText] = process.argv.slice(2);
const here = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(path.join(process.cwd(), "package.json"));
const { buildPage, launch, openPage, recordOfPage } = require(path.join(process.cwd(), "out/test/page/chromiumPage.js"));
const { planContentPatchDelta } = require(path.join(process.cwd(), "out/src/core/preview/contentPatchDelta.js"));
const { planContentPatch } = require(path.join(process.cwd(), "out/src/core/preview/contentPatch.js"));

function seeded(seed) {
  let state = seed;
  return (below) => {
    state = (state + 0x6d2b79f5) | 0;
    let mixed = Math.imul(state ^ (state >>> 15), state | 1);
    mixed ^= mixed + Math.imul(mixed ^ (mixed >>> 7), mixed | 61);
    return Math.floor((((mixed ^ (mixed >>> 14)) >>> 0) / 4294967296) * below);
  };
}

const PROPERTIES = {
  present: true,
  fields: [{ name: "status", value: "zulu", valueKind: "scalar", nullable: false, fieldType: "text",
    doc: null, enums: null, issues: [], known: true }],
  orderMode: "yaml", schemaFound: false, missingRequiredFields: [], info: [],
  summary: { errors: 0, warnings: 0, infos: 0 },
};

function documentOf(seed, edited) {
  const next = seeded(seed);
  const blank = () => "\n".repeat(1 + (next(2) === 0 ? 1 + next(3) : 0));
  const quoted = (text, mark = "> ") => text.split("\n").map((line) => (line ? mark + line : mark.trimEnd())).join("\n");
  let id = 0;
  const para = () => `Para ${(id += 1)} of the text.`;
  const gap = () => blank() + (next(3) === 0 ? "\n" : "");
  const shapes = [
    () => para(),
    () => `## Heading ${(id += 1)}`,
    () => `### Sub ${(id += 1)}`,
    () => quoted(`${para()}\n${gap()}${para()}`),
    () => quoted(`\n\n${para()}\n\n\n`),
    () => quoted(`${para()}\n${gap()}${quoted(`${para()}\n${gap()}${para()}`)}`),
    () => `- item ${(id += 1)}\n${gap()}- item ${(id += 1)}\n${gap()}\n  ${para()}\n${gap()}\n  - sub ${(id += 1)}\n${gap()}  - sub ${(id += 1)}`,
    () => `1. one ${(id += 1)}\n\n   > ${para()}\n   >\n   >\n   > ${para()}\n${gap()}2. two ${(id += 1)}`,
    () => `> [!NOTE]\n>\n>\n> ${para()}\n>\n>\n> ${para()}`,
    () => `:::{note}\n${para()}\n${gap()}\n${para()}\n:::`,
    () => `\`\`\`{admonition} Title ${(id += 1)}\n\n\n${para()}\n\n\n\`\`\``,
    () => `::::{grid} 2\n\n\n:::{grid-item-card} A\n${para()}\n\n\n${para()}\n:::\n\n\n:::{grid-item-card} B\n${para()}\n:::\n\n\n::::`,
    () => `Term ${(id += 1)}\n: ${para()}\n\n\n  ${para()}`,
    () => `\`\`\`text\ncode ${(id += 1)}\n\n\n\nmore\n\`\`\``,
    () => `Note[^f${(id += 1)}] here.\n\n[^f${id}]: ${para()}\n\n\n    ${para()}\n\n\n    ${para()}`,
    () => `| a | b |\n| - | - |\n| ${(id += 1)} | x |`,
    () => `<div>raw ${(id += 1)}</div>`,
  ];
  let text = next(2) === 0 ? "\n\n" : "";
  const count = sizeText ? Number(sizeText) : 6 + next(30);
  for (let index = 0; index < count; index += 1) {
    const shape = shapes[next(shapes.length)]();
    text += `${shape}\n${blank()}${next(3) === 0 ? "\n" : ""}`;
  }
  text += `The last paragraph.\n${next(2) === 0 ? "\n\n" : ""}`;
  if (!edited) return text;
  // One word added to the paragraph in the middle of the document.
  const found = [...text.matchAll(/Para \d+ of/g)];
  const at = found[Math.floor(found.length / 2)];
  return at ? `${text.slice(0, at.index + at[0].length)} added${text.slice(at.index + at[0].length)}` : `${text}added\n`;
}

/** The position of each blank-line block, and a hash of the whole content with temporary paths removed. */
const read = () => {
  const root = document.getElementById("sphinx-myst-preview-content");
  const pathOf = (element) => {
    const steps = [];
    for (let at = element; at !== root && at; at = at.parentElement) {
      steps.unshift(`${at.tagName}[${[...at.parentElement.children].indexOf(at)}]${at.getAttribute("data-sphinx-source-line") ?? ""}`);
    }
    return steps.join("/");
  };
  return {
    places: [...root.querySelectorAll(".sphinx-preview-blank-lines")].map(pathOf),
    html: root.innerHTML.replace(/file:\/\/\/[^"'\s)]+chromium-page-[A-Za-z0-9]+/g, "file:ROOT")
      .replace(/chromium-page-[A-Za-z0-9]+/g, "ROOT"),
    folded: root.querySelectorAll("[data-okf-folded]").length,
  };
};

const settle = () => new Promise((resolve) => requestAnimationFrame(() => requestAnimationFrame(() => resolve())));
const click = (selector) => { document.querySelector(selector).click(); };
const patch = ({ delta, contentHtml }) => {
  const ready = window.__posted.filter((message) => message.type === "previewReady").at(-1);
  window.dispatchEvent(new MessageEvent("message", { data: {
    type: "previewContentPatch", documentId: ready.documentId, revision: ready.revision, requestId: ready.requestId,
    next: { revision: ready.revision + 1, requestId: ready.requestId + 1 }, status: "success", label: "ok",
    diagnostics: [], contentHtml: contentHtml ?? "", delta,
  } }));
};

const browser = await launch({ skip: (reason) => { throw new Error(reason); } });
const out = [];
const errors = [];
try {
  for (let seed = Number(firstText); seed < Number(firstText) + Number(countText); seed += 1) {
    const oldPath = await buildPage(documentOf(seed, false), PROPERTIES, undefined, {}, 1);
    const newPath = await buildPage(documentOf(seed, true), PROPERTIES, oldPath, {}, 1);
    const delta = planContentPatchDelta(recordOfPage(oldPath), recordOfPage(newPath));
    const full = delta ? undefined : planContentPatch(fs.readFileSync(oldPath, "utf8"), fs.readFileSync(newPath, "utf8"));
    const page = await openPage(browser, oldPath);
    page.on("pageerror", (error) => errors.push(`${seed}: ${error.message}`));
    const states = {};
    const take = async (name) => {
      await page.evaluate(settle);
      const state = await page.evaluate(read);
      states[name] = { places: state.places, folded: state.folded, hash: createHash("sha256").update(state.html).digest("hex").slice(0, 16) };
    };
    await page.evaluate(click, "[data-sphinx-preview-edit-toggle]");
    await take("edit on");
    if (delta || full) {
      await page.evaluate(patch, delta ? { delta } : { contentHtml: full.contentHtml });
      await page.waitForFunction(() => document.getElementById("sphinx-myst-preview-content").textContent.includes(" added"));
      await take("after patch");
    }
    // Every third heading folded, then edit mode off and on again.
    states.foldToggles = await page.evaluate(() => {
      const toggles = [...document.querySelectorAll("[data-okf-fold-toggle]")].filter((_, index) => index % 3 === 0);
      toggles.forEach((toggle) => toggle.click());
      return toggles.length;
    });
    await page.evaluate(settle);
    await page.evaluate(click, "[data-sphinx-preview-edit-toggle]");
    await page.evaluate(settle);
    await page.evaluate(click, "[data-sphinx-preview-edit-toggle]");
    await take("folded, edit on again");
    out.push({ seed, delta: Boolean(delta || full), states });
    await page.close();
  }
} finally {
  await browser.close();
}
fs.writeFileSync(path.join(here, `placement-${label}${sizeText ? "-large" : ""}.json`), `${JSON.stringify({ errors, out })}\n`);
const all = (name) => out.reduce((sum, item) => sum + (item.states[name]?.places.length ?? 0), 0);
console.log(JSON.stringify({ label, documents: out.length, patched: out.filter((item) => item.delta).length,
  blocks: { on: all("edit on"), patched: all("after patch"), folded: all("folded, edit on again") },
  foldedElements: out.reduce((sum, item) => sum + (item.states["folded, edit on again"].folded), 0), errors: errors.length }));
