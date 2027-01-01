// usage: node draw-each.mjs <bundle built by draw.mjs> -- draws each chart of draw.mjs alone, one process each
import { spawnSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";

const bundle = path.resolve(process.argv[2]);
const source = fs.readFileSync(new URL("./draw.mjs", import.meta.url), "utf8");
const block = source.slice(source.indexOf("const values ="), source.indexOf("const outputs ="));
const CHARTS = new Function(`${block}; return CHARTS;`)();
const DRAW = source.slice(source.indexOf("const DRAW = `") + 14, source.indexOf("`;\nfor (const [label"));
for (const [name, [kind, spec]] of Object.entries(CHARTS)) {
  const r = spawnSync(process.execPath, ["-e", DRAW, bundle, kind, JSON.stringify(spec)], { encoding: "utf8", maxBuffer: 1 << 25 });
  const error = /(?:ERROR |^)((?:Type)?Error: .*)$/mu.exec(r.stderr)?.[1] ?? "";
  const marks = (r.stdout.match(/role="graphics-symbol"/gu) ?? []).length;
  console.log(name, "exit", r.status, "svg chars", r.stdout.length, "graphics-symbol", marks, error);
}
