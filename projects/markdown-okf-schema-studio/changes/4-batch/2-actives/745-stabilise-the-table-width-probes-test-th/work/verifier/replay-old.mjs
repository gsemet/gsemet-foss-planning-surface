// The old test (origin/main) repeated: as it was, after a wait for the toolbar hint, and with that wait and a forced pass.
import { spawnSync } from "node:child_process";
import * as fs from "node:fs";
import { createRequire } from "node:module";
import * as path from "node:path";

const require = createRequire(path.join(process.cwd(), "package.json"));
const { transformSync } = require("esbuild");
const old = spawnSync("git", ["show", "origin/main:test/page/widthVerdictsInChromium.test.ts"], { encoding: "utf8" }).stdout;
const title = old.indexOf("Auto adds the probes of all tables");
const open = old.indexOf("const page = await openPage(browser, pagePath);", title);
const end = open + "const page = await openPage(browser, pagePath);".length;
const waited = `${old.slice(0, end)}\n      await require("./chromiumPage.js").hintOver(page);\n      await rest(page);${old.slice(end)}`;
const rest = waited.indexOf("await rest(page);", waited.indexOf("spacer.style.height", waited.indexOf("Auto adds the probes of all tables")));
const forced = `${waited.slice(0, rest)}await rest(page);\n      await page.evaluate(() => window.dispatchEvent(new Event("resize")));\n      ${waited.slice(rest)}`;
for (const [name, code] of [["old as it was", old], ["old + hintOver", waited], ["old + hintOver + forced pass", forced]]) {
  const file = "out/test/page/zz-verifier-old.test.js";
  fs.writeFileSync(file, transformSync(code, { loader: "ts", format: "cjs", target: "node22" }).code);
  const results = [];
  for (let run = 0; run < 10; run += 1) {
    const done = spawnSync(process.execPath, ["--import", "./scripts/register-myst-patches.mjs", "--test",
      "--test-reporter=spec", "--test-name-pattern=Auto adds the probes", file],
    { env: { ...process.env, STUDIO_REQUIRE_CHROMIUM: "1" }, encoding: "utf8" });
    const doubled = /actual: \[ 'PRE', 'PRE', 'TABLE', 'TABLE', 'TABLE', 'TABLE' \]/u.test(done.stdout);
    results.push(done.status === 0 ? "pass" : doubled ? "FAIL(doubled)" : "FAIL(other)");
    if (results.at(-1) === "FAIL(other)") console.log(done.stdout.slice(-1500));
  }
  console.log(`${name}: ${results.filter((r) => r !== "pass").length}/10 failed: ${results.join(" ")}`);
  fs.rmSync(file, { force: true });
}
