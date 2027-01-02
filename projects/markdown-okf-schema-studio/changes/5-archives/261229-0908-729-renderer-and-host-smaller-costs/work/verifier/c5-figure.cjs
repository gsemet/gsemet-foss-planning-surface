// usage: node --import ./scripts/register-myst-patches.mjs c5-figure.cjs <root>
// Times a one-word edit of a 0.6 MB document after the 5 minute idle delay (mocked clock), a preview visible.
const path = require("node:path");
const { test } = require("node:test");
const [root] = process.argv.slice(2);
const { createWorkerRenderer } = require(path.resolve(root, "out/src/node-services/renderWorker.js"));
const paragraph = "A paragraph with *emphasis*, **strong**, `code` and a [link](https://example.com/x).\n\n";
const text = paragraph.repeat(Math.ceil(600_000 / paragraph.length));
const input = (suffix) => ({ text: text + suffix, documentPath: path.resolve(root, "bench.md"), workspaceRoot: path.resolve(root), restrictedReads: false });

test("probe", { timeout: 600_000 }, async (t) => {
  t.mock.timers.enable({ apis: ["setTimeout"] });
  const renderer = createWorkerRenderer();
  t.after(() => renderer.dispose());
  const times = { first: 0, edit: 0, afterDelay: [] };
  const timed = async (suffix) => { const a = performance.now(); await renderer.render(input(suffix)); return Math.round(performance.now() - a); };
  renderer.setAnyPreviewVisible?.(true);
  times.first = await timed("");
  times.edit = await timed("\nOne.\n");
  const threads = [];
  for (let i = 0; i < 3; i += 1) {
    t.mock.timers.tick(300_001);
    times.afterDelay.push(await timed(`\nAfter ${i}.\n`));
    threads.push(renderer.stats().lastThreadId);
  }
  console.log(JSON.stringify({ bytes: text.length, ms: times, threadsAfterEachDelay: threads, threadsStarted: renderer.stats().started }));
  // Closing the extension stops the thread at once, a preview still visible.
  renderer.dispose();
  await renderer.render(input("\nDisposed.\n"));
  console.log("after dispose: fallbackRenders", renderer.stats().fallbackRenders);
});
