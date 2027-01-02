// Verifier probe: reads the lists a real `just audit` wrote (C5) and injects a stray file per target (C6).
// Usage: node probe.mjs <worktree>
import * as fs from "node:fs";
import { createRequire } from "node:module";
import * as path from "node:path";
import { pathToFileURL } from "node:url";

const root = path.resolve(process.argv[2]);
const load = (file) => import(pathToFileURL(path.join(root, file)).href);
const audit = await load("scripts/audit-shipped.mjs");
const semver = createRequire(path.join(root, "package.json"))("semver");
const records = JSON.parse(fs.readFileSync(path.join(root, "scripts/audit-exceptions.json"), "utf8"));

console.log("== C5: the lists of the real builds");
for (const { id } of audit.TARGETS) {
  const list = JSON.parse(fs.readFileSync(path.join(root, `out/reports/shipped/${id}.json`), "utf8"));
  const keys = list.packages.map((p) => `${p.name}@${p.version}`);
  const picked = keys.filter((k) => /^(@excalidraw\/excalidraw|nanoid|lodash-es|minimatch|katex|devlop|js-yaml)@/u.test(k));
  const recorded = records.map((r) => `${r.package}@${r.version}`).filter((k) => keys.includes(k));
  const nanoid3 = list.packages.filter((p) => p.name === "nanoid" && semver.major(p.version) === 3);
  console.log(`${id}: ${keys.length} packages, ${list.files.length} JavaScript files; ${picked.join(", ")}`);
  console.log(`  nanoid 3.x all >= 3.3.18: ${nanoid3.length > 0 && nanoid3.every((p) => semver.gte(p.version, "3.3.18"))}; recorded versions listed: ${recorded.length ? recorded.join(", ") : "none"}`);
}

console.log("== C6: a stray JavaScript file added to the real output of each target");
for (const target of audit.TARGETS) {
  for (const folder of target.folders) {
    const stray = `${folder}/zz-verifier-stray.mjs`;
    fs.writeFileSync(path.join(root, stray), "export {};\n");
    try {
      audit.readShippedList(root, target);
      console.log(`${target.id} ${stray}: NOT REFUSED`);
    } catch (error) {
      console.log(`${target.id}: ${error.message}`);
    } finally {
      fs.rmSync(path.join(root, stray));
    }
  }
  console.log(`${target.id} without the stray: ${audit.readShippedList(root, target).packages.length} packages, accepted`);
}
