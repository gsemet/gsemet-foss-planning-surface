// Runs the helpers of findInPreview.test.ts, cut out of the file at a git revision, against stubbed frames.
// usage: node exercise.js <worktree>
const path = require("node:path");
const { execFileSync } = require("node:child_process");
const assert = require("node:assert/strict");

const tree = path.resolve(process.argv[2]);
const esbuild = require(path.join(tree, "node_modules", "esbuild"));
const parser = require(path.join(tree, "node_modules", "@babel", "parser"));
const FILE = "test/integration/findInPreview.test.ts";

function load(rev) {
  const text = execFileSync("git", ["-C", tree, "show", `${rev}:${FILE}`], { encoding: "utf8" });
  const wanted = ["REPLACED_FRAME", "waitFor", "liveFrame", "onLiveFrame"];
  const nameOf = (s) => s.type === "FunctionDeclaration" ? s.id.name : s.type === "VariableDeclaration" ? s.declarations[0].id.name : "";
  const found = parser.parse(text, { sourceType: "module", plugins: ["typescript"] }).program.body.filter((s) => wanted.includes(nameOf(s)));
  const js = esbuild.transformSync(found.map((s) => text.slice(s.start, s.end)).join("\n"), { loader: "ts" }).code;
  return new Function(`${js}\nreturn { ${found.map(nameOf).join(", ")} };`)();
}

// The first lines of the two errors of CI, runs 53008891218 and 53014319638.
const GET = "locator.getAttribute: Frame was detached\nCall log:\n  - waiting for locator('html')\n";
const CLICK = "locator.click: Frame was detached\nCall log:\n  - waiting for locator('[data-sphinx-preview-edit-toggle]')\n";

/** A page whose n-th live frame is script[n]; `use` errors come from the frame, the last entry repeats. */
function stubPage(script) {
  const log = { attempts: 0 };
  const frame = (step) => ({
    locator: () => ({
      count: async () => 1,
      getAttribute: async () => { log.attempts++; if (step) throw new Error(step); return "dark"; },
      click: async () => { log.attempts++; if (step) throw new Error(step); },
    }),
    frameElement: async () => ({ isVisible: async () => true }),
  });
  let n = 0;
  return { log, page: { frames: () => [frame(script[Math.min(n++, script.length - 1)])] } };
}

async function outcome(run) {
  const start = Date.now();
  try { return { ok: true, value: await run(), ms: Date.now() - start }; }
  catch (error) { return { ok: false, error, ms: Date.now() - start }; }
}
const first = (r) => r.ok ? `resolved ${JSON.stringify(r.value)}` : `rejected "${r.error.message.replace(/\n[\s\S]*?(?= State:|$)/, " ...")}"`;
const report = (name, r, extra = "") => console.log(`PASS ${name}: ${first(r)} after ${r.ms} ms${extra}`);

(async () => {
  const head = load("HEAD");
  const base = load("origin/main");
  console.log(`head helpers: ${Object.keys(head).join(", ")} | REPLACED_FRAME ${head.REPLACED_FRAME}`);
  const read = (live) => live.locator("html").getAttribute("x");
  const click = (live) => live.locator("toggle").click();

  for (const [name, message, use, want] of [["getAttribute detached once", GET, read, "dark"], ["click detached once", CLICK, click, undefined]]) {
    const { page, log } = stubPage([message, ""]);
    const r = await outcome(() => head.onLiveFrame(page, use));
    assert.ok(r.ok); assert.equal(r.value, want); assert.equal(log.attempts, 2);
    report(name, r, `, ${log.attempts} attempts`);
  }
  for (const message of ["Execution context was destroyed, most likely because of a navigation", "Cannot find context with specified id"]) {
    const { page, log } = stubPage([`frame.evaluate: ${message}`, ""]);
    const r = await outcome(() => head.onLiveFrame(page, read));
    assert.ok(r.ok); assert.equal(log.attempts, 2);
    report(`"${message}" once`, r);
  }
  for (const message of ["locator.click: Timeout 30000ms exceeded.\nCall log:\n  - element was detached from the DOM, retrying", "locator.click: Target page, context or browser has been closed", "Expected values to be strictly equal"]) {
    const { page, log } = stubPage([message, ""]);
    const r = await outcome(() => head.onLiveFrame(page, click));
    assert.ok(!r.ok); assert.equal(r.error.message, message); assert.equal(log.attempts, 1);
    report("another error", r, `, ${log.attempts} attempt`);
  }
  for (const [name, message, use] of [["getAttribute always detached", GET, read], ["click always detached", CLICK, click]]) {
    const { page, log } = stubPage([message]);
    const r = await outcome(() => head.onLiveFrame(page, use, 200));
    assert.ok(!r.ok); assert.match(r.error.message, /^Timed out waiting for a Studio webview frame that stays\. Last frame error: /); assert.ok(log.attempts > 1);
    report(name, r, `, ${log.attempts} attempts`);
  }
  {
    const r = await outcome(() => head.onLiveFrame({ frames: () => [] }, read, 200));
    assert.ok(!r.ok); assert.match(r.error.message, /no visible Studio webview frame/);
    report("never a visible frame", r);
  }
  {
    // A predicate of an outer wait that goes through onLiveFrame: the inner timeout is retried, the outer one still ends red.
    const { page } = stubPage([CLICK]);
    const r = await outcome(() => head.waitFor("outer", async () => { await head.onLiveFrame(page, click, 100); return true; }, 300, async () => "explained"));
    assert.ok(!r.ok); assert.match(r.error.message, /^Timed out waiting for outer\./); assert.match(r.error.message, /State: explained$/); assert.ok(r.ms < 1000);
    report("nested wait, always detached", r);
  }
  {
    let calls = 0;
    const r = await outcome(() => head.waitFor("state", () => { if (++calls === 1) throw new Error(GET); return true; }));
    assert.ok(r.ok); assert.equal(calls, 2);
    report("waitFor predicate detached once", r);
  }
  {
    const r = await outcome(() => head.waitFor("never true", () => false, 200));
    assert.ok(!r.ok); assert.equal(r.error.message, "Timed out waiting for never true.");
    report("predicate always false", r);
  }
  {
    let calls = 0;
    const r = await outcome(() => base.waitFor("state", () => { if (++calls === 1) throw new Error(GET); return true; }));
    assert.ok(!r.ok); assert.equal(calls, 1);
    report("counter-proof, origin/main waitFor, detached once", r);
  }
  console.log("all cases passed");
})().catch((error) => { console.error("FAIL", error); process.exitCode = 1; });
