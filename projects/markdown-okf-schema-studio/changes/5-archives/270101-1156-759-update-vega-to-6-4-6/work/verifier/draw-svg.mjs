// usage: node draw-svg.mjs <bundle> <chart name> -- prints the marks of one chart of draw.mjs
import { spawnSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";

const bundle = path.resolve(process.argv[2]);
const source = fs.readFileSync(new URL("./draw.mjs", import.meta.url), "utf8");
const block = source.slice(source.indexOf("const values ="), source.indexOf("const outputs ="));
const CHARTS = new Function(`${block}; return CHARTS;`)();
const DRAW = source.slice(source.indexOf("const DRAW = `") + 14, source.indexOf("`;\nfor (const [label"));
const [kind, spec] = CHARTS[process.argv[3]];
const r = spawnSync(process.execPath, ["-e", DRAW, bundle, kind, JSON.stringify(spec)], { encoding: "utf8", maxBuffer: 1 << 25 });
for (const m of r.stdout.matchAll(/<(path|text)[^>]*(role="graphics-symbol"|>)[^>]*>([^<]*)/gu)) console.log(m[0].slice(0, 260));
