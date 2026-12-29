// C2 and C3 replay, run from the worktree root after `npm run compile`.
// C2 edits copies in out/ only. C3 edits one src file at a time and writes its original bytes back.
import { spawnSync } from "node:child_process";
import * as fs from "node:fs";
import { createRequire } from "node:module";
import * as path from "node:path";

const require = createRequire(path.join(process.cwd(), "package.json"));
const { transformSync } = require("esbuild");
const testFile = "test/page/widthVerdictsInChromium.test.ts";
const scratch = [];

const git = (...args) => spawnSync("git", args, { encoding: "utf8" }).stdout;
function once(text, from, to) {
  const parts = text.split(from);
  if (parts.length !== 2) throw new Error(`expected one match of ${from}, got ${parts.length - 1}`);
  return parts.join(to);
}
function run(label, file) {
  const done = spawnSync(process.execPath, ["--import", "./scripts/register-myst-patches.mjs", "--test",
    "--test-reporter=spec", "--test-name-pattern=Auto adds the probes", file],
  { env: { ...process.env, STUDIO_REQUIRE_CHROMIUM: "1" }, encoding: "utf8" });
  const out = `${done.stdout}${done.stderr}`;
  console.log(`=== ${label}: exit ${done.status}`);
  const lines = out.split("\n");
  const from = lines.findIndex((l) => /failing tests/.test(l));
  console.log((from < 0 ? lines.filter((l) => /^(passes counted|✔|ℹ (pass|fail|skipped))/u.test(l)) : lines.slice(from, from + 30)).join("\n"));
}
function variant(label, source, forced) {
  let code = source;
  if (forced) {
    const at = code.indexOf("spacer.style.height", code.indexOf("Auto adds the probes of all tables"));
    const rest = code.indexOf("await rest(page);", at);
    code = `${code.slice(0, rest)}await rest(page);\n      await page.evaluate(() => window.dispatchEvent(new Event("resize")));\n      ${code.slice(rest)}`;
  }
  code = code.replace("const passes = await taken<string[]>(\"__passes\");", (m) => m + " console.log(\"passes counted \" + JSON.stringify(passes));");
  const file = `out/test/page/zz-verifier-${scratch.length}.test.js`;
  fs.writeFileSync(file, transformSync(code, { loader: "ts", format: "cjs", target: "node22" }).code);
  scratch.push(file);
  run(label, file);
}

try {
  const before = git("show", `origin/main:${testFile}`);
  const after = fs.readFileSync(testFile, "utf8");
  variant("C2 old test (origin/main), no forced pass", before, false);
  variant("C2 old test (origin/main), forced extra pass", before, true);
  variant("C2 new test, forced extra pass", after, true);
  const compiled = "out/test/page/widthVerdictsInChromium.test.js";
  for (const [label, file, from, to] of [
    ["C3 widthMode.ts reads each probe just after adding it", "src/page/modules/widthMode.ts",
      "plan.grid[0][0].appendChild(probe);", "plan.grid[0][0].appendChild(probe);\n      probe.getBoundingClientRect();"],
    ["C3 widthVerdicts.ts remember reads again what keep read", "src/page/modules/widthVerdicts.ts",
      "untouched.has(wrapper) ? contents.get(wrapper) : undefined", "undefined"],
  ]) {
    const original = fs.readFileSync(file);
    try {
      fs.writeFileSync(file, once(original.toString("utf8"), from, to));
      console.log(`--- ${label}\n${git("diff", "--stat", "--", "src").trim()}`);
      run(label, compiled);
    } finally {
      fs.writeFileSync(file, original);
    }
  }
} finally {
  for (const file of scratch) fs.rmSync(file, { force: true });
  console.log(`=== git status after: [${git("status", "--porcelain").trim()}]`);
}
