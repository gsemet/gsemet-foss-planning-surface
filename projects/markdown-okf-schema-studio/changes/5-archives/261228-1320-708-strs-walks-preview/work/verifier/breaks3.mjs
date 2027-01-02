// Verifier C4 (delta pass): the walks whose code changed in the move. Same method as breaks.mjs, whose runner is reused.
// Run from the worktree root: node <this file> <output log>
import * as fs from "node:fs";
import * as path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const walk = (id) => `file: "out/test/walks/preview.test.js", pattern: "^walk PREVIEW-${id}:"`;
const q = JSON.stringify;
const list = [
  ["005 S1", "src/page/modules/widthMode.ts", "pick(context.initialViewPreferences?.widthMode) ??", ""],
  ["008 S1", "src/session/features/viewState.ts", "manager.choices.setPreviewThemeMode(message.previewThemeMode);", ""],
  ["009 S1", "src/page/modules/viewControls.ts", "value: zoom,", "value: 100,"],
  ["010 S1", "src/page/modules/toolbarCollapse.ts", "if (!window || !rows || !collapsed || hintActive) return;", "if (!window || !rows || collapsed || hintActive) return;"],
  ["012 S1", "src/page/modules/findBar.ts", "const replaceEverything = (): void => runReplace(matches, 0);", "const replaceEverything = (): void => runReplace(matches.slice(0, 1), 0);"],
  ["013 S2", "src/page/pageSettings.ts", "return readPreviewBootSettings(context).stickyHeadingDepth;", "return 3;"],
];
const items = list.map(([id, src, from, to]) => `{ id: ${q(id)}, src: ${q(src)}, from: ${q(from)}, to: ${q(to)}, ${walk(id)} },`);
const source = fs.readFileSync(path.join(here, "breaks.mjs"), "utf8").replaceAll("\r\n", "\n");
const start = source.indexOf("const breaks = [");
const end = source.indexOf("\n];\n", start);
const extra = source.slice(start, end).split("\n").filter((line) => /id: "(003 S1|005 S2)"/.test(line));
const made = `${source.slice(0, start)}const breaks = [\n${[...extra, ...items].join("\n")}${source.slice(end)}`;
const target = path.join(here, "breaks3.generated.mjs");
fs.writeFileSync(target, made);
await import(pathToFileURL(target).href);
