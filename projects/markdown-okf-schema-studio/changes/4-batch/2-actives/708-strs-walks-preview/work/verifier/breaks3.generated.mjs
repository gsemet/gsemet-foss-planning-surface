// Verifier C4: applies one temporary break in the worktree, rebuilds, runs one test, restores the file.
// Run from the worktree root: node <this file> <output log>
import { spawnSync } from "node:child_process";
import * as fs from "node:fs";

const log = process.argv[2];
const walk = (id) => ({ file: "out/test/walks/preview.test.js", pattern: `^walk PREVIEW-${id}:` });
const breaks = [
  { id: "003 S1", src: "src/session/features/rendering.ts", from: "if (preview.stage?.activeDocumentIdentity === preview.documentUri) {", to: "if (preview.stage?.activeDocumentIdentity === \"\") {", ...walk("003 S1") },
  { id: "005 S2", src: "src/core/preview/previewStyles.ts", from: "const width = normalizePreviewContentWidth(maxContentWidth);", to: "const width = maxContentWidth === 0 ? 0 : 960;", ...walk("005 S2") },
{ id: "005 S1", src: "src/page/modules/widthMode.ts", from: "pick(context.initialViewPreferences?.widthMode) ??", to: "", file: "out/test/walks/preview.test.js", pattern: "^walk PREVIEW-005 S1:" },
{ id: "008 S1", src: "src/session/features/viewState.ts", from: "manager.choices.setPreviewThemeMode(message.previewThemeMode);", to: "", file: "out/test/walks/preview.test.js", pattern: "^walk PREVIEW-008 S1:" },
{ id: "009 S1", src: "src/page/modules/viewControls.ts", from: "value: zoom,", to: "value: 100,", file: "out/test/walks/preview.test.js", pattern: "^walk PREVIEW-009 S1:" },
{ id: "010 S1", src: "src/page/modules/toolbarCollapse.ts", from: "if (!window || !rows || !collapsed || hintActive) return;", to: "if (!window || !rows || collapsed || hintActive) return;", file: "out/test/walks/preview.test.js", pattern: "^walk PREVIEW-010 S1:" },
{ id: "012 S1", src: "src/page/modules/findBar.ts", from: "const replaceEverything = (): void => runReplace(matches, 0);", to: "const replaceEverything = (): void => runReplace(matches.slice(0, 1), 0);", file: "out/test/walks/preview.test.js", pattern: "^walk PREVIEW-012 S1:" },
{ id: "013 S2", src: "src/page/pageSettings.ts", from: "return readPreviewBootSettings(context).stickyHeadingDepth;", to: "return 3;", file: "out/test/walks/preview.test.js", pattern: "^walk PREVIEW-013 S2:" },
];

const run = (command, args, env) => spawnSync(command, args, { encoding: "utf8", shell: command === "npm", env: { ...process.env, ...env }, maxBuffer: 64 * 1024 * 1024 });
const build = () => {
  for (const script of ["compile", "bundle", "bundle:web-host"]) {
    const answer = run("npm", ["run", script]);
    if (answer.status !== 0) return `build ${script} failed: ${answer.stdout.slice(-2000)}${answer.stderr.slice(-2000)}`;
  }
  return undefined;
};
const out = [];
const say = (text) => { out.push(text); console.log(text); fs.writeFileSync(log, out.join("\n") + "\n"); };

const only = process.argv.slice(3);
for (const item of breaks.filter((entry) => only.length === 0 || only.includes(entry.id))) {
  const original = fs.readFileSync(item.src, "utf8");
  const eol = original.includes("\r\n") ? "\r\n" : "\n";
  const from = item.from.replaceAll("\n", eol);
  const count = original.split(from).length - 1;
  if (count !== 1) { say(`== ${item.id}: NOT APPLIED, ${count} matches in ${item.src}`); continue; }
  try {
    fs.writeFileSync(item.src, original.replace(from, () => item.to));
    say(`== ${item.id}: broke ${item.src}`);
    const failed = build();
    if (failed) { say(failed); continue; }
    const args = ["--import", "./scripts/register-myst-patches.mjs", "--test", "--test-reporter=spec"];
    if (item.pattern) args.push(`--test-name-pattern=${item.pattern}`);
    args.push(item.file);
    const answer = run(process.execPath, args, { STUDIO_REQUIRE_CHROMIUM: "1" });
    say(`exit ${answer.status}`);
    const lines = `${answer.stdout}${answer.stderr}`.split("\n");
    say(lines.filter((line) => /(✖|ℹ (tests|pass|fail|skipped)|Timed out|Error|expected|actual|!==|scrolls|aligned)/.test(line)).slice(0, 24).join("\n"));
  } finally {
    fs.writeFileSync(item.src, original);
  }
}
const rebuilt = build();
say(rebuilt ?? "restored and rebuilt");
say(`git status after: ${JSON.stringify(run("git", ["status", "--porcelain"]).stdout)}`);
