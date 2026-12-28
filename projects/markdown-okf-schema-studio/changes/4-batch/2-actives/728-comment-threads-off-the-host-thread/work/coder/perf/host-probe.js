"use strict";
/**
 * CR-728 C8: the host side of one thread listing and one comment creation on the campaign's 2 MB
 * document with its 400 threads written in the Markdown. No VS Code and no browser: the real
 * PreviewManager over the in-memory document store (test/session/threadChangeFixture).
 *
 * For each action: wall time, the longest time the host event loop did not run a 5 ms timer, the busy
 * time of the host thread's CPU profile (the worker thread is not profiled) and its self-time top.
 *
 * usage (from the worktree): node --import ./scripts/register-myst-patches.mjs host-probe.js <worktree>
 *   [--out <compiled dir, default <worktree>/out>] [--worker] [--runs 3] [--save <folder for .cpuprofile>]
 */
const path = require("node:path");
const fs = require("node:fs");
const os = require("node:os");
const inspector = require("node:inspector/promises");

const W = path.resolve(process.argv[2]);
const option = (name, fallback) => process.argv.includes(name) ? process.argv[process.argv.indexOf(name) + 1] : fallback;
const OUT = path.resolve(option("--out", path.join(W, "out")));
const WORKER = process.argv.includes("--worker");
const RUNS = Number(option("--runs", "3"));
const SAVE = option("--save", undefined);
const out = (file) => require(path.join(OUT, file));

const { perfComplexDocument } = out("test/probe/perfComplexDocument.js");
const { fixture, root: hostRoot } = out("test/session/threadChangeFixture.js");
const format = out("src/core/comments/inFileFormat.js");

const ms = (value) => Math.round(value);
const pause = (time) => new Promise((resolve) => setTimeout(resolve, time));
const cpuTimes = () => os.cpus().reduce((all, cpu) => {
  const total = Object.values(cpu.times).reduce((a, b) => a + b, 0);
  return { idle: all.idle + cpu.times.idle, total: all.total + total };
}, { idle: 0, total: 0 });
async function machineLoad() {
  const a = cpuTimes();
  await pause(2000);
  const b = cpuTimes();
  return `cpu ${Math.round(100 * (1 - (b.idle - a.idle) / (b.total - a.total)))} %, free ${(os.freemem() / 2 ** 30).toFixed(1)} GB`;
}

/** Markers in the Markdown for every thread of the comments file, its blocks at the end (as save-split.js). */
function threadsInMarkdown(text, sidecar) {
  const lines = text.split("\n");
  const blocks = [];
  for (const thread of JSON.parse(sidecar).threads) {
    const index = thread.anchor.line - 1;
    const line = lines[index];
    if (line === undefined) continue;
    const at = line.indexOf(thread.anchor.quote);
    if (at < 0) continue;
    lines[index] = line.slice(0, at) + format.markerText(thread.id, "start") + thread.anchor.quote
      + format.markerText(thread.id, "end") + line.slice(at + thread.anchor.quote.length);
    blocks.push(format.serializeThreadBlock(thread.id, thread.resolved, thread.comments, "\n"));
  }
  return { text: `${lines.join("\n").replace(/\n*$/u, "")}\n\n${blocks.join("\n\n")}\n`, placed: blocks.length };
}

/** The `index`-th plain "Probe " paragraph, characters 12 to 30, as the page posts a selection. */
function selectionIn(text, index) {
  const lines = text.split("\n");
  const found = [];
  for (let line = 0; line < lines.length; line += 1) {
    const value = lines[line];
    if (value.startsWith("Probe ") && value.length > 40 && !/[`*_[\]<>{}$|\\]/u.test(value)
      && lines[line - 1] === "" && lines[line + 1] === "") found.push(line);
  }
  const line = found[index % found.length];
  const edge = (offset) => ({ line: line + 1, endLine: line + 1, text: lines[line], offset });
  return { kind: "range", start: edge(12), end: edge(30) };
}

const debug = {};
async function measured(name, profiler, act, done) {
  let longest = 0;
  let last = performance.now();
  const tick = () => {
    const now = performance.now();
    longest = Math.max(longest, now - last);
    last = now;
  };
  const timer = setInterval(tick, 5);
  await profiler.post("Profiler.start");
  const start = performance.now();
  last = start;
  const acting = act();
  Promise.resolve(acting).then(() => console.log(`  ${name} request resolved after ${ms(performance.now() - start)} ms`), (error) => console.log(error));
  while (!done()) {
    if (performance.now() - start > 450000) throw new Error(`${name}: no answer; posted ${JSON.stringify(debug.posted?.map((m) => m.type))}`);
    await pause(2);
  }
  const wall = performance.now() - start;
  tick();
  const { profile } = await profiler.post("Profiler.stop");
  clearInterval(timer);
  await acting;
  const byId = new Map(profile.nodes.map((node) => [node.id, node]));
  let busy = 0;
  const self = new Map();
  profile.samples.forEach((id, index) => {
    const { functionName, url } = byId.get(id).callFrame;
    if (functionName === "(idle)" || functionName === "(root)") return;
    const time = Math.max(0, profile.timeDeltas[index] ?? 0) / 1000;
    busy += time;
    const key = `${functionName || "(anonymous)"} ${url.split("/").pop() || "native"}`;
    self.set(key, (self.get(key) ?? 0) + time);
  });
  if (SAVE) {
    fs.mkdirSync(SAVE, { recursive: true });
    fs.writeFileSync(path.join(SAVE, `${name}.cpuprofile`), JSON.stringify(profile));
  }
  const top = [...self].sort((a, b) => b[1] - a[1]).slice(0, 6).map(([key, time]) => `${key} ${ms(time)}`).join("; ");
  return { wall: ms(wall), longest: ms(longest), busy: ms(busy), top };
}

async function main() {
  const generated = perfComplexDocument("2m", "mix");
  const converted = threadsInMarkdown(generated.files["report.md"], generated.files["report.comments.json"]);
  for (const [name, content] of Object.entries(generated.files)) {
    if (name === "report.md" || name === "report.comments.json") continue;
    const target = path.join(hostRoot, name);
    fs.mkdirSync(path.dirname(target), { recursive: true });
    fs.writeFileSync(target, content);
  }
  console.log(`compiled: ${OUT === path.join(W, "out") ? "out (the worktree now)" : path.basename(OUT)}; worker: ${WORKER}`);
  console.log(`document: ${converted.text.length} chars, ${converted.placed} threads in the Markdown; ${await machineLoad()}`);
  const profiler = new inspector.Session();
  profiler.connect();
  await profiler.post("Profiler.enable");
  await profiler.post("Profiler.setSamplingInterval", { interval: 500 });
  const renderer = WORKER ? out("src/node-services/renderWorker.js").createWorkerRenderer() : undefined;
  renderer?.warm();
  await pause(3000);
  const rows = [];
  for (let run = 0; run < RUNS; run += 1) {
    // Another text per run, so that no run reads what an earlier one kept.
    const text = `${converted.text}\nRun ${run}.\n`;
    const host = fixture({ text });
    debug.posted = host.posted;
    for (const level of ["error", "warn"]) host.manager.host.logger[level] = (...args) => console.log(level, ...args);
    host.manager.host.ui.showWarning = async (text) => { console.log("warning:", text); return undefined; };
    if (renderer) host.manager.host.previewRenderer = renderer;
    const files = host.manager.host.files;
    for (const method of ["stat", "readFile"]) {
      const stub = files[method];
      files[method] = async (file) => {
        try { return await stub(file); } catch (error) {
          if (file.endsWith(".comments.json") || !fs.existsSync(file)) throw error;
          if (method === "readFile") return fs.readFileSync(file);
          const stat = fs.statSync(file);
          return { kind: stat.isDirectory() ? "directory" : "file", size: stat.size, mtimeMs: stat.mtimeMs };
        }
      };
    }
    const listing = await measured(`listing-${run}`, profiler,
      () => host.manager.comments.schedule(host.preview, 0),
      () => host.posted.some((message) => message.type === "previewComments"));
    const listed = host.posted.find((message) => message.type === "previewComments").threads.length;
    await pause(500);
    console.log(`run ${run} listing: wall ${listing.wall} ms, longest ${listing.longest} ms, busy ${listing.busy} ms`);
    const creation = await measured(`creation-${run}`, profiler,
      () => host.request("previewCommentCreate", { selection: selectionIn(text, 11 + run), body: "A review comment." }),
      () => host.changes().length > 0 || host.results().length > 0);
    const result = host.results().at(-1) ?? { ok: true };
    console.log(`run ${run}: listing of ${listed} threads: wall ${listing.wall} ms, longest host block ${listing.longest} ms, host CPU busy ${listing.busy} ms`);
    console.log(`        top self: ${listing.top}`);
    console.log(`run ${run}: creation (ok ${result.ok}${result.ok ? "" : `, ${result.reason}`}, changes ${host.changes().length}): wall ${creation.wall} ms, longest host block ${creation.longest} ms, host CPU busy ${creation.busy} ms`);
    console.log(`        top self: ${creation.top}`);
    rows.push({ listing, creation });
    host.manager.comments.clear(host.preview);
    await pause(1000);
  }
  const median = (values) => [...values].sort((a, b) => a - b)[Math.floor(values.length / 2)];
  for (const action of ["listing", "creation"]) {
    console.log(`median ${action}: wall ${median(rows.map((row) => row[action].wall))} ms, longest block ${median(rows.map((row) => row[action].longest))} ms, host CPU ${median(rows.map((row) => row[action].busy))} ms`);
  }
  if (renderer) console.log(`renderer: ${JSON.stringify(renderer.stats)}`);
  console.log(`load after: ${await machineLoad()}`);
  renderer?.dispose();
}

main().then(() => process.exit(0), (error) => { console.error(error); process.exit(1); });
