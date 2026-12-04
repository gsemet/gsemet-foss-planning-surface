// Round 5: the comment and Copy as Markdown of the same selections in e315377 and in the worktree.
// Run from the worktree root: node --import ./scripts/register-myst-patches.mjs <this> [shards [sets]]
// Each difference is judged by the highlighted text of the rendered result.
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { spawn, execFileSync } = require("node:child_process");
const lib = require("./r5-lib.cjs");
const judge = require("./r5-judge.cjs");
const root = process.cwd();
const OUT = path.join(__dirname, "..", "scratch", "r5-compare");

function sources() {
  const sweep = require("./r5-sweep.cjs");
  const { make } = require("../scratch/insp4/gen.cjs");
  const found = [];
  const add = (set, source, limit) => found.push({ set, source, limit });
  for (const [, source] of sweep.round4()) add("r4", source, 6);
  for (const [, source] of sweep.deepQuotes()) add("deep", source, 6);
  delete process.env.BOTH;
  sweep.generated().forEach(([, source], n) => { if (n % 5 === 0) add("backslash", source, 5); });
  process.env.BOTH = "1";
  sweep.generated().forEach(([, source], n) => { if (n % 2 === 0) add("backslash-both", source, 5); });
  delete process.env.BOTH;
  for (let seed = 1; seed <= 6000; seed += 1) add("random", make(seed), 8);
  for (const kind of ["fn", "dl"]) for (let seed = 10001; seed <= 12000; seed += 1) add(`random-${kind}`, make(seed, kind), 8);
  for (const file of execFileSync("git", ["ls-files", "-z", "*.md"], { cwd: root, encoding: "utf8" }).split("\0").filter(Boolean)) {
    const source = fs.readFileSync(path.join(root, file), "utf8").replace(/^\uFEFF/u, "");
    add("corpus", source, source.length > 15000 ? 6 : 25);
  }
  for (const name of fs.readdirSync(__dirname).filter((f) => /^r[45]-cases\d*\.cjs$/u.test(f)).sort()) {
    for (const [, source] of require(path.join(__dirname, name))) add("cases", source, 40);
  }
  for (const [, source] of require("./r5-forms.cjs")) add("forms", source, 60);
  return found;
}

/** Up to `limit` selections of a page of `count` words: single words, pairs and longer runs. */
function selections(count, limit) {
  const all = [];
  for (let i = 0; i < count; i += 1) all.push([i, i]);
  for (let i = 0; i + 1 < count; i += 1) all.push([i, i + 1]);
  for (let i = 0; i + 4 < count; i += 3) all.push([i, i + 4]);
  if (all.length <= limit) return all;
  return Array.from({ length: limit }, (_, k) => all[Math.floor((k * all.length) / limit + (all.length / limit) / 2)]);
}

const strip = (text) => String(text).replace(/\s+|↩︎?/gu, "");

/** The non-whitespace characters of the source before each marker of a written result. */
function range(written) {
  const text = written.replace("[T]", "");
  const count = (part) => strip(part.split("{S}").join("").split("{E}").join("")).replace(/>/gu, "").length;
  return { s: count(text.slice(0, text.indexOf("{S}"))), e: count(text.slice(0, text.indexOf("{E}"))) };
}

/** Whether every character of `part` is found in `whole`, in order. */
function within(part, whole) {
  let at = 0;
  for (const char of strip(whole)) if (char === strip(part)[at]) at += 1;
  return at === strip(part).length;
}

/** The text between the two marker elements of the rendered result. */
async function highlight(source, written) {
  const { renderMyst } = require(path.join(root, "out/src/core/render/mystRenderer.js"));
  const { parseHtml } = require(path.join(root, "out/test/core/render/dom.js"));
  const full = written.split("{S}").join(lib.SM).split("{E}").join(lib.EM);
  const html = (await renderMyst(full.replace("[T]", ""))).html;
  let inside = false;
  let reversed = false;
  let started = false;
  let text = "";
  const visit = (node) => {
    const names = (node.attrs ?? []).map((a) => a.name);
    if (names.includes("data-okf-comment-start")) inside = started = true;
    if (names.includes("data-okf-comment-end")) {
      if (!started) reversed = true;
      inside = false;
    }
    if (node.nodeName === "#text" && inside) text += node.value;
    for (const child of node.childNodes ?? []) visit(child);
  };
  visit(parseHtml(html));
  // As the page does: an end element before its start element highlights nothing, a badge only.
  return reversed ? "" : strip(text);
}

async function shard(index, count) {
  const wantedSets = new RegExp(`^(?:${process.env.R5_SETS || ".*"})$`, "u");
  const list = sources().filter((s) => wantedSets.test(s.set));
  const stats = {};
  const lines = [];
  const bump = (key) => { stats[key] = (stats[key] ?? 0) + 1; };
  for (let n = index; n < list.length; n += count) {
    const { set, source, limit } = list[n];
    let page;
    try { page = await lib.T.head.frames.renderPage(source); } catch { bump(`${set} unrendered`); continue; }
    const words = lib.words(page);
    bump(`${set} sources`);
    for (const [i, j] of selections(words.length, limit)) {
      let edge;
      try { edge = lib.edges(page, words, i, j); } catch { bump(`${set} no edge`); continue; }
      if (!edge.start.frames.length || !edge.end.frames.length) continue;
      bump(`${set} selections`);
      const wanted = strip(words.slice(i, j + 1).map((w) => w.w).join(""));
      const record = { set, source, words: [words[i].w, words[j].w], i, j };
      const before = await lib.comment("e315", source, edge);
      const after = await lib.comment("head", source, edge);
      if (before !== after) {
        let kind;
        if (after === "REFUSED" || after.startsWith("ERROR")) kind = "LOST";
        else if (before === "REFUSED") kind = (await judge.highlight(after)) === judge.wanted(words, i, j) ? "refused before, exact now" : "refused before, placed now";
        else {
          // As the page highlights, and counting every text between the markers: exact by either.
          const seen = judge.wanted(words, i, j);
          const old = await judge.highlight(before);
          const now = await judge.highlight(after);
          const exact = (seen !== "" && old === seen) || (await highlight(source, before)) === wanted;
          const [a, b] = [range(before), range(after)];
          if (exact) kind = "E315-EXACT-DIFFERS";
          else if (b.s >= a.s && b.e <= a.e) kind = now === seen ? "narrower, exact now" : "narrower";
          else kind = "OTHER";
          Object.assign(record, { old, now });
        }
        bump(`${set} comment: ${kind}`);
        lines.push({ ...record, op: "comment", kind, wanted, before, after });
      }
      const copyBefore = lib.copy("e315", source, edge);
      const copyAfter = lib.copy("head", source, edge);
      for (const k of [0, 1]) {
        if (copyBefore[k] === copyAfter[k]) continue;
        const old = strip(copyBefore[k]);
        const now = strip(copyAfter[k]);
        let kind;
        // The same characters with other blanks: e315377 returned the whole line, indentation included.
        if (old === wanted) kind = old === now ? "same characters, blanks differ" : "E315-EXACT-DIFFERS";
        else if (now === wanted) kind = "narrower, exact now";
        else if (within(String(copyAfter[k]), String(copyBefore[k]))) kind = "narrower";
        else kind = "OTHER";
        bump(`${set} copy: ${kind}`);
        lines.push({ ...record, op: `copy${k}`, kind, wanted, before: copyBefore[k], after: copyAfter[k] });
      }
    }
  }
  fs.writeFileSync(path.join(OUT, `shard-${index}.json`), JSON.stringify({ stats, lines }));
}

async function main(count) {
  if (process.argv[3]) process.env.R5_SETS = process.argv[3];
  fs.mkdirSync(OUT, { recursive: true });
  const started = Date.now();
  await Promise.all(Array.from({ length: count }, (_, index) => new Promise((resolve, reject) => {
    const child = spawn(process.execPath, ["--import", "./scripts/register-myst-patches.mjs", __filename, "--shard", String(index), String(count)], { cwd: root, stdio: ["ignore", "ignore", "inherit"] });
    child.on("exit", (code) => (code === 0 ? resolve() : reject(new Error(`shard ${index} exit ${code}`))));
  })));
  const stats = {};
  const lines = [];
  for (let index = 0; index < count; index += 1) {
    const part = JSON.parse(fs.readFileSync(path.join(OUT, `shard-${index}.json`), "utf8"));
    for (const [key, value] of Object.entries(part.stats)) stats[key] = (stats[key] ?? 0) + value;
    lines.push(...part.lines);
  }
  fs.writeFileSync(path.join(OUT, `differences-${(process.env.R5_SETS || "all").replace(/[^\w-]+/gu, "_")}.json`), JSON.stringify(lines, null, 1));
  for (const key of Object.keys(stats).sort()) console.log(key, stats[key]);
  console.log("seconds", Math.round((Date.now() - started) / 1000));
}

const at = process.argv.indexOf("--shard");
(at >= 0 ? shard(Number(process.argv[at + 1]), Number(process.argv[at + 2])) : main(Number(process.argv[2] ?? 12)))
  .catch((error) => { console.error(error); process.exit(1); });
