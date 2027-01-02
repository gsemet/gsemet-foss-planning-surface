// Verifier probe for CR-661: drives the compiled real module (out/src/page/modules/diagramQueue.js
// of the worktree given as argv[2]) with a window that uses real timers: rAF = 16 ms timer, an
// IntersectionObserver that reports on-screen elements one "rendering step" (16 ms) after observe(),
// a draw that takes 25 ms. Nothing is written. Usage: node probe-queue.cjs <worktree>
const path = require("node:path");
const root = process.argv[2];
const { createDiagramScheduler } = require(path.join(root, "out/src/page/modules/diagramQueue.js"));
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

function makeWindow(onScreen, { raf = true } = {}) {
  const observed = new Set();
  let cb;
  class IO {
    constructor(fn) { cb = fn; }
    observe(t) {
      observed.add(t);
      setTimeout(() => { if (observed.has(t) && onScreen.has(t)) cb([{ target: t, isIntersecting: true }]); }, 16);
    }
    unobserve(t) { observed.delete(t); }
  }
  const w = {
    addEventListener() {},
    setTimeout: (fn, ms) => setTimeout(fn, ms),
    IntersectionObserver: IO,
  };
  if (raf) w.requestAnimationFrame = (fn) => setTimeout(fn, 16);
  return { w, observed, report: (t) => cb([{ target: t, isIntersecting: true }]) };
}
const doc = { addEventListener() {}, dispatchEvent() { return true; } };
const el = (id) => ({ id, isConnected: true });
const results = [];
const check = (name, ok, detail) => { results.push(ok); console.log(`${ok ? "PASS" : "FAIL"} ${name}${detail ? " :: " + detail : ""}`); };

async function scenarioEdited(kind) {
  const onScreen = new Set();
  const { w, observed } = makeWindow(onScreen);
  const order = [];
  const sched = createDiagramScheduler({ document: doc, window: w, draw: async (e) => { order.push(e.id); await sleep(25); } });
  const off = Array.from({ length: 12 }, (_, i) => el(`off-${i}`));
  sched.enqueue(off);
  await sleep(120); // first frame, then a few drawings
  const edited = el("edited");
  onScreen.add(edited);
  const at = order.length;
  sched.enqueue(kind === "function" ? () => [edited] : [edited]);
  await sleep(1200);
  const pos = order.indexOf("edited");
  const between = pos - at;
  check(`edited visible diagram (${kind}) is drawn before the waiting offscreen ones`,
    pos >= 0 && pos < order.length - 1 && between <= 3, `drawn before=${at}, position=${pos}, offscreen drawn between enqueue and edit=${between}, total=${order.length}, order=${order.join(",")}`);
  check(`all 13 drawn once and nothing left observed (${kind})`, order.length === 13 && observed.size === 0, `drawn=${order.length} observed=${observed.size}`);
}

async function scenarioBeforeTurn(mode) {
  const { w, observed } = makeWindow(new Set());
  const errors = [];
  const origError = console.error;
  console.error = (...a) => errors.push(a);
  let calls = 0; let failing = true; let timerRanAt = -1;
  const order = [];
  const sched = createDiagramScheduler({
    document: doc, window: w,
    beforeTurn: mode === "throw"
      ? () => { calls += 1; if (calls > 300) return; if (failing) throw new Error("boom"); }
      : async () => { calls += 1; if (calls > 300) return; if (failing) throw new Error("boom"); },
    draw: async (e) => { order.push(e.id); await sleep(5); },
  });
  const rejections = [];
  const onRej = (r) => rejections.push(r);
  process.on("unhandledRejection", onRej);
  sched.enqueue([el("a"), el("b")]);
  sched.enqueue(() => [el("c")]);
  setTimeout(() => { timerRanAt = calls; }, 40);
  await sleep(300);
  console.error = origError;
  check(`failing beforeTurn (${mode}): called once, a timer ran after one call, one report, nothing drawn, none observed, no unhandled rejection`,
    calls === 1 && timerRanAt === 1 && errors.length === 1 && order.length === 0 && observed.size === 0 && rejections.length === 0,
    `calls=${calls} callsWhenTimerRan=${timerRanAt} reports=${errors.length} drawn=${order.length} observed=${observed.size} rejections=${rejections.length}`);
  failing = false;
  sched.enqueue([el("later")]);
  await sleep(100);
  process.off("unhandledRejection", onRej);
  check(`later enqueue draws after a failed beforeTurn (${mode})`, order.join(",") === "later" && calls === 2, `order=${order.join(",")} calls=${calls}`);
}

async function scenarioTwoRequests() {
  const { w, observed, report } = makeWindow(new Set());
  const order = []; const obsAtDraw = [];
  const shared = el("shared");
  const sched = createDiagramScheduler({ document: doc, window: w, draw: async (e) => { order.push(e.id); if (e === shared) obsAtDraw.push(observed.has(shared)); await sleep(25); } });
  sched.enqueue([el("o1"), el("o2"), el("o3"), shared]);
  await sleep(60); // o1 drawing
  sched.enqueue([shared]); // an edit, then a theme change: two requests hold the same diagram
  report(shared); // the browser reports it near the viewport
  await sleep(800);
  // First drawing of shared (newest request) is while the older request still holds it: observed.
  // Second drawing (last holder) is after the last request let go: no longer observed.
  check("diagram in two requests: observed while another request holds it, released by the last one",
    obsAtDraw.length === 2 && obsAtDraw[0] === true && obsAtDraw[1] === false && observed.size === 0,
    `shared drawn ${obsAtDraw.length} times, observed at each draw=${JSON.stringify(obsAtDraw)}, observed at end=${observed.size}, order=${order.join(",")}`);
}

async function scenarioTheme() {
  const onScreen = new Set();
  const { w } = makeWindow(onScreen);
  let theme = "dark"; let used = ""; const events = [];
  const sched = createDiagramScheduler({
    document: doc, window: w,
    beforeTurn: async () => { await sleep(1); used = theme; events.push(`turn:${theme}`); },
    draw: async (e) => { events.push(`draw:${e.id}@${used}`); await sleep(25); },
  });
  sched.enqueue(Array.from({ length: 6 }, (_, i) => el(`off-${i}`)));
  await sleep(100);
  theme = "cream";
  const vis = el("visible"); onScreen.add(vis);
  sched.enqueue([vis]);
  await sleep(800);
  const drawn = events.find((e) => e.startsWith("draw:visible"));
  check("visible diagram of a request after a theme change is drawn with the new theme", drawn === "draw:visible@cream", `${drawn}; events=${events.join(" ")}`);
}

async function scenarioNoRaf() {
  const { w } = makeWindow(new Set(), { raf: false });
  const order = []; let turns = 0;
  const sched = createDiagramScheduler({ document: doc, window: w, parallelWithoutRaf: true, beforeTurn: () => { turns += 1; }, draw: async (e) => { order.push(e.id); await sleep(10); } });
  const gone = el("gone"); gone.isConnected = false;
  sched.enqueue([el("a"), gone, el("b")]);
  sched.enqueue([el("c")]);
  await sleep(150);
  check("no-rAF path (parallelWithoutRaf): requests drawn in order, detached skipped, one beforeTurn for two requests queued before its first run", order.join(",") === "a,b,c" && turns === 1, `order=${order.join(",")} turns=${turns}`);
}

async function scenarioBeforeTurnEnqueues() {
  const { w } = makeWindow(new Set());
  const order = []; let once = false; let sched;
  sched = createDiagramScheduler({
    document: doc, window: w,
    beforeTurn: () => { if (once) return; once = true; sched.enqueue(() => [el("from-bt")]); },
    draw: async (e) => { order.push(e.id); await sleep(5); },
  });
  sched.enqueue([el("first")]);
  await sleep(200);
  check("beforeTurn may enqueue: both drawn, queue ends", order.join(",") === "first,from-bt" || order.join(",") === "from-bt,first", `order=${order.join(",")}`);
}

(async () => {
  await scenarioEdited("array");
  await scenarioEdited("function");
  await scenarioBeforeTurn("throw");
  await scenarioBeforeTurn("reject");
  await scenarioTwoRequests();
  await scenarioTheme();
  await scenarioNoRaf();
  await scenarioBeforeTurnEnqueues();
  console.log(results.every(Boolean) ? "ALL PASS" : "SOME FAIL");
  process.exit(results.every(Boolean) ? 0 : 1);
})();
