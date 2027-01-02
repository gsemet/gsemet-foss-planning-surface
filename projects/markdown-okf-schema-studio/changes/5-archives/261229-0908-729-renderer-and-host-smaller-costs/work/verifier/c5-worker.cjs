// usage: node --import ./scripts/register-myst-patches.mjs c5-worker.cjs <root>
// Real StudioActivation over the fake vscode module, with the real render worker thread and its default
// 5 minute idle delay; setTimeout is mocked so that the delay elapses at once.
const path = require("node:path");
const { test } = require("node:test");
const [root] = process.argv.slice(2);
const h = require(path.resolve(root, "out/test/host/lifeReqHarness.js"));
require(path.resolve(root, "out/src/node-services/renderWorker.js")).setRenderWorkersEnabledForTests(true);
const MINUTE = 60_000;

test("probe", { timeout: 300_000 }, async (t) => {
  const studio = h.start(t);
  const renderer = studio.manager.host.previewRenderer;
  const visibility = [];
  if (renderer.setAnyPreviewVisible) {
    const original = renderer.setAnyPreviewVisible;
    renderer.setAnyPreviewVisible = (v) => { visibility.push(v); original(v); };
  }
  const file = h.writeFile("# Side\n\nText.\n");
  const { document, panel } = await studio.openSide(file);
  await studio.settle();
  let n = 0;
  const edit = async (label) => {
    const before = renderer.stats().workerRenders + renderer.stats().fallbackRenders;
    h.fake.controls.changeDocument(document, `# Side\n\nText ${n += 1}.\n`);
    for (let i = 0; i < 20; i += 1) await studio.advance(100);
    await studio.until(() => renderer.stats().workerRenders + renderer.stats().fallbackRenders > before, "a render");
    const s = renderer.stats();
    console.log(label.padEnd(52), JSON.stringify({ threadsStarted: s.started, lastThreadId: s.lastThreadId, workerRenders: s.workerRenders, fallback: s.fallbackRenders, visibleCalls: [...new Set(visibility)].length ? visibility.at(-1) : "n/a" }));
  };
  const elapse = async (ms) => { studio.timers.tick(ms); await studio.settle(); };
  const show = async (p, visible) => { p.visible = visible; p.onViewState.fire({ webviewPanel: p }); await studio.settle(); };
  await edit("edit, preview visible");
  await elapse(10 * MINUTE);
  await edit("edit after 10 min, preview visible");
  await show(panel, false);
  await elapse(4 * MINUTE);
  await show(panel, true);
  await edit("hidden 4 min then shown: edit");
  await show(panel, false);
  await elapse(6 * MINUTE);
  await show(panel, true);
  await edit("hidden 6 min then shown: edit");
  // Two previews: the thread stays while either one is visible.
  const other = h.newPanel("markdown-okf-schema-studio.editor");
  const otherDocument = await h.fake.controls.showDocument(h.writeFile("# Editor\n\nText.\n"));
  await h.captured.provider.resolveCustomTextEditor(otherDocument, other);
  await studio.renderDone(other);
  await studio.settle();
  await show(panel, false);
  await elapse(10 * MINUTE);
  await show(panel, true);
  await edit("one of two previews visible for 10 min: edit");
  // Closing: the delay starts when the last visible preview closes.
  other.dispose();
  await studio.settle();
  const threadsBefore = renderer.stats().started;
  console.log("after closing the second preview".padEnd(52), "last visibility sent:", visibility.at(-1));
  panel.dispose();
  await studio.settle();
  console.log("after closing the last preview".padEnd(52), "last visibility sent:", visibility.at(-1), "threadsStarted", threadsBefore);
});
