// Does the test's environment filter lose the npm cache of a GitHub Windows runner?
// The runner image sets the Machine variable npm_config_prefix=C:\npm\prefix and writes the cache with
// `npm config set cache C:\npm\cache --global`, so into <prefix>/etc/npmrc. This probe builds the same
// layout in a temporary folder and asks npm for its cache with and without the filter of
// test/security/installAndPackage.test.ts. Usage: node probe-npm-cache.mjs
import { spawnSync } from "node:child_process";
import * as fs from "node:fs";
import * as os from "node:os";
import * as path from "node:path";

const work = fs.mkdtempSync(path.join(os.tmpdir(), "probe-npm-cache-"));
const prefix = path.join(work, "prefix");
const cache = path.join(work, "runner-cache");
fs.mkdirSync(path.join(prefix, "etc"), { recursive: true });
fs.writeFileSync(path.join(prefix, "etc", "npmrc"), `cache=${cache}\n`);

const cli = path.join(path.dirname(process.execPath), "node_modules", "npm", "bin", "npm-cli.js");
const get = (env, key) => spawnSync(process.execPath, [cli, "config", "get", key], { cwd: work, env, encoding: "utf8" }).stdout.trim();

const clean = Object.fromEntries(Object.entries(process.env).filter(([name]) => !/^npm_/iu.test(name)));
const runner = { ...clean, npm_config_prefix: prefix };
// The same expression as maintainerEnvironment().
const filtered = Object.fromEntries(Object.entries(runner).filter(([name]) => !/^(?:npm_|init_cwd$|node_test_context$)/iu.test(name)));

console.log("runner environment : cache =", get(runner, "cache"));
console.log("after the filter   : cache =", get(filtered, "cache"));
// The test runs below `npm run test:security`: what that npm hands its scripts, then the filter that
// keeps npm_config_cache.
fs.writeFileSync(path.join(work, "package.json"), JSON.stringify({ scripts: { show: "node show.mjs" } }));
fs.writeFileSync(path.join(work, "show.mjs"), "console.log(process.env.npm_config_cache)\n");
const handed = spawnSync(process.execPath, [cli, "run", "--silent", "show"], { cwd: work, env: runner, encoding: "utf8" }).stdout.trim();
console.log("npm run hands down : npm_config_cache =", handed);
const kept = Object.fromEntries(Object.entries({ ...runner, npm_config_cache: handed })
  .filter(([name]) => !/^(?:npm_(?!config_cache$)|init_cwd$|node_test_context$)/iu.test(name)));
console.log("filter keeping it  : cache =", get(kept, "cache"));
fs.rmSync(work, { recursive: true, force: true });
