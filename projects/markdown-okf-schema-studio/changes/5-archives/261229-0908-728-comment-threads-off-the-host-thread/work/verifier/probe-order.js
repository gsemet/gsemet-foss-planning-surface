// Verifier probe (CR-728): order and failure on the SHIPPED worker bundle, and a failed listing in the session.
// usage: node --import file:///<tree>/scripts/register-myst-patches.mjs probe-order.js <tree>
"use strict";
const path = require("node:path");
const tree = path.resolve(process.argv[2]);
const load = (p) => require(path.join(tree, p));
const { createWorkerRenderer } = load("out/src/node-services/renderWorker");
const { fixture, root, TEXT, settle } = load("out/test/session/threadChangeFixture");
const { runCommentJob } = load("out/src/core/comments/commentJobs");
const { createNodeFileSystem } = load("out/src/node-services/nodeFileSystem");

const scriptPath = path.join(tree, "out/bundle/renderWorker.js");
const big = Array.from({ length: 1500 }, (_, i) => `## S ${i}\n\nParagraph ${i} with *emphasis*.\n`).join("\n");
const input = { text: big, documentPath: `${root}/a.md`, workspaceRoot: root, restrictedReads: false };
const read = { kind: "read", source: TEXT };

async function main() {
  // 1. Order on the bundle: listing asked first, then render, then action, all behind a running render.
  let renderer = createWorkerRenderer({ scriptPath });
  const done = [];
  const track = (name, p) => p.then(() => done.push(name), (e) => done.push(`${name}:${e.constructor.name}`));
  await renderer.render({ ...input, text: "# warm\n" });
  const controller = new AbortController();
  const all = [
    track("running render", renderer.render(input)),
    track("listing", renderer.comments(read, "listing")),
    track("dropped listing", renderer.comments(read, "listing", controller.signal)),
    track("waiting render", renderer.render(input)),
    track("action", renderer.comments(read, "action")),
  ];
  controller.abort();
  await Promise.all(all);
  console.log(JSON.stringify({ check: "order", done, stats: renderer.stats() }));

  // 2. A render aborted while a comment job waits, on the bundle.
  const stale = new AbortController();
  const render = renderer.render({ ...input, text: big.replace(/Paragraph/g, "Other words") }, stale.signal);
  const waiting = renderer.comments(read, "action");
  await new Promise((r) => setTimeout(r, 20));
  stale.abort();
  const rendered = await render.then(() => "finished", (e) => e.constructor.name);
  const answer = await waiting;
  const expected = await runCommentJob(read, createNodeFileSystem());
  console.log(JSON.stringify({ check: "render aborted", rendered, sameAnswer: JSON.stringify(answer) === JSON.stringify(expected), threads: answer.threads.length, stats: renderer.stats() }));
  renderer.dispose();

  // 3. Session: a listing that fails posts nothing over the shown threads, and the next one asks again.
  let asked = 0;
  let fail = false;
  const flaky = {
    render: () => Promise.reject(new Error("no render")),
    comments: (job) => { asked += 1; return fail ? Promise.reject(new Error("worker died")) : runCommentJob(job, createNodeFileSystem()); },
    warm: () => undefined,
    dispose: () => undefined,
  };
  const host = fixture({ text: `${TEXT}\nFailed listing probe.\n`, previewRenderer: flaky });
  const logged = [];
  Object.assign(host.manager.host.logger, { error: (m, e) => logged.push(`${m} ${e && e.message}`), warn: (m) => logged.push(String(m)) });
  const listings = () => host.posted.filter((m) => m.type === "previewComments");
  const list = async () => { host.manager.comments.schedule(host.preview, 0); await new Promise((r) => setTimeout(r, 100)); await settle(); };
  await list();
  const first = { asked, posted: listings().length, threads: listings().at(-1)?.threads.length };
  const edit = async (words) => {
    await host.store.applyEdits(host.document, [{ start: 0, end: 0, text: words }]);
    host.preview.stage = { ...host.preview.stage, sourceText: host.document.getText(), activeDocumentRevision: host.document.revision };
  };
  fail = true;
  await edit("Typed once.\n\n");
  await list();
  const failed = { asked, posted: listings().length };
  fail = false;
  await list();
  const again = { asked, posted: listings().length, threads: listings().at(-1)?.threads.length };
  console.log(JSON.stringify({ check: "failed listing", first, failed, again, logged, otherMessages: host.posted.filter((m) => m.type !== "previewComments").map((m) => m.type) }));
}

main().then(() => process.exit(0), (error) => { console.error(error); process.exit(1); });
