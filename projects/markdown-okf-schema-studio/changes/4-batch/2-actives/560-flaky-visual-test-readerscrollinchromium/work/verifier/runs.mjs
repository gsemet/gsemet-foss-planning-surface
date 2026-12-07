// Verifier runner: node runs.mjs <repo root> <log> <runs> [test file relative to the root]
// Runs the browser test N times with STUDIO_REQUIRE_CHROMIUM=1; the home folder is redacted in the log.
import { spawnSync } from "node:child_process";
import * as fs from "node:fs";
import * as os from "node:os";

const [root, log, count, file = "out/test/page/readerScrollInChromium.test.js"] = process.argv.slice(2);
const home = os.homedir();
const forms = [home.replaceAll("\\", "\\\\"), home, home.replaceAll("\\", "/")];
const redact = (text) => forms.reduce((out, form) => out.replaceAll(form, "<home>"), text);
fs.writeFileSync(log, "");
for (let run = 1; run <= Number(count); run += 1) {
  const started = Date.now();
  const result = spawnSync(process.execPath, ["scripts/node-test.mjs", "breakout", file], {
    cwd: root,
    env: { ...process.env, STUDIO_REQUIRE_CHROMIUM: "1" },
    encoding: "utf8",
    maxBuffer: 64 * 1024 * 1024,
  });
  const output = redact(`${result.stdout}${result.stderr}`);
  fs.appendFileSync(log, `=== run ${run}: exit ${result.status}, ${Math.round((Date.now() - started) / 1000)} s\n${output}\n`);
  const summary = output.split("\n").filter((line) => /(^ℹ (tests|pass|fail|skipped) )|missed the window|rests at the browser|every attempt|^✔|^✖/u.test(line.trim()));
  console.log(`=== run ${run}: exit ${result.status}, ${Math.round((Date.now() - started) / 1000)} s`);
  console.log(summary.join("\n"));
}
