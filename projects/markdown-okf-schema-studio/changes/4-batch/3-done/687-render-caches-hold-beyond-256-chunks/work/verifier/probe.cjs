// Verifier probe of CR-687. Drives the BUILT extension (out/bundle/extension.js, its render worker
// out/bundle/renderWorker.js and the lazy out/bundle/lazy/highlight.js) with the fake `vscode` of the
// host tests, and counts the entries the render caches compute (probe-hook.cjs).
//   node --require <probe-hook.cjs> <this file> <repository root> [sections] [cold]
"use strict";
const fs = require("node:fs");
const path = require("node:path");

const counts = globalThis.__counts;

async function main() {
  const root = path.resolve(process.argv[2]);
  const scratch = path.join(root, "out", "verify-probe");
  fs.rmSync(scratch, { recursive: true, force: true });
  fs.mkdirSync(scratch, { recursive: true });
  const log = path.join(scratch, "worker.log");
  fs.writeFileSync(log, "");
  process.env.PROBE_LOG = log;
  const { createFakeVscode, missingMembers } = require(path.join(root, "out/test/host/fakeVscode.js"));
  const { RUNTIME_CONTEXT_ATTRIBUTE } = require(path.join(root, "out/src/core/protocol/bootContext.js"));
  const { identityOf } = require(path.join(root, "out/test/shared/previewIdentity.js"));
  const workspaceRoot = fs.realpathSync(scratch);
  const fake = createFakeVscode({ workspaceRoot });
  const nodeModule = require("node:module");
  const load = nodeModule._load;
  nodeModule._load = function (request, ...rest) {
    return request === "vscode" ? fake.vscode : load.call(this, request, ...rest);
  };
  const extension = require(path.join(root, "out/bundle/extension.js"));

  const CHUNKS = Number(process.argv[3] ?? 300);
  const documentOf = (word) => Array.from({ length: CHUNKS }, (_, i) =>
    `## Heading ${i}\n\nParagraph ${i} about the ${i === (CHUNKS >> 1) ? word : "thing"} with a [link](https://example.org/${i}).\n\n` +
    `\`\`\`python\nfirst_${i} = ${i}\n\`\`\`\n\n\`\`\`python\nsecond_${i} = ${i}\n\`\`\`\n${"\n".repeat(60)}`).join("") +
    // PROBE_FOOTNOTE: a footnote keeps the document rendered whole, on the highlight cache alone.
    (process.env.PROBE_FOOTNOTE ? "A note.[^one]\n\n[^one]: The note.\n" : "");

  const file = path.join(workspaceRoot, "note.md");
  fs.writeFileSync(file, documentOf("thing"), "utf8");
  extension.activate(fake.controls.context());
  const document = await fake.controls.showDocument(file);
  const open = fake.controls.commands.get("markdown-okf-schema-studio.openPreview");

  const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
  const workerLines = () => fs.readFileSync(log, "utf8").split("\n").filter(Boolean).map((line) => JSON.parse(line));
  const identity = (html) => {
    const match = new RegExp(`<script[^>]*${RUNTIME_CONTEXT_ATTRIBUTE}[^>]*>([^<]*)</script>`, "u").exec(html);
    return match ? identityOf(JSON.parse(match[1])) : undefined;
  };
  let seenLines = 0;
  /** Waits for the next worker render and the host's answer to it, then reports what was computed. */
  async function step(label, panel, act, hostDone) {
    const posted = panel?.().posted.length ?? 0;
    counts.sanitize = 0;
    counts.chunk = 0;
    counts.highlight = 0;
    const started = Date.now();
    await act();
    while (workerLines().length <= seenLines || !hostDone(posted)) {
      if (Date.now() - started > 120_000) throw new Error(`timeout: ${label}; posted ${panel?.().posted.map((m) => m.type).join(",")}`);
      await sleep(50);
    }
    await sleep(1500);
    const lines = workerLines().slice(seenLines);
    seenLines = workerLines().length;
    const sum = (key) => lines.reduce((total, line) => total + line[key], 0);
    console.log(`${label}: worker renders ${lines.length}, chunks computed ${sum("chunk")}, blocks highlighted ${sum("highlight")}, ` +
      `chunks sanitized ${counts.sanitize}; in the host process: chunks rendered ${counts.chunk}, blocks highlighted ${counts.highlight}`);
  }

  const panel = () => fake.controls.panels.at(-1);
  const assigned = () => [...(panel()?.htmlAssignments ?? [])].reverse().find((html) => identity(html) !== undefined);
  const ready = async () => {
    panel().fromPage.fire({ type: "previewReady", ...identity(assigned()), sourceLine: 1, scrollTop: 0, descriptionsCollapsed: false, blockEditOpen: false });
    await sleep(500);
  };

  const normalize = (html) => html.replace(/nonce[-=]["']?[A-Za-z0-9+/=_-]+/gu, "nonce")
    .replace(new RegExp(`(<script[^>]*${RUNTIME_CONTEXT_ATTRIBUTE}[^>]*>)[^<]*`, "u"), "$1");
  console.log(`document: ${CHUNKS} sections, ${CHUNKS * 2} code blocks, ${documentOf("thing").length} characters`);
  await step("1 cold open", undefined, () => { void open(); }, () => assigned() !== undefined);
  if (process.argv[4] === "cold") {
    const cold = normalize(assigned());
    fs.writeFileSync(path.join(root, "out", "verify-page-cold.html"), cold);
    console.log(`page: ${cold.length} characters, ${(cold.match(/<h2/gu) ?? []).length} h2`);
    process.exit(0);
  }
  await ready();
  const grew = (before) => panel().posted.length > before;
  await step("2 one-word edit", panel, () => fake.controls.changeDocument(document, documentOf("word")), grew);
  console.log(`  posted: ${[...new Set(panel().posted.map((m) => m.type))].join(", ")}`);
  await step("3 edit undone", panel, () => fake.controls.changeDocument(document, documentOf("thing")), grew);

  panel().dispose();
  await sleep(500);
  await step("4 second render of the whole document (preview closed and opened again)", undefined, () => { void open(); },
    () => assigned() !== undefined);
  const warm = normalize(assigned());
  fs.writeFileSync(path.join(root, "out", "verify-page-warm.html"), warm);
  console.log(`page: ${warm.length} characters, ${(warm.match(/<h2/gu) ?? []).length} h2`);
  console.log(`missing fake members: ${[...missingMembers].join(", ") || "none"}`);

  extension.deactivate();
  fs.rmSync(scratch, { recursive: true, force: true, maxRetries: 3 });
  process.exit(0);
}

main().catch((error) => {
  console.error(error);
  process.exit(1);
});
