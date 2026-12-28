// Verifier C4: applies one temporary break in the worktree, rebuilds, runs one test, restores the file.
// Run from the worktree root: node <this file> <output log>
import { spawnSync } from "node:child_process";
import * as fs from "node:fs";

const log = process.argv[2];
const walk = (id) => ({ file: "out/test/walks/preview.test.js", pattern: `^walk PREVIEW-${id}:` });
const breaks = [
  { id: "003 S1", src: "src/session/features/rendering.ts", from: "if (preview.stage?.activeDocumentIdentity === preview.documentUri) {", to: "if (preview.stage?.activeDocumentIdentity === \"\") {", ...walk("003 S1") },
  { id: "005 S2", src: "src/core/preview/previewStyles.ts", from: "const width = normalizePreviewContentWidth(maxContentWidth);", to: "const width = maxContentWidth === 0 ? 0 : 960;", ...walk("005 S2") },
  { id: "007 S2", src: "src/core/preview/previewStyles.ts", from: "transition-duration: 0s !important;", to: "transition-duration: 1s !important;", ...walk("007 S2") },
  { id: "011 S1", src: "src/page/modules/headingFold.ts", from: "const apply = (change?: ContentChange): void => {", to: "const apply = (change?: ContentChange): void => { if (change) { keys.clear(); change = undefined as ContentChange | undefined; }", ...walk("011 S1") },
  { id: "015 S1", src: "src/session/features/history.ts", from: "history.depart(this.currentPlace(preview));\n    history.push(target);", to: "history.push(target);", ...walk("015 S1") },
  { id: "017 S2", src: "src/page/features/scrollCore.ts", from: "nearest?.setAttribute?.(\"data-sphinx-preview-current\", \"true\");", to: "", ...walk("017 S2") },
  { id: "018 S1", src: "src/core/export/exportContent.ts", from: "if (hasAttr(element, \"data-okf-folded\")) removeAttr(element, \"hidden\");", to: "void element;", ...walk("018 S1") },
  { id: "fix: export dialog closed preview", src: "src/session/features/hostRequests.ts", from: "if (preview.disposed) return;\n    fireAndForget", to: "fireAndForget", file: "out/test/session/htmlExport.test.js" },
  { id: "fix: link scrolls to top", src: "src/page/modules/linkNavigation.ts", from: "if (event.type !== \"keydown\") event.stopPropagation?.();", to: "", file: "out/test/page/modules/linkNavigation.test.js" },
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
