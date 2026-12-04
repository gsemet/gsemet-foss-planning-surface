// Round 6: the comment and Copy as Markdown of the same selections in the base f2fb635 and in the
// worktree; where the worktree is not exact, also against the committed head e315377.
// Run from the worktree root:
//   node --import ./scripts/register-myst-patches.mjs <this> [shards [sets [every]]]
// `sets` is a regex of set names, `every` takes one source in that many.
// Each difference is judged by what the page highlights between the two markers of the rendered result.
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { spawn, execFileSync } = require("node:child_process");
const L = require("./r6-lib.cjs");
const root = process.cwd();
const OUT = path.join(__dirname, "..", "scratch", "r6-compare");

function sources() {
  const found = [];
  const add = (set, source, limit) => found.push({ set, source, limit });
  for (const [tag, source] of require("./r6-named.cjs")) add(`named-${tag}`, source, 80);
  const dir = __dirname;
  for (const name of fs.readdirSync(dir).filter((f) => /^r[45]-cases\d*\.cjs$/u.test(f)).sort()) {
    for (const [, source] of require(path.join(dir, name))) add("cases", source, 30);
  }
  for (const [, source] of require("./r5-forms.cjs")) add("forms", source, 60);
  for (const file of execFileSync("git", ["ls-files", "-z", "*.md"], { cwd: root, encoding: "utf8" }).split("\0").filter(Boolean)) {
    const source = fs.readFileSync(path.join(root, file), "utf8").replace(/^\uFEFF/u, "");
    add("corpus", source, source.length > 15000 ? 6 : 20);
  }
  const sweep = require("./r6-sources.cjs");
  sweep.round4().forEach(([, source], n) => { if (n % 2 === 0) add("r4", source, 6); });
  sweep.deepQuotes().forEach(([, source], n) => { if (n % 2 === 0) add("deep", source, 6); });
  delete process.env.BOTH;
  sweep.generated().forEach(([, source], n) => { if (n % 12 === 0) add("backslash", source, 5); });
  process.env.BOTH = "1";
  sweep.generated().forEach(([, source], n) => { if (n % 4 === 0) add("backslash-both", source, 5); });
  delete process.env.BOTH;
  const { make } = require("../scratch/insp4/gen.cjs");
  for (let seed = 1; seed <= 3000; seed += 1) add("random", make(seed), 8);
  for (const kind of ["fn", "dl"]) for (let seed = 10001; seed <= 11200; seed += 1) add(`random-${kind}`, make(seed, kind), 8);
  process.env.SEED = "7";
  process.env.COUNT = "3000";
  for (const source of require("../scratch/insp5/gen.cjs")) add("insp5", source, 10);
  for (const source of neighbours()) add("neighbours", source, 14);
  return found;
}

/** A paragraph with every kind of line before or after it, in each container. */
function neighbours() {
  const lines = {
    none: [], math: ["$$", "x = 1", "$$"], code: ["```", "code", "```"], rule: ["***"], setext: ["---"], target: ["(tgt)="], pct: ["% note"],
    fndef: ["[^2]: other"], ref: ["[l]: https://e.org"], plus: ["+++"], div: ["<div>raw</div>"], html: ["<!-- c -->"], details: ["<details>", "<summary>s", "</details>"],
    table: ["| H |", "| - |", "| z |"], list: ["- item"], quote: ["> quoted"], head: ["# Head"], note: [":::{note}", "n", ":::"], image: ["![a](a.png)"],
    colon: [": other"], alert: ["> [!NOTE]", "> n"], indented: ["    deeper"], bsl: ["x\\"], literal: ["the path C:\\"],
  };
  const wraps = {
    top: (l) => `Intro.\n\n${l.join("\n")}\n\nAfter.\n`,
    start: (l) => `${l.join("\n")}\n`,
    quote: (l) => `${l.map((s) => (s ? `> ${s}` : ">")).join("\n")}\n`,
    note: (l) => `Intro.\n\n:::{note}\n${l.join("\n")}\n:::\n`,
    fn: (l) => `x[^1] y[^2]\n\n[^1]: First note.\n\n${l.map((s) => (s ? `    ${s}` : "")).join("\n")}\n\nAfter text.\n`,
    dl: (l) => `Term\n: First text.\n\n${l.map((s) => (s ? `    ${s}` : "")).join("\n")}\n\nAfter text.\n`,
    li: (l) => `- first item\n\n${l.map((s) => (s ? `  ${s}` : "")).join("\n")}\n`,
    body: (l) => `x[^1]\n\n[^1]: First note.\n\n    Second paragraph.\n\n${l.join("\n")}\n`,
  };
  const out = [];
  const paragraphs = [["alpha plain words here"], ["alpha `code` and $x$ here"], ["alpha ![i](a.png) words C:\\"]];
  for (const wrap of Object.values(wraps)) for (const para of paragraphs) for (const [name, other] of Object.entries(lines)) {
    for (const blank of [[], [""]]) {
      out.push(wrap([...other, ...(other.length ? blank : []), ...para]));
      if (name !== "none") out.push(wrap([...para, ...blank, ...other]));
    }
  }
  return [...new Set(out)];
}

const BLOCKS = new Set(["p", "li", "h1", "h2", "h3", "h4", "h5", "h6", "td", "th", "dt", "dd", "pre", "aside", "summary"]);
const blockOf = (node) => {
  for (let at = node.parentNode; at; at = at.parentNode) if (BLOCKS.has(at.nodeName)) return at;
  return node.parentNode;
};
const special = (word) => {
  for (let at = word.node.parentNode; at; at = at.parentNode) {
    if (at.nodeName === "code" || at.nodeName === "math" || (at.attrs ?? []).some((a) => a.name === "class" && /katex|math/u.test(a.value))) return true;
  }
  return word.w.endsWith("\\");
};

/** `limit` items of `all`, spread over it. */
const spread = (all, limit) => (all.length <= limit ? all
  : Array.from({ length: limit }, (_, k) => all[Math.floor(((k + 0.5) * all.length) / limit)]));

/**
 * Selections as [i, j, a, b] (words i to j; a and b are character offsets in the first and last word):
 * words, pairs and runs; whole blocks and across two blocks; ends on code, math, a backslash or next
 * to an image; and inside a word.
 */
function selections(words, limit) {
  const count = words.length;
  const plain = [];
  for (let i = 0; i < count; i += 1) plain.push([i, i]);
  for (let i = 0; i + 1 < count; i += 1) plain.push([i, i + 1]);
  for (let i = 0; i + 4 < count; i += 3) plain.push([i, i + 4]);
  const groups = [];
  words.forEach((word, i) => {
    const block = blockOf(word.node);
    const last = groups[groups.length - 1];
    if (last && last.block === block) last.to = i;
    else groups.push({ block, from: i, to: i });
  });
  const blocks = [];
  groups.forEach((group, n) => {
    blocks.push([group.from, group.to]);
    const next = groups[n + 1];
    if (next) blocks.push([group.to, next.from], [group.from, next.to]);
  });
  const ends = [];
  words.forEach((word, i) => {
    if (!special(word)) return;
    ends.push([i, i], [Math.max(0, i - 2), i], [i, Math.min(count - 1, i + 2)]);
  });
  const inside = [];
  words.forEach((word, i) => {
    if (word.w.length < 3) return;
    inside.push([i, i, 1, word.w.length - 1]);
    if (i + 2 < count && words[i + 2].w.length > 1) inside.push([i, i + 2, 1, 1]);
  });
  const half = Math.ceil(limit / 2);
  return [...spread(plain, limit), ...spread(blocks, half), ...spread(ends, half), ...spread(inside, Math.ceil(limit / 4))];
}

const clean = (text) => text.replace(/￼/gu, "");
/** The selected text the page can highlight, without blanks. */
const wanted = (words, i, j, a, b) => L.strip(words.slice(i, j + 1).map((word, k, all) => {
  if (L.skipped(word.node)) return "";
  const from = k === 0 && a !== undefined ? a : 0;
  const to = k === all.length - 1 && b !== undefined ? b : word.w.length;
  return word.w.slice(from, to);
}).join(""));
/** The selected text of the page, without blanks: what Copy as Markdown is to give, code included. */
const selected = (words, i, j, a, b) => L.strip(words.slice(i, j + 1).map((word, k, all) =>
  word.w.slice(k === 0 && a !== undefined ? a : 0, k === all.length - 1 && b !== undefined ? b : word.w.length)).join(""));
const failed = (written) => /^(REFUSED|ERROR|NOFRAME)/u.test(written);
const judged = async (written) => (failed(written) ? { text: "", before: -1, after: -1 } : L.shows(written));

/** Whether every character of `part` is found in `whole`, in order. */
function within(part, whole) {
  const wantedChars = L.strip(part);
  let at = 0;
  for (const char of L.strip(whole)) if (char === wantedChars[at]) at += 1;
  return at === wantedChars.length;
}

const plainShowsMarker = (written) => {
  const MarkdownIt = require(path.join(root, "node_modules/markdown-it"));
  return new MarkdownIt({ html: true }).render(written.split("{S}").join(L.SM).split("{E}").join(L.EM)).includes("&lt;!-- COMMENT:");
};

async function commentKind(source, edge, own, text, record) {
  const base = await L.comment("base", source, own);
  const head = await L.comment("head", source, edge);
  if (base === "NOFRAME" || head === "NOFRAME") return undefined;
  let kind;
  let B;
  let H;
  const exact = (shown) => shown.text !== "" && clean(shown.text) === text;
  if (head !== base) {
    H = await judged(head);
    B = await judged(base);
    if (failed(head)) kind = failed(base) ? "both refused" : "LOST";
    else if (failed(base)) kind = exact(H) ? "base refused, exact now" : "base refused, placed now";
    else if (exact(H)) kind = exact(B) ? "both exact" : "exact now";
    else if (exact(B)) kind = "BASE-EXACT-LOST";
    else if (!H.text) kind = B.text ? "NOTHING-NOW" : "both nothing";
    else if (!B.text) kind = "MORE (base nothing)";
    else if (H.before >= B.before && H.after >= B.after) {
      kind = H.before === B.before && H.after === B.after ? "same highlight"
        : within(text, B.text) && !within(text, H.text) ? "LOSES-SELECTION" : "narrower";
    }
    else kind = "MORE";
    if (!failed(head) && !failed(base) && plainShowsMarker(head) && !plainShowsMarker(base)) Object.assign(record, { plain: true });
    Object.assign(record, { base, head, shows: H.text, baseShows: B.text });
  }
  // The committed head, where the worktree is not exact: what it had exact must stay.
  H ??= await judged(head);
  if (!exact(H)) {
    const old = await L.comment("e315", source, edge);
    if (old !== head && exact(await judged(old))) Object.assign(record, { e315: old, head, e315Lost: true });
  }
  return kind;
}

function copyKind(before, after, text) {
  if (before === after) return undefined;
  const [b, a] = [L.strip(before ?? ""), L.strip(after ?? "")];
  if (before !== null && b === text) return a === text ? "same characters, blanks differ" : "COPY-BASE-EXACT-LOST";
  if (a === text) return "exact now";
  if (after === null) return "COPY-NULL-NOW";
  if (before === null) return "COPY-base-null";
  if (a === b) return "same characters, blanks differ";
  if (within(after, before)) return within(text, before) && !within(text, after) ? "COPY-LOSES-SELECTION" : "narrower";
  if (within(before, after)) return "COPY-MORE";
  return "COPY-OTHER";
}

async function shard(index, count, every) {
  const sets = new RegExp(`^(?:${process.env.R6_SETS || ".*"})$`, "u");
  const list = sources().filter((s) => sets.test(s.set)).filter((_, n) => n % every === 0);
  const stats = {};
  const lines = [];
  const bump = (key) => { stats[key] = (stats[key] ?? 0) + 1; };
  for (let n = index; n < list.length; n += count) {
    const { set, source, limit } = list[n];
    let page;
    try { page = await L.tree("head").frames.renderPage(source); } catch { bump(`${set} unrendered`); continue; }
    const words = L.words(page);
    // f2fb635 reads the selection on its own page, as its user does.
    let main;
    let mainWords;
    try { main = await L.tree("base").frames.renderPage(source); mainWords = L.words(main); } catch { main = undefined; }
    if (main && (mainWords.length !== words.length || mainWords.some((word, k) => word.w !== words[k].w))) main = undefined;
    if (!main) bump(`${set} words differ in base`);
    bump(`${set} sources`);
    for (const [i, j, a, b] of selections(words, limit)) {
      let edge;
      try { edge = L.edges(page, words, i, j, a, b); } catch { bump(`${set} no edge`); continue; }
      if (!edge.start.frames.length || !edge.end.frames.length) continue;
      let own = edge;
      if (main) try { own = L.edges(main, mainWords, i, j, a, b); } catch { own = edge; }
      if (!own.start.frames.length || !own.end.frames.length) own = edge;
      bump(`${set} selections`);
      const text = wanted(words, i, j, a, b);
      const record = { set, source, words: [words[i].w, words[j].w], sel: [i, j, a ?? null, b ?? null], wanted: text };
      const kind = await commentKind(source, edge, own, text, record);
      if (kind) {
        bump(`${set} comment: ${kind}`);
        if (record.plain) bump(`${set} comment: plain reader shows a marker, base did not`);
      }
      if (record.e315Lost) bump(`${set} comment: E315-EXACT-LOST`);
      if ((kind && /[A-Z]{3}/u.test(kind)) || record.e315Lost || record.plain) lines.push({ ...record, op: "comment", kind });
      const before = L.copy("base", source, own);
      const after = L.copy("head", source, edge);
      let old;
      const shown = selected(words, i, j, a, b);
      for (const k of [0, 1]) {
        const copied = copyKind(before[k], after[k], shown);
        if (copied) {
          bump(`${set} copy: ${copied}`);
          if (/[A-Z]{3}/u.test(copied)) lines.push({ set, source, words: record.words, sel: record.sel, wanted: shown, op: `copy${k}`, kind: copied, base: before[k], head: after[k] });
        }
        if (L.strip(after[k] ?? "") !== shown) {
          old ??= L.copy("e315", source, edge);
          if (old[k] !== null && old[k] !== after[k] && L.strip(old[k]) === shown) {
            bump(`${set} copy: E315-EXACT-LOST`);
            lines.push({ set, source, words: record.words, sel: record.sel, wanted: shown, op: `copy${k}`, kind: "E315-EXACT-LOST", e315: old[k], head: after[k] });
          }
        }
      }
    }
  }
  fs.writeFileSync(path.join(OUT, `shard-${index}.json`), JSON.stringify({ stats, lines }));
}

async function main(count, wantedSets, every) {
  if (wantedSets) process.env.R6_SETS = wantedSets;
  fs.mkdirSync(OUT, { recursive: true });
  const started = Date.now();
  await Promise.all(Array.from({ length: count }, (_, index) => new Promise((resolve, reject) => {
    const child = spawn(process.execPath, ["--import", "./scripts/register-myst-patches.mjs", __filename, "--shard", String(index), String(count), String(every)], { cwd: root, stdio: ["ignore", "ignore", "inherit"] });
    child.on("exit", (code) => (code === 0 ? resolve() : reject(new Error(`shard ${index} exit ${code}`))));
  })));
  const stats = {};
  const lines = [];
  for (let index = 0; index < count; index += 1) {
    const part = JSON.parse(fs.readFileSync(path.join(OUT, `shard-${index}.json`), "utf8"));
    for (const [key, value] of Object.entries(part.stats)) stats[key] = (stats[key] ?? 0) + value;
    lines.push(...part.lines);
    fs.rmSync(path.join(OUT, `shard-${index}.json`));
  }
  const name = (process.env.R6_SETS || "all").replace(/[^\w-]+/gu, "_") + (every > 1 ? `-every${every}` : "");
  fs.writeFileSync(path.join(OUT, `differences-${name}.json`), JSON.stringify(lines, null, 1));
  fs.writeFileSync(path.join(OUT, `stats-${name}.json`), JSON.stringify(stats, null, 1));
  const totals = {};
  for (const [key, value] of Object.entries(stats)) {
    const what = key.slice(key.indexOf(" ") + 1);
    totals[what] = (totals[what] ?? 0) + value;
  }
  for (const key of Object.keys(totals).sort()) console.log(key, totals[key]);
  console.log("seconds", Math.round((Date.now() - started) / 1000));
}

const at = process.argv.indexOf("--shard");
(at >= 0 ? shard(...process.argv.slice(at + 1, at + 4).map(Number))
  : main(Number(process.argv[2] ?? 14), process.argv[3], Number(process.argv[4] ?? 1)))
  .catch((error) => { console.error(error); process.exit(1); });
