// Verifier probe (CR-728): drives the real session over the SHIPPED worker bundle on a large document.
// usage: node --import file:///<tree>/scripts/register-myst-patches.mjs probe.js <tree> <worker|host>
"use strict";
const path = require("node:path");
const tree = path.resolve(process.argv[2]);
const mode = process.argv[3];
const load = (p) => require(path.join(tree, p));
const { markerText, serializeThreadBlock } = load("out/src/core/comments/inFileFormat");
const { fixture, root, DATE } = load("out/test/session/threadChangeFixture");
const { loadEngine } = load("out/src/core/render/mystEngine");
const mystRenderer = load("out/src/core/render/mystRenderer");

function documentOf(title) {
  const lines = [`# ${title}`, ""];
  const blocks = [];
  const filler = "Filler words make the section longer without any thread in it. ".repeat(2);
  for (let index = 0; index < 6400; index += 1) {
    const on = index % 16 === 0;
    const word = on ? `${markerText(`t_${index}`, "start")}word${markerText(`t_${index}`, "end")}` : "word";
    lines.push(`## Section ${index}`, "", `Paragraph ${index} holds a ${word} with *emphasis* and \`code\`.`, "", filler, "");
    lines.push(":::{note}", `Note ${index} with a [link](https://example.com/${index}).`, ":::", "");
    if (on) blocks.push(serializeThreadBlock(`t_${index}`, false, [{ id: `c_${index}`, author: "Ada", createdAt: DATE, body: "first" }], "\n"), "");
  }
  return [...lines, ...blocks].join("\n");
}

function selectionOf(text, index) {
  const line = text.split("\n").findIndex((v) => v.startsWith(`Paragraph ${index} holds`)) + 1;
  const shown = `Paragraph ${index} holds a word with emphasis and code.`;
  const edge = (offset) => ({ line, endLine: line, text: shown, offset });
  return { kind: "range", start: edge(0), end: edge(shown.indexOf(" a word")) };
}

async function measured(act) {
  const start = performance.now();
  let last = start;
  let blocked = 0;
  const tick = () => { const now = performance.now(); blocked = Math.max(blocked, now - last); last = now; };
  const timer = setInterval(tick, 5);
  try {
    await act();
    tick();
    return { ms: Math.round(performance.now() - start), hostBlockedMs: Math.round(blocked) };
  } finally {
    clearInterval(timer);
  }
}

const until = async (done) => { while (!done()) await new Promise((r) => setTimeout(r, 2)); };

async function main() {
  const engine = await loadEngine();
  let parses = 0;
  const parse = engine.mystParse;
  engine.mystParse = (...args) => { parses += 1; return parse(...args); };
  let renders = 0;
  const render = mystRenderer.renderMyst;
  mystRenderer.renderMyst = (...args) => { renders += 1; return render(...args); };

  let renderer;
  if (mode === "worker") {
    const { createWorkerRenderer } = load("out/src/node-services/renderWorker");
    renderer = createWorkerRenderer({ scriptPath: path.join(tree, "out/bundle/renderWorker.js") });
    await renderer.render({ text: "# Warm\n", documentPath: `${root}/a.md`, workspaceRoot: root, restrictedReads: false });
  }
  for (let round = 1; round <= 3; round += 1) {
    const text = documentOf(`Large ${mode} round ${round}`);
    const host = fixture({ text, previewRenderer: renderer });
    const count = async (name, act) => {
      const before = [parses, renders];
      const m = await measured(act);
      console.log(JSON.stringify({ mode, round, action: name, ...m, hostParses: parses - before[0], hostRenders: renders - before[1] }));
    };
    let threads = 0;
    await count("listing", async () => {
      host.manager.comments.schedule(host.preview, 0);
      await until(() => host.posted.some((m) => m.type === "previewComments"));
      threads = host.posted.find((m) => m.type === "previewComments").threads.length;
    });
    await count("creation", async () => {
      await host.request("previewCommentCreate", { selection: selectionOf(text, 450), body: "why?" });
    });
    // The page takes the change, then a comment box is opened, the text changes, and the box asks where its passage is.
    const change = host.changes().at(-1);
    await host.answer("previewThreadChangeApplied", change.newRevision);
    await new Promise((r) => setTimeout(r, 50));
    const current = host.document.getText();
    await host.request("previewCommentBoxOpen", { boxId: "box-1" });
    const selection = selectionOf(current, 901);
    await host.store.applyEdits(host.document, [{ start: 0, end: 0, text: "New words.\n\n" }]);
    Object.assign(host.preview.stage, { sourceText: host.document.getText(), activeDocumentRevision: host.document.revision });
    await count("comment box locate", async () => {
      await host.request("previewCommentBoxLocate", { boxId: "box-1", selection });
    });
    const located = host.posted.find((m) => m.type === "previewCommentBoxLocateResult");
    console.log(JSON.stringify({
      mode, round, bytes: Buffer.byteLength(text), threadsListed: threads, changes: host.changes().length,
      results: host.results().map((r) => [r.ok, r.reason ?? null]),
      located: located ? { conflict: located.conflict ?? null, keys: Object.keys(located) } : null,
      rendererStats: renderer ? renderer.stats() : null,
    }));
  }
  renderer?.dispose();
}

main().then(() => process.exit(0), (error) => { console.error(error); process.exit(1); });
