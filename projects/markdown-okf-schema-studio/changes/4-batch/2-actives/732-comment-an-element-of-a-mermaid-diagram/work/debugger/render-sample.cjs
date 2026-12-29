// Debugger probe (CR-732): renders the sample of `preview-003-s1-stale` (UNRENDERABLE) with the built
// code, on the main thread and in a worker thread. NO_CAP=1 turns `capTreeDepth` (b7b40440) into a no-op.
// From the worktree root:
//   node --import ./scripts/register-myst-patches.mjs <this file>
"use strict";
const path = require("node:path");
const { Worker, isMainThread, parentPort } = require("node:worker_threads");
const out = (file) => require(path.join(process.cwd(), "out", file));

async function render() {
  if (process.env.NO_CAP) out("src/core/render/mystNode").capTreeDepth = (root) => root;
  const { UNRENDERABLE } = out("test/shared/previewPageFacts");
  const { renderMyst } = out("src/core/render/mystRenderer");
  try {
    const { html } = await renderMyst(`# Title\n\nThis paragraph is on the last good page.\n${UNRENDERABLE}`);
    return `renders (${html.length} characters of HTML)`;
  } catch (error) {
    return `fails: ${error.name}: ${error.message}`;
  }
}

if (isMainThread) {
  (async () => {
    const mode = process.env.NO_CAP ? "capTreeDepth off" : "as built";
    console.log(`${mode}, main thread: ${await render()}`);
    const worker = new Worker(__filename);
    worker.once("message", (result) => { console.log(`${mode}, worker thread: ${result}`); void worker.terminate(); });
  })();
} else {
  render().then((result) => parentPort.postMessage(result));
}
