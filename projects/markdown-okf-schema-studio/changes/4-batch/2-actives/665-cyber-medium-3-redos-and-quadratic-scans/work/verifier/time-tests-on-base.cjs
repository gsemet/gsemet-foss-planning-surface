// The input and the measured call of each new time test, run on a compiled build (base or head).
// The parent gives every (build, case) its own process and stops it after CEILING ms.
// Usage: node --import <register-myst-patches> time-tests-on-base.cjs <builds folder>
"use strict";
const path = require("node:path");
const { spawnSync } = require("node:child_process");

const CEILING = 100_000;
const DATE = "2026-12-03T13:00:00.000Z";
const element = (attributes, body = "x") => `<comment ${attributes}>\n${body}\n</comment>`;
const attributes = (id = "c_1", name = "Ada", date = DATE) => `id="${id}" name="${name}" date="${date}"`;
const block = (inner, header = "<!-- COMMENT:t_1:thread") => `${header}\n${inner}\n-->`;
const HEAD = "THREAD\nAda (2026-10-16 10:47):\n";
const spaces = () => " ".repeat(200_000);

function cases(load) {
  const sanitizer = () => load("core/security/svgSanitizer");
  const inline = () => load("core/comments/inlineThread");
  const threads = () => load("core/comments/inFileThreads");
  const readAll = (source) => {
    const { readThreads, findThreadComments } = threads();
    return readThreads(source, findThreadComments(source).map((c) => ({ ...c, topLevel: true })));
  };
  // Each entry: [name, limit in ms, prepare -> measured call returning a short summary]
  return [
    ["DIAG-024 style value, 200,000 spaces", 2_000, () => {
      const m = sanitizer();
      const source = `<svg><rect style="fill: a${spaces()}b"/></svg>`;
      return () => m.sanitizeSvg(source, "p1-").removed.join();
    }],
    ["REVIEW-029 message line, 200,000 spaces", 3_000, () => {
      const m = inline();
      const source = `${HEAD}  a${spaces()}b`;
      return () => m.parseThreadBody(source)[0].text.length;
    }],
    ["REVIEW-029 200,000 blank lines", 3_000, () => {
      const m = inline();
      const source = `${HEAD}  a\n${"\n".repeat(200_000)}  b`;
      return () => m.parseThreadBody(source)[0].text.length;
    }],
    ["REVIEW-031 last line, 200,000 spaces, reply", 3_000, () => {
      const m = inline();
      const lines = ["<!-- THREAD", "Ada (2026-10-16 10:47):", `  a${spaces()}b -->`];
      return () => m.threadReplyEdit(lines, "Bob", "2026-10-17 08:00", "x").lines.length;
    }],
    ["REVIEW-045 60,000 openings, one -->", 3_000, () => {
      threads();
      const source = `${"<!-- COMMENT:t_1:thread\n".repeat(60_000)}-->`;
      return () => readAll(source).length;
    }],
    ["REVIEW-045 40,000 openings, readThreadSource twice", 10_000, () => {
      const m = load("core/comments/inFileSource");
      const source = `${"<!--COMMENT:a:thread\n".repeat(40_000)}-->\n`;
      return async () => {
        const a = await m.readThreadSource(source);
        const b = await m.readThreadSource(source);
        return `${a.seen.length}/${a.threads.length} ${b.seen.length}/${b.threads.length}`;
      };
    }],
    ["REVIEW-045 6,000 <target> openings", 2_000, () => {
      threads();
      const source = `${"<!-- COMMENT:t_1:thread\n<target>\n".repeat(6_000)}-->`;
      return () => readAll(source).length;
    }],
    ["REVIEW-045 4,000 <comment> openings", 2_000, () => {
      threads();
      const source = `${`<!-- COMMENT:t_1:thread\n<comment ${attributes()}>\n`.repeat(4_000)}-->`;
      return () => readAll(source).length;
    }],
    ["REVIEW-045 200,000 <target> lines in one block", 3_000, () => {
      threads();
      const source = block(Array(200_000).fill("<target>").join("\n"));
      return () => readAll(source).length;
    }],
    ["REVIEW-045 block line, 200,000 spaces", 3_000, () => {
      threads();
      const source = block(`a${spaces()}b`);
      return () => readAll(source).length;
    }],
    ["REVIEW-045 typed message, 200,000 spaces", 3_000, () => {
      const m = load("core/comments/inFileFormat");
      const source = block(element(attributes("c_new"), `<b>${spaces()}c`));
      return () => m.sealThreadDrafts(source, new Map([["c_new", "t_1"]])).length;
    }],
    ["EDIT-049 30,000 openings, shownBlankLines", 2_000, () => {
      const m = load("core/mapping/blankRuns");
      const source = `${"<!-- COMMENT:t_1:thread\n".repeat(30_000)}\n\n-->\n\n\n\nend\n`;
      return () => m.shownBlankLines(source).length;
    }],
  ];
}

const loader = (builds, build) => (name) => require(path.join(builds, build, "dist", "src", ...name.split("/")) + ".js");

async function child(builds, build, index) {
  const [, , prepare] = cases(loader(builds, build))[index];
  const run = prepare();
  const started = performance.now();
  const summary = await run();
  process.stdout.write(JSON.stringify({ ms: Math.round(performance.now() - started), summary: String(summary) }));
}

function parent(builds) {
  const rows = cases(loader(builds, "head"));
  console.log("test | limit ms | base ms | base/limit | head ms | same result");
  rows.forEach(([name, limit], index) => {
    const results = ["base", "head"].map((build) => {
      const out = spawnSync(process.execPath, [...process.execArgv, __filename, builds, build, String(index)], {
        encoding: "utf8", timeout: CEILING, maxBuffer: 1 << 20,
      });
      if (out.status === 0) return JSON.parse(out.stdout);
      const oom = /heap out of memory|Allocation failed/i.test(out.stderr ?? "");
      return { failed: oom ? "heap out of memory" : out.error?.code === "ETIMEDOUT" ? `stopped at ${CEILING}` : `exit ${out.status} ${String(out.stderr).slice(0, 200)}` };
    });
    const [base, head] = results;
    const baseMs = base.failed ?? base.ms;
    const ratio = base.failed ? (base.failed.startsWith("stopped") ? `>${(CEILING / limit).toFixed(0)}` : "-") : (base.ms / limit).toFixed(1);
    const same = base.failed ? "base gave none" : base.summary === head.summary ? "true" : `FALSE ${base.summary} / ${head.summary}`;
    console.log(`${name} | ${limit} | ${baseMs} | ${ratio} | ${head.failed ?? head.ms} | ${same}`);
  });
}

const [builds, build, index] = process.argv.slice(2);
if (build) child(path.resolve(builds), build, Number(index));
else parent(path.resolve(builds));
