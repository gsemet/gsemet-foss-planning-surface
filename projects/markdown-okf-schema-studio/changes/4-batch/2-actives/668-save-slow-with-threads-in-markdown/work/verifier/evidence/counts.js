"use strict";
// Verifier probe: whole-document scans and comment listings per read / per repair, 2 against 40 threads.
// usage (from a worktree): node --import ./scripts/register-myst-patches.mjs counts.js <root>
const path = require("node:path");
const root = path.resolve(process.argv[2]);
const r = (p) => require(path.join(root, "out/src/core", p));
const F = r("comments/inFileFormat.js");
const threads = r("comments/inFileThreads.js");
const scans = r("mapping/rawCopyScan.js");
const counted = { scans: 0, listings: 0 };
for (const [module, name, key] of [[scans, "scanSource", "scans"], [threads, "findThreadComments", "listings"]]) {
  const original = module[name];
  Object.defineProperty(module, name, { configurable: true, enumerable: true, writable: true, value: (...args) => { counted[key] += 1; return original(...args); } });
}
const { readThreadSource } = r("comments/inFileSource.js");
const { planMarkerRepair } = r("comments/inFileRepair.js");
const S = (id) => F.markerText(id, "start");
const E = (id) => F.markerText(id, "end");
const block = (id) => F.serializeThreadBlock(id, false, [{ id: `c_${id}`, author: "Ada", createdAt: "2026-12-03T13:00:00.000Z", body: "why?" }], "\n");
const PLACES = {
  inLine: (id, i) => `Paragraph ${i} holds ${S(id)}some${E(id)} words.`,
  heading: (id, i) => `## A ${S(id)}heading${E(id)} ${i}`,
  headingStart: (id, i) => `## ${S(id)}Heading${E(id)} ${i}`,
  listItem: (id, i) => `- ${S(id)}item${E(id)} ${i}`,
  cell: (id, i) => `| N | V |\n| --- | --- |\n| ${S(id)}cell${E(id)} | ${i} |`,
  footnoteStart: (id, i) => `Note.[^${i}]\n\n[^${i}]: ${S(id)}footnote${E(id)} body.`,
  taskBox: (id, i) => `- [ ] ${S(id)}task${E(id)} ${i}`,
  titled: (id, i) => `:::{admonition} A ${S(id)}titled${E(id)} ${i}\nBody.\n:::`,
  whole: (id, i) => `${S(id)}\n\nWhole paragraph ${i}.\n\n${E(id)}`,
  code: (id, i) => `${S(id)}\n\n\`\`\`ts\nconst a = ${i};\n\`\`\`\n\n${E(id)}`,
};
let serial = 0;
const doc = (place, n) => {
  serial += 1;
  const ids = Array.from({ length: n }, (_, i) => `t_${serial}_${i}`);
  return `# D${serial}\n\n${ids.map((id, i) => PLACES[place](id, i)).join("\n\n")}\n\n${ids.map(block).join("\n\n")}\n`;
};
const measure = async (run) => { counted.scans = 0; counted.listings = 0; await run(); return `${counted.scans} scans/${counted.listings} listings`; };
(async () => {
  for (const place of Object.keys(PLACES)) {
    const read = [];
    const repair = [];
    for (const n of [2, 40]) {
      const source = doc(place, n);
      read.push(await measure(() => readThreadSource(source)));
      let edits;
      repair.push(`${await measure(async () => { edits = await planMarkerRepair(source); })}, ${edits.length} edits`);
    }
    console.log(`${place.padEnd(14)} read 2: ${read[0]} | read 40: ${read[1]}\n${"".padEnd(14)} repair 2: ${repair[0]} | repair 40: ${repair[1]}`);
  }
})();
