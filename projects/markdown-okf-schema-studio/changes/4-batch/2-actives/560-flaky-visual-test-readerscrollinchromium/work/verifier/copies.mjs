// Verifier probes on copies of the compiled test, in <root>/out/test/page/ (removed afterwards).
// node copies.mjs <repo root>
import { spawnSync } from "node:child_process";
import * as fs from "node:fs";
import * as os from "node:os";
import * as path from "node:path";

const root = process.argv[2];
const dir = path.join(root, "out", "test", "page");
const source = fs.readFileSync(path.join(dir, "readerScrollInChromium.test.js"), "utf8");
const home = os.homedir();
const redact = (text) => [home.replaceAll("\\", "\\\\"), home, home.replaceAll("\\", "/")]
  .reduce((out, form) => out.replaceAll(form, "<home>"), text);

function replaceOnce(text, from, to) {
  if (text.split(from).length !== 2) throw new Error(`expected exactly one occurrence of: ${from}`);
  return text.replace(from, () => to);
}

function run(name, text, env = {}, extra = []) {
  const file = path.join(dir, `zz-verify-${name}.test.js`);
  fs.writeFileSync(file, text);
  try {
    const result = spawnSync(process.execPath, ["--import", "./scripts/register-myst-patches.mjs", "--test",
      "--test-reporter=spec", ...extra, path.relative(root, file).replaceAll("\\", "/")], {
      cwd: root, env: { ...process.env, STUDIO_REQUIRE_CHROMIUM: "1", ...env }, encoding: "utf8",
    });
    console.log(`=== ${name}: exit ${result.status}`);
    return redact(`${result.stdout}${result.stderr}`);
  } finally {
    fs.rmSync(file, { force: true });
  }
}

const keep = /missed the window|every attempt|attempt \d\/3|AssertionError|^\s*(✔|✖)|ℹ (tests|pass|fail|skipped) /u;
const show = (output) => console.log([...new Set(output.split("\n").filter((line) => keep.test(line)))].join("\n"));

// 1. The exact trace text of the failed CI run (copied from the forge's log), and missed orders,
//    given to the compiled hitWindow.
const ciTrace = "settle-run@0(0ms) scroll@200(144ms) layout@200+1pending(379ms) key@200+1pending(382ms) "
  + "scroll@725+1pending(394ms) settle-run@725(395ms) hold-start@725(398ms) hold-end@725(798ms)";
const probe = `
const parse = (line) => line.split(" ").map((word) => {
  const m = /^([a-z-]+)@(\\d+)(?:\\+(\\d+)pending)?\\((\\d+)ms\\)$/.exec(word);
  if (!m) throw new Error("unparsed " + word);
  return { kind: m[1], y: Number(m[2]), settlingPending: Number(m[3] ?? 0), at: Number(m[4]) };
});
const ci = parse(${JSON.stringify(ciTrace)});
const variants = {
  "CI trace of run 46893033237": ci,
  "pass before the key's scroll": [ci[0], ci[1], ci[2], ci[3], ci[5], ci[4]],
  "second pass pending, first ran before the scroll": [ci[0], ci[1], ci[2], { ...ci[3], settlingPending: 2 }, { ...ci[5], settlingPending: 1 }, ci[4], ci[5]],
  "scroll with no pass pending": [ci[0], ci[1], ci[2], ci[3], { ...ci[4], settlingPending: 0 }, ci[5]],
  "layout with no pass pending": [ci[0], ci[1], { ...ci[2], settlingPending: 0 }, ci[3], ci[4], ci[5]],
  "no key": [ci[0], ci[1], ci[2], ci[4], ci[5]],
  "key before the layout": [ci[0], ci[1], ci[3], ci[2], ci[4], ci[5]],
  "no scroll after the key": [ci[0], ci[1], ci[2], ci[3], ci[5]],
  "no pass after the scroll": [ci[0], ci[1], ci[2], ci[3], ci[4]],
};
for (const [label, seen] of Object.entries(variants)) {
  const got = hitWindow(seen);
  console.log("PROBE " + label + ": " + (got ? "HIT at scroll@" + got.y : "missed"));
}
`;
const probed = run("probe", source + probe, {}, ["--test-name-pattern=the window is proven"]);
console.log(probed.split("\n").filter((line) => /PROBE|ℹ (pass|fail) /u.test(line)).join("\n"));

// 2. A real miss: the key is not sent on the first N attempts, so the real hitWindow sees real events.
const press = "key = page.keyboard.press(KEY);";
const forced = replaceOnce(source, press,
  "globalThis.__n = (globalThis.__n ?? 0) + 1; if (globalThis.__n > Number(process.env.VERIFY_MISS)) key = page.keyboard.press(KEY);");
for (const misses of [1, 2, 3]) show(run(`miss-${misses}`, forced, { VERIFY_MISS: String(misses) }, ["--test-name-pattern=a key scroll"]));

// 3. The unit case on mutants of hitWindow (what it guards and what it does not).
const mutants = {
  "unchanged": source,
  "no-layout-pending-check": replaceOnce(source, "if (layoutAt < 0 || seen[layoutAt].settlingPending === 0)", "if (layoutAt < 0)"),
  "no-scroll-pending-check": replaceOnce(source, "if (scrollAt < 0 || seen[scrollAt].settlingPending === 0)", "if (scrollAt < 0)"),
  "no-order-check": replaceOnce(source, "return next(\"settle-run\", layoutAt) > scrollAt ? seen[scrollAt] : undefined;", "return seen[scrollAt];"),
};
for (const [name, text] of Object.entries(mutants)) show(run(`mutant-${name}`, text, {}, ["--test-name-pattern=the window is proven"]));
