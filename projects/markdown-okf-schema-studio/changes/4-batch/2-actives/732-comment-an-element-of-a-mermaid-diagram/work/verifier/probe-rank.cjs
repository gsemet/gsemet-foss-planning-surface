// Verifier probe (C4, page side): the page and the host give the same rank of a diagram in each case.
// Run from the worktree root, with out/ compiled and the web host built.
const assert = require("node:assert/strict");
const path = require("node:path");
const { test } = require("node:test");

const root = process.cwd();
const host = require(path.join(root, "out/test/host-web/hostPage.js"));
const { readDiagram } = require(path.join(root, "out/src/core/comments/readDiagram.js"));
const { diagramTargetOf } = require(path.join(root, "out/src/core/comments/diagramTarget.js"));
const { serializeThreadBlock } = require(path.join(root, "out/src/core/comments/inFileFormat.js"));

const FLOW = "flowchart LR\n  A[Request] --> B[Review]\n";
const OTHER = "flowchart TB\n  X --> Y\n";
const FENCE = "```mermaid\n" + FLOW.trimEnd() + "\n```";
const OFFILE = "```{mermaid} flow.mmd\n```";
const FILES = {
  "flow.mmd": FLOW, "other.mmd": OTHER, "a.puml": "@startuml\nA -> B\n@enduml\n",
  "part.md": "```mermaid\n" + OTHER.trimEnd() + "\n```\n",
};
const BEFORE = [
  ["a file", "```{mermaid} other.mmd\n```", true],
  ["a file of another kind", "```{plantuml} a.puml\n```", true],
  ["a missing file by a directive", "```{mermaid} gone.mmd\n```", true],
  ["a missing file by an image link", "![Gone](gone.mmd)", true],
  ["a missing file by a figure", "```{figure} gone.mmd\nThe flow.\n```", true],
  ["a file outside the folders", "```{mermaid} ../gone.mmd\n```", true],
  ["an empty directive", "```{mermaid}\n```", false],
  ["an included diagram", "```{include} part.md\n```", false],
];
const element = (rank) => diagramTargetOf(readDiagram(FLOW).elements.find((one) => one.text === "[Review]"), rank);
const thread = (rank) => serializeThreadBlock("t_00000001", false,
  [{ id: "c_00000001", author: "Ada", createdAt: "2026-12-25T13:00:00.000Z", body: "why" }], "\n", element(rank));
const wrapped = (inside, rank) => ["# Review", "", "<!-- COMMENT:t_00000001:start -->", "", ...inside, "",
  "<!-- COMMENT:t_00000001:end -->", "", thread(rank), "", "End.", ""].join("\n");

const HIGHLIGHT = "[data-okf-comment-element]";
const BADGE = "[data-okf-comment-badge]";

async function open(page, text) {
  await page.reload();
  await page.waitForFunction(() => window.__ready === true);
  const frame = await host.startStudio(page, { text, mode: "readwrite", files: { "doc.md": text, ...FILES } });
  const places = () => frame.evaluate(() => JSON.stringify(Array.from(
    document.querySelectorAll(".myst-diagram, .myst-diagram img, [data-okf-comment-badge], [data-okf-comment-element]"),
    (node) => [node.tagName, node.complete ?? true, node.getBoundingClientRect()])));
  for (let step = 0, last = "", same = 0; step < 200 && same < 8; step += 1) {
    await frame.waitForTimeout(150);
    const now = await places();
    same = now === last && !now.includes("false") ? same + 1 : 0;
    last = now;
  }
  return frame;
}

/** The place of the drawing number `index` (negative: from the end), scrolled into view. */
async function drawing(frame, index) {
  const image = frame.locator(".myst-diagram img").nth(index);
  await image.evaluate((node) => node.scrollIntoView({ block: "center" }));
  await frame.waitForTimeout(200);
  return image;
}

async function marks(frame, index) {
  const image = await drawing(frame, index);
  const rect = await image.boundingBox();
  const shown = [];
  for (const mark of await frame.locator(HIGHLIGHT).all()) {
    const box = await mark.boundingBox();
    if (!box) continue;
    const x = box.x + box.width / 2, y = box.y + box.height / 2;
    if (x > rect.x && x < rect.x + rect.width && y > rect.y && y < rect.y + rect.height) {
      shown.push(Number(((x - rect.x) / rect.width).toFixed(2)));
    }
  }
  return { onDrawing: shown, highlights: await frame.locator(HIGHLIGHT).count(), badges: await frame.locator(BADGE).count() };
}

/** Picks the box B of the drawing `index`, saves a comment and returns the written rank. */
async function create(page, frame, index) {
  const image = await drawing(frame, index);
  const rect = await image.boundingBox();
  await page.mouse.move(rect.x + rect.width * 0.82, rect.y + rect.height / 2);
  await frame.waitForTimeout(200);
  await page.mouse.click(rect.x + rect.width * 0.82, rect.y + rect.height / 2);
  await frame.locator("button[data-okf-comment-create=\"element\"]").click();
  await frame.locator("[data-okf-comment-compose] textarea").fill("why");
  await frame.locator("[data-okf-comment-compose-save]").click();
  let changes = [];
  for (let step = 0; step < 60 && changes.length === 0; step += 1) {
    await frame.waitForTimeout(100);
    changes = (await host.appState(page)).changes;
  }
  if (changes.length === 0) return { refused: (await frame.evaluate(() => document.body.innerText)).slice(-600) };
  const written = changes.at(-1);
  const found = /<target kind="diagram" diagram="(\d+)" element="box" id="(\w+)"/u.exec(written);
  await frame.waitForTimeout(800);
  return { diagram: Number(found?.[1]), id: found?.[2] };
}

test("page and host give the same rank", { timeout: 900_000 }, async (t) => {
  const browser = await host.launchHost(t);
  if (!browser) return;
  const rows = [];
  const failures = [];
  const expect = (name, got, wanted) => {
    rows.push(`${name}: ${JSON.stringify(got)}`);
    try { assert.deepEqual(got, wanted); } catch { failures.push(`${name}: got ${JSON.stringify(got)} wanted ${JSON.stringify(wanted)}`); }
  };
  try {
    const { context, page } = await host.openHostPage(browser);
    const listed = async (name, inside, rank, index, found) => {
      const frame = await open(page, wrapped(inside, rank));
      const seen = await marks(frame, index);
      expect(`${name}, listed with rank ${rank}`,
        { highlightOnBoxB: seen.onDrawing.length === 1 && seen.onDrawing[0] > 0.5, highlights: seen.highlights, badges: seen.badges },
        found ? { highlightOnBoxB: true, highlights: 1, badges: 0 } : { highlightOnBoxB: false, highlights: 0, badges: 1 });
    };
    const created = async (name, text, index, written) => {
      const frame = await open(page, text);
      expect(`${name}, create`, await create(page, frame, index), { diagram: written, id: "B" });
      const seen = await marks(frame, index);
      expect(`${name}, after create`, { onDrawing: seen.onDrawing.length, badges: seen.badges }, { onDrawing: 1, badges: 0 });
    };
    for (const [name, before, counted] of BEFORE) {
      const rank = counted ? 2 : 1;
      await listed(`${name} before, markers around both`, [before, "", FENCE], rank, -1, true);
      await listed(`${name} before, control with the other rank`, [before, "", FENCE], counted ? 1 : 2, -1, false);
      await created(`${name} between the markers (note)`, `# Review\n\n::::{note}\n${before}\n\n${FENCE}\n::::\n\nEnd.\n`, -1, rank);
      await created(`${name} before the start marker (raw HTML)`, `# Review\n\n<div>\n\n${before}\n\n${FENCE}\n\n</div>\n\nEnd.\n`, -1, 1);
    }
    const second = "```{mermaid} other.mmd\n```";
    await listed("a file after", [FENCE, "", second], 1, 0, true);
    await created("a file after (note)", `# Review\n\n::::{note}\n${FENCE}\n\n${second}\n::::\n\nEnd.\n`, 0, 1);
    await listed("a file before and after", [second, "", FENCE, "", second], 2, 1, true);
    await created("a file before and after (note)", `# Review\n\n::::{note}\n${second}\n\n${FENCE}\n\n${second}\n::::\n\nEnd.\n`, 1, 2);
    await listed("the diagram of a file behind a fence", [FENCE.replace("[Review]", "[Other]"), "", OFFILE], 2, -1, true);
    await created("the diagram of a file behind a fence (note)", `# Review\n\n::::{note}\n${FENCE}\n\n${OFFILE}\n::::\n\nEnd.\n`, -1, 2);
    await context.close();
  } finally {
    await browser.close();
    console.log(rows.join("\n"));
    console.log(`${rows.length} observations, ${failures.length} unexpected`);
  }
  assert.deepEqual(failures, []);
});
