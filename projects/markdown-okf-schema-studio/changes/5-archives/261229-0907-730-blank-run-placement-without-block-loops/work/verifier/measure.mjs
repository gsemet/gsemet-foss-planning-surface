// CR-730 evidence C3: times of turning edit mode on and of a one-word edit next to a run of blank
// lines, on the real page of `buildPage`, in headless Chromium. The page script is bundled from the
// worktree's current src; the other modules come from its out/ (run `just compile` first).
//
// Run from the worktree:
//   node --import ./scripts/register-myst-patches.mjs <this file> <label> <blocks> <every> [profile]
// <every>: one extra blank line follows a block every <every> blocks (0: none).
// Appends one JSON line to results-<label>.jsonl beside this script.
import { createHash } from "node:crypto";
import * as fs from "node:fs";
import { createRequire } from "node:module";
import * as path from "node:path";
import { fileURLToPath } from "node:url";

const [label, blocksText, everyText, mode] = process.argv.slice(2);
const blocks = Number(blocksText);
const every = Number(everyText);
const here = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(path.join(process.cwd(), "package.json"));
const { buildPage, launch, openPage, recordOfPage } = require(path.join(process.cwd(), "out/test/page/chromiumPage.js"));
const { planContentPatchDelta } = require(path.join(process.cwd(), "out/src/core/preview/contentPatchDelta.js"));

const FILLER = "lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor incididunt ut labore et "
  + "dolore magna aliqua ut enim ad minim veniam quis nostrud exercitation ullamco laboris nisi ut aliquip";
// The paragraph of the edit: the one that ends the block of `every` blocks nearest the middle.
const EDITED = every > 0 ? Math.floor(blocks / 2 / every) * every - 1 : blocks / 2 - 1;

function documentOf(edited) {
  let text = "";
  for (let index = 0; index < blocks; index += 1) {
    const block = index % 20 === 0
      ? `## Heading ${index}`
      : `Paragraph ${index} ${FILLER}${edited && index === EDITED ? " added" : ""}`;
    const run = every > 0 && (index + 1) % every === 0;
    // Every run is one shown line, the one after the last block included.
    const last = index === blocks - 1;
    text += `${block}\n${run ? (last ? "\n" : "\n\n") : (last ? "" : "\n")}`;
  }
  return text;
}

/** Where each blank-line block is: the line of the mapped element before it, and its parent. */
const placement = (page) => page.evaluate(() => [...document.querySelectorAll(".sphinx-preview-blank-lines")].map((block) => {
  let before = block.previousElementSibling;
  while (before && !before.getAttribute("data-sphinx-source-line")) before = before.previousElementSibling;
  return `${block.parentElement.tagName}:${before?.getAttribute("data-sphinx-source-line") ?? "-"}`;
}));

const digest = (list) => `${list.length}:${createHash("sha256").update(list.join("|")).digest("hex").slice(0, 16)}`;

const toggle = () => new Promise((resolve) => {
  const start = performance.now();
  document.querySelector("[data-sphinx-preview-edit-toggle]").click();
  requestAnimationFrame(() => requestAnimationFrame(() => resolve(performance.now() - start)));
});

const patch = (delta) => new Promise((resolve) => {
  const ready = window.__posted.filter((message) => message.type === "previewReady").at(-1);
  const start = performance.now();
  window.dispatchEvent(new MessageEvent("message", { data: {
    type: "previewContentPatch", documentId: ready.documentId, revision: ready.revision, requestId: ready.requestId,
    next: { revision: ready.revision + 1, requestId: ready.requestId + 1 }, status: "success", label: "ok",
    diagnostics: [], contentHtml: "", delta,
  } }));
  requestAnimationFrame(() => requestAnimationFrame(() => resolve(performance.now() - start)));
});

/** The CPU profile of `action`: the share of the busy samples under each function named. */
async function profiled(page, action) {
  const session = await page.context().newCDPSession(page);
  await session.send("Profiler.enable");
  await session.send("Profiler.setSamplingInterval", { interval: 500 });
  await session.send("Profiler.start");
  await action();
  const { profile } = await session.send("Profiler.stop");
  await session.detach();
  const nodes = new Map(profile.nodes.map((node) => [node.id, node]));
  const parents = new Map();
  for (const node of profile.nodes) for (const child of node.children ?? []) parents.set(child, node.id);
  const self = new Map();
  const inclusive = new Map();
  let busy = 0;
  profile.samples.forEach((id, index) => {
    const time = (profile.timeDeltas[index + 1] ?? 0) / 1000;
    const leaf = nodes.get(id).callFrame.functionName;
    if (leaf === "(idle)" || leaf === "(program)" || leaf === "(root)") return;
    busy += time;
    self.set(leaf || "(anonymous)", (self.get(leaf || "(anonymous)") ?? 0) + time);
    const seen = new Set();
    for (let at = id; at !== undefined; at = parents.get(at)) seen.add(nodes.get(at).callFrame.functionName);
    for (const name of seen) inclusive.set(name, (inclusive.get(name) ?? 0) + time);
  });
  const share = (name) => `${(100 * (inclusive.get(name) ?? 0) / busy).toFixed(1)}% (${Math.round(inclusive.get(name) ?? 0)} ms)`;
  return {
    busyMs: Math.round(busy),
    inclusive: Object.fromEntries(["refresh", "locateRun", "prepareRunBlocks", "readBlockTree", "place"].map((name) => [name, share(name)])),
    topSelf: [...self].sort((a, b) => b[1] - a[1]).slice(0, 8).map(([name, ms]) => `${name} ${Math.round(ms)} ms`),
  };
}

const median = (values) => [...values].sort((a, b) => a - b)[Math.floor(values.length / 2)];

const before = documentOf(false);
const oldPath = await buildPage(before, undefined, undefined, {}, 1);
const newPath = await buildPage(documentOf(true), undefined, oldPath, {}, 1);
const delta = planContentPatchDelta(recordOfPage(oldPath), recordOfPage(newPath));
if (!delta) throw new Error("no delta");

const browser = await launch({ skip: (reason) => { throw new Error(reason); } });
const result = { label, blocks, every, bytes: Buffer.byteLength(before), date: new Date().toISOString() };
try {
  if (mode === "profile") {
    const page = await openPage(browser, oldPath);
    result.toggle = await profiled(page, () => page.evaluate(toggle));
    result.edit = await profiled(page, () => page.evaluate(patch, delta));
  } else {
    const toggles = [];
    const edits = [];
    for (let load = 0; load < Number(process.env.LOADS ?? 3); load += 1) {
      const page = await openPage(browser, oldPath);
      toggles.push(await page.evaluate(toggle));
      result.placedOnToggle = digest(await placement(page));
      edits.push(await page.evaluate(patch, delta));
      result.placedAfterEdit = digest(await placement(page));
      const applied = await page.evaluate(() => document.getElementById("sphinx-myst-preview-content").textContent.includes("aliquip added"));
      if (!applied) throw new Error("the edit was not applied");
      await page.close();
    }
    result.toggleMs = Math.round(median(toggles));
    result.editMs = Math.round(median(edits));
    result.toggles = toggles.map(Math.round);
    result.edits = edits.map(Math.round);
  }
} finally {
  await browser.close();
}
console.log(JSON.stringify(result));
fs.appendFileSync(path.join(here, `results-${label}.jsonl`), `${JSON.stringify(result)}\n`);
