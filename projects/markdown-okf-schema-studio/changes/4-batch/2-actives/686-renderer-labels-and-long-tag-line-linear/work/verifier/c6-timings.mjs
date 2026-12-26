// CR-686 C6: times the two changed functions alone, on the base build and on the head build.
// usage: node --import file:///<worktree>/scripts/register-myst-patches.mjs c6-timings.mjs <worktree>
import { createRequire } from "node:module";
import { cpus } from "node:os";
import { join, resolve } from "node:path";

const worktree = resolve(process.argv[2]);
const require = createRequire(join(worktree, "package.json"));
const load = (build, file) => require(join(worktree, "out", build === "src" ? "verify-head" : "verify-base", "out", "src", "core", "render", `${file}.js`));

const RUNS = 3;
function median(run) {
  const times = Array.from({ length: RUNS }, () => {
    const start = performance.now();
    run();
    return performance.now() - start;
  });
  return times.sort((a, b) => a - b)[Math.floor(RUNS / 2)];
}

const shown = (ms) => ms < 10 ? `${ms.toFixed(1)} ms` : `${Math.round(ms).toLocaleString("en-US")} ms`;

function row(input, functionOf, argumentsOf) {
  const [before, after] = ["base-src", "src"].map((build) => {
    const run = functionOf(build);
    return { time: median(() => run(...argumentsOf)), result: JSON.stringify(run(...argumentsOf)) ?? "undefined" };
  });
  if (before.result !== after.result) throw new Error(`different result: ${input}`);
  console.log(`| ${input} | ${shown(before.time)} | ${shown(after.time)} |`);
}

console.log(`Node ${process.version}, ${process.platform}, ${cpus()[0].model.trim()}; median of ${RUNS} runs of the function alone\n`);
console.log("| Input | Before | After |\n| --- | --- | --- |");

for (const count of [2000, 4000, 8000]) {
  const names = Array.from({ length: count }, (_, index) => `label-${index}`);
  const page = names.map((name) => `<p><span data-okf-anchor-id="${name}"></span>${"text ".repeat(100)}</p>\n`).join("");
  row(`\`resolveAnchorIds\`, ${count.toLocaleString("en-US")} labels (${(page.length / 1e6).toFixed(1)} MB of HTML)`,
    (build) => load(build, "mystInlineTransforms").resolveAnchorIds, [page, new Set(names)]);
}

for (const kilobytes of [50, 100, 200]) {
  // The long line in a document of 130 short lines: enough lines for the function to scan it.
  const line = "<a ".repeat(Math.round((kilobytes * 1024) / 3));
  const markdown = `${"Some words.\n\n".repeat(65)}${line}\n`;
  row(`\`splitIntoRenderChunks\`, one line of \`<a \` of ${kilobytes} KB`,
    (build) => load(build, "incrementalRender").splitIntoRenderChunks, [markdown, 1]);
}
