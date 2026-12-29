// usage: node --import ./scripts/register-myst-patches.mjs c5-comments.cjs <root>
// C5 with comment jobs: real StudioActivation over the fake vscode module, the real worker thread and its
// default 5 minute idle delay; setTimeout is mocked so that the delay elapses at once.
const path = require("node:path");
const { test } = require("node:test");
const [root] = process.argv.slice(2);
const load = (file) => require(path.resolve(root, file));
const h = load("out/test/host/lifeReqHarness.js");
const { serializeThreadBlock } = load("out/src/core/comments/inFileFormat.js");
load("out/src/node-services/renderWorker.js").setRenderWorkersEnabledForTests(true);
const MINUTE = 60_000;
const block = serializeThreadBlock("t_1", false, [{ id: "c_1", author: "Ada", createdAt: "2026-12-03T13:00:00.000Z", body: "first" }], "\n");
const text = (n) => `# Side\n\nText ${n}.\n\n${block}\n`;

test("probe", { timeout: 300_000 }, async (t) => {
  const studio = h.start(t);
  const renderer = studio.manager.host.previewRenderer;
  const file = h.writeFile(text(0));
  const { document, panel } = await studio.openSide(file);
  await studio.settle();
  const say = (label) => {
    const s = renderer.stats();
    console.log(label.padEnd(58), JSON.stringify({ started: s.started, thread: s.lastThreadId, renders: s.workerRenders,
      comments: s.workerComments, fallback: s.fallbackRenders + s.fallbackComments }));
  };
  const spin = async (done) => {
    for (let i = 0; i < 2000 && !done(); i += 1) { await studio.advance(10); await new Promise((r) => setImmediate(r)); }
    if (!done()) throw new Error("not reached");
  };
  let n = 0;
  const edit = async (label) => {
    const before = renderer.stats();
    h.fake.controls.changeDocument(document, text(n += 1));
    for (let i = 0; i < 20; i += 1) await studio.advance(100);
    await studio.until(() => renderer.stats().workerRenders > before.workerRenders
      && renderer.stats().workerComments > before.workerComments, "a render and a listing");
    say(label);
  };
  const read = (n2, signal) => renderer.comments({ kind: "read", source: text(n2) }, "action", signal);
  const job = async (label) => { const r = await read(n += 1); await studio.settle(); say(`${label} (threads read ${r.threads?.length ?? "?"})`); };
  const elapse = async (ms) => { studio.timers.tick(ms); await studio.settle(); };
  const show = async (visible) => { panel.visible = visible; panel.onViewState.fire({ webviewPanel: panel }); await studio.settle(); };

  await edit("visible: edit (render and listing)");
  await elapse(10 * MINUTE);
  await job("visible 10 min: comment job alone");
  await elapse(10 * MINUTE);
  await edit("visible 10 min after a comment job: edit");

  const controller = new AbortController();
  const aborted = read(n += 1, controller.signal).then(() => "resolved", (e) => e.constructor.name);
  controller.abort();
  console.log("aborted comment job ends with".padEnd(58), await aborted);
  await elapse(10 * MINUTE);
  await job("visible 10 min after an aborted comment job");

  await show(false);
  await job("hidden: comment job");
  await elapse(4 * MINUTE);
  await job("hidden 4 min: comment job");
  await elapse(6 * MINUTE);
  await job("hidden 6 min: comment job (a new thread expected)");

  // A comment job running while the preview is hidden, still running when it is shown again.
  const running = read(n += 1);
  await show(true);
  await running;
  await studio.settle();
  await elapse(10 * MINUTE);
  await job("job ran over a show, then 10 min visible");

  // A comment job running when the last preview is hidden: the delay starts when it ends.
  const last = read(n += 1);
  await show(false);
  await last;
  await studio.settle();
  await elapse(6 * MINUTE);
  await job("job ran over a hide, then 6 min (a new thread expected)");

  // A render and a comment job asked together while visible: one thread serves both in turn.
  await show(true);
  await spin(() => true);
  await edit("shown again: edit");
  await elapse(10 * MINUTE);
  await Promise.all([read(n += 1), read(n += 1), read(n += 1)]);
  await studio.settle();
  await elapse(10 * MINUTE);
  await job("three queued jobs, then 10 min visible");
  panel.dispose();
  await studio.settle();
  await job("closed: comment job");
  await elapse(6 * MINUTE);
  await job("closed 6 min: comment job (a new thread expected)");
});
