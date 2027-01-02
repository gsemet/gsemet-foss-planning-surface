// usage: node --import ./scripts/register-myst-patches.mjs c5-memory.cjs <root>
// Process memory after the 5 minute idle delay (mocked clock) with a preview visible, a 0.6 MB document rendered:
// head keeps the render thread, base stops it.
const path = require("node:path");
const { test } = require("node:test");
const [root] = process.argv.slice(2);
const { createWorkerRenderer } = require(path.resolve(root, "out/src/node-services/renderWorker.js"));
const paragraph = "A paragraph with *emphasis*, **strong**, `code` and a [link](https://example.com/x).\n\n";
const text = paragraph.repeat(Math.ceil(600_000 / paragraph.length));
const input = (suffix) => ({ text: text + suffix, documentPath: path.resolve(root, "bench.md"), workspaceRoot: path.resolve(root), restrictedReads: false });
const wait = async (ms) => { const end = performance.now() + ms; while (performance.now() < end) await new Promise((r) => setImmediate(r)); };
const mb = () => Math.round(process.memoryUsage().rss / 1048576);

test("probe", { timeout: 600_000 }, async (t) => {
  t.mock.timers.enable({ apis: ["setTimeout"] });
  const renderer = createWorkerRenderer();
  t.after(() => renderer.dispose());
  renderer.setAnyPreviewVisible?.(true);
  await renderer.render(input(""));
  await renderer.render(input("\nOne.\n"));
  t.mock.timers.tick(300_001);
  await wait(4000);
  console.log(JSON.stringify({ rssMbAfterIdleDelay: mb() }));
});
