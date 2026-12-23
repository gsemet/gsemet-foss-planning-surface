// Time of ordinary documents, base and head, with no cache hit: every run reads a source of its own.
// Also the case the pull request names as still slow (overlapping blocks that each read an image target).
// Usage: node --import <register-myst-patches> ordinary.cjs <builds folder>
"use strict";
const path = require("node:path");
const { spawnSync } = require("node:child_process");

const DATE = "2026-12-03T13:00:00.000Z";
const S = (id) => `<!-- COMMENT:${id}:start -->`;
const E = (id) => `<!-- COMMENT:${id}:end -->`;
const comment = (n) => `<comment id="c_${n}" name="Ada" date="${DATE}">\nWhy is this so? See &lt;b&gt; and &amp;.\n\nSecond paragraph of the message ${n}.\n</comment>`;

function ordinary(sections) {
  const parts = ["---", "title: ordinary", "---", ""];
  for (let i = 1; i <= sections; i += 1) {
    parts.push(`## Section ${i}`, "", `Some ${S(`t_${i}`)}ordinary text${E(`t_${i}`)} with **bold**, a [link](a.md) and \`code\`.   `, "",
      "| a | b |", "| --- | --- |", `| ${i} | two words |`, "", "```js", `const value${i} = ${i};`, "```", "", "- one", "- two", "", "",
      `<!-- COMMENT:t_${i}:thread`, comment(1), comment(2), "-->", "",
      "<!-- THREAD", "Ada (2026-10-16 10:47):", "  An inline thread line.  ", "", "Bob (2026-10-16 10:52):", "  Agreed.", "-->", "");
  }
  parts.push('<svg xmlns="http://www.w3.org/2000/svg" width="40" height="40"><rect width="4" height="4" style="fill: red !important; stroke: blue"/></svg>', "");
  return parts.join("\n");
}

const imageTarget = `<target kind="image" image="1" src="a.png">\n${'<frame x="1" y="2" width="3" height="4"/>\n'.repeat(3_000)}</target>`;
const CASES = {
  "ordinary, 3 threads": () => ordinary(3),
  "ordinary, 30 threads": () => ordinary(30),
  "ordinary, 300 threads": () => ordinary(300),
  "ordinary, 3 threads, CRLF": () => ordinary(3).replace(/\n/g, "\r\n"),
  "1,000 openings over one 3,000-line image target": () => `${"<!-- COMMENT:t_1:thread\n".repeat(1_000)}${imageTarget}\n-->\n`,
};

async function child(builds, build, name, runs) {
  const load = (module) => require(path.join(builds, build, "dist", "src", ...module.split("/")) + ".js");
  const { readThreadSource } = load("core/comments/inFileSource");
  const { renderPreviewDocument } = load("core/render/documentPipeline");
  const files = load("node-services/nodeFileSystem").createNodeFileSystem();
  const root = path.join(builds, "docroot");
  const base = CASES[name]();
  const times = { read: [], render: [] };
  const clock = async (list, run) => { const started = performance.now(); await run(); list.push(performance.now() - started); };
  for (let run = -2; run < runs; run += 1) {
    const unique = (kind) => `${base}\n\nRun ${kind} ${run}.\n`;
    const read = [];
    const render = [];
    await clock(read, () => readThreadSource(unique("read")));
    const source = unique("render");
    await clock(render, () => renderPreviewDocument({
      document: { uri: { scheme: "file", fsPath: path.join(root, "doc.md") }, languageId: "markdown", getText: () => source },
      workspaceRoot: root, requestId: run + 3, documentIdentity: "file:///doc.md", revision: run + 3, isWorkspaceTrusted: () => true, files,
    }));
    if (run >= 0) { times.read.push(read[0]); times.render.push(render[0]); }
  }
  const median = (list) => [...list].sort((a, b) => a - b)[Math.floor(list.length / 2)];
  process.stdout.write(JSON.stringify({ chars: base.length, read: median(times.read), render: median(times.render) }));
}

function parent(builds) {
  console.log("case | chars | runs | readThreadSource base/head ms | renderPreviewDocument base/head ms (medians, 3 processes each, alternated)");
  for (const name of Object.keys(CASES)) {
    const runs = name.startsWith("1,000") ? 3 : name.includes("300") ? 7 : 25;
    const results = { base: [], head: [] };
    for (let round = 0; round < 3; round += 1) {
      for (const build of round % 2 ? ["head", "base"] : ["base", "head"]) {
        const out = spawnSync(process.execPath, [...process.execArgv, __filename, builds, build, name, String(runs)], { encoding: "utf8", timeout: 240_000 });
        if (out.status !== 0) { console.log(name, build, "failed", out.status, String(out.stderr).slice(0, 300)); return; }
        results[build].push(JSON.parse(out.stdout));
      }
    }
    const middle = (build, key) => results[build].map((one) => one[key]).sort((a, b) => a - b)[1].toFixed(1);
    console.log(`${name} | ${results.head[0].chars} | ${runs} | ${middle("base", "read")} / ${middle("head", "read")} | ${middle("base", "render")} / ${middle("head", "render")}`);
  }
}

const [builds, build, name, runs] = process.argv.slice(2);
if (build) child(path.resolve(builds), build, name, Number(runs));
else parent(path.resolve(builds));
