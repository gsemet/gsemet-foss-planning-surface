// Times each phase of the TRUST-006 test (test/security/installAndPackage.test.ts) on this machine, in a
// temporary copy that is removed at the end. Reads the checkout, writes nothing to it.
// Usage: node time-phases.mjs <checkout> [--cold]   (--cold: npm ci with an empty npm cache)
import { execFileSync, spawnSync } from "node:child_process";
import * as fs from "node:fs";
import * as os from "node:os";
import * as path from "node:path";

const checkout = path.resolve(process.argv[2]);
const cold = process.argv.includes("--cold");
const work = fs.mkdtempSync(path.join(os.tmpdir(), "time-phases-"));
const copy = path.join(work, "copy");
const env = Object.fromEntries(Object.entries(process.env).filter(([name]) => !/^(?:npm_|init_cwd$|node_test_context$)/iu.test(name)));
env.UV_PROJECT_ENVIRONMENT = path.join(checkout, ".venv");
if (cold) env.npm_config_cache = path.join(work, "empty-cache");
const npmCli = path.join(path.dirname(process.execPath), "node_modules", "npm", "bin", "npm-cli.js");
const vsix = "out/reports/package/markdown-okf-schema-studio.vsix";

function phase(name, action) {
  const started = Date.now();
  action();
  console.log(`${name.padEnd(28)} ${((Date.now() - started) / 1000).toFixed(1)} s`);
}
function run(command, args, cwd = copy) {
  const result = spawnSync(command, args, { cwd, env, encoding: "utf8", maxBuffer: 64 * 1024 * 1024 });
  if (result.status !== 0) throw new Error(`${command} ${args.join(" ")} failed:\n${`${result.stdout}${result.stderr}`.slice(-4000)}`);
  return result.stdout;
}
const node = (...args) => run(process.execPath, args);
const npm = (...args) => node(npmCli, ...args);

try {
  phase("copy tracked files", () => {
    const tracked = execFileSync("git", ["ls-files", "-z"], { cwd: checkout, encoding: "utf8", maxBuffer: 64 * 1024 * 1024 })
      .split("\0").filter((file) => file !== "" && fs.existsSync(path.join(checkout, file)));
    for (const file of tracked) {
      fs.mkdirSync(path.dirname(path.join(copy, file)), { recursive: true });
      fs.copyFileSync(path.join(checkout, file), path.join(copy, file));
    }
  });
  phase(`npm ci (${cold ? "empty" : "warm"} cache)`, () => npm("ci", "--prefer-offline", "--no-audit", "--no-fund"));
  phase("npm run compile", () => npm("run", "compile"));
  phase("npm run bundle", () => npm("run", "bundle"));
  fs.mkdirSync(path.join(copy, "out/reports/package"), { recursive: true });
  phase("vsce package", () => node("node_modules/@vscode/vsce/vsce", "package", "--out", vsix, "--skip-license",
    "--baseContentUrl", "https://example.invalid/", "--baseImagesUrl", "https://example.invalid/"));
  phase("package_secret_scan", () => run("uv", ["run", "--no-sync", "python", "scripts/package_secret_scan.py", "--vsix", vsix]));
  phase("package_content_check", () => run("uv", ["run", "--no-sync", "python", "scripts/package_content_check.py", "--vsix", vsix]));
  phase("unpack_vsix", () => run("uv", ["run", "--no-sync", "python", "-I", "scripts/unpack_vsix.py", path.join(copy, vsix), path.join(work, "installed")], checkout));
} finally {
  phase("remove the temporary copy", () => fs.rmSync(work, { recursive: true, force: true, maxRetries: 5 }));
}
