"use strict";
// Verifier probe: base and head give identical readThreadSource / planMarkerRepair / textBetween / resolveStart results.
// usage (from the head worktree): node --import ./scripts/register-myst-patches.mjs same-results.js <head> <base> [fuzzDocs]
const path = require("node:path");
const { isDeepStrictEqual, inspect } = require("node:util");
const [HEAD, BASE] = [path.resolve(process.argv[2]), path.resolve(process.argv[3])];
const FUZZ = Number(process.argv[4] || 3000);
const load = (root) => Object.fromEntries(["inFileSource", "inFileRepair", "inFileStart", "inFileFormat", "inFileThreads"]
  .map((name) => [name, require(path.join(root, "out/src/core/comments", `${name}.js`))])
  .concat([["scan", require(path.join(root, "out/src/core/mapping/rawCopyScan.js"))]]));
const head = load(HEAD);
const base = load(BASE);
if (head.inFileSource === base.inFileSource) throw new Error("same module");

const F = head.inFileFormat;
const S = (id) => F.markerText(id, "start");
const E = (id) => F.markerText(id, "end");
const block = (id, kind = "ok", target) => {
  let text = F.serializeThreadBlock(id, false, [{ id: `c_${id}`, author: "Ada", createdAt: "2026-12-03T13:00:00.000Z", body: "why?" }], "\n", target);
  if (kind === "baddate") text = text.replace("2026-12-03", "2026-13-45");
  return text;
};
const around = (id, content) => `${S(id)}\n\n${content}\n\n${E(id)}`;

// ---- hand corpus: [name, content, ids, options]
const HAND = [
  ["paragraph", `Some ${S("a")}paragraph${E("a")} words.`, ["a"]],
  ["heading", `## A ${S("a")}heading${E("a")} title`, ["a"]],
  ["heading start", `## ${S("a")}Heading${E("a")} title`, ["a"]],
  ["heading start 2", `Intro.\n\n## ${S("a")}${S("b")}Heading${E("a")} title${E("b")}`, ["a", "b"]],
  ["list item", `- ${S("a")}item${E("a")} one\n- two`, ["a"]],
  ["cell", `| Name | Value |\n| --- | --- |\n| ${S("a")}cell${E("a")} | 2 |`, ["a"]],
  ["footnote", `Note.[^1]\n\n[^1]: A ${S("a")}footnote${E("a")} body.`, ["a"]],
  ["footnote start", `Note.[^1]\n\n[^1]: ${S("a")}footnote${E("a")} body.`, ["a"]],
  ["task box", `- [ ] ${S("a")}task${E("a")} one`, ["a"]],
  ["titled", `:::{admonition} A ${S("a")}titled${E("a")} box\nBody.\n:::`, ["a"]],
  ["title to body", `:::{admonition} A ${S("a")}titled box\nBody${E("a")} here.\n:::`, ["a"]],
  ["title to body backtick", "```{note} A " + S("a") + "titled box\nBody" + E("a") + " here.\n```", ["a"]],
  ["whole", around("a", "A whole paragraph."), ["a"]],
  ["two", around("a", "First of two.\n\nSecond of two."), ["a"]],
  ["code block", around("a", "```ts\nconst a = 1;\n```"), ["a"]],
  ["inner code", `:::{note}\n${around("a", "```ts\nconst b = 2;\n```")}\n:::`, ["a"]],
  ["picture", around("a", "![A picture](picture.png)"), ["a"]],
  ["svg", around("a", '<svg width="1" height="1"><rect/></svg>'), ["a"]],
  ["overlap", `Over ${S("a")}one ${S("b")}two${E("a")} three${E("b")} four.`, ["a", "b"]],
  ["nested", `Over ${S("a")}one ${S("b")}two${E("b")} three${E("a")} four.`, ["a", "b"]],
  ["lost end", `A ${S("a")}lost end.`, ["a"]],
  ["lost start", `A lost${E("a")} start.`, ["a"]],
  ["reversed", `A ${E("a")}reversed${S("a")} pair.`, ["a"]],
  ["duplicate start", `A ${S("a")}${S("a")}double${E("a")} start.`, ["a"]],
  ["bad block", `Bad ${S("a")}date${E("a")} here.`, ["a"], { baddate: true }],
  ["no block", `No ${S("a")}block${E("a")} here.`, []],
  ["in code", `\`${S("a")}x${E("a")}\` and\n\n\`\`\`\n${S("a")}y${E("a")}\n\`\`\``, ["a"]],
  ["old: before heading", `...scanner output.${S("a")}\n\n## Title here${E("a")}\n\nText.`, ["a"]],
  ["old: no blank line", `Scanner output.${S("a")}\n## Title here${E("a")}`, ["a"]],
  ["old: paragraph", `Intro.${S("a")}\n\nWords here${E("a")}.\n\nMore.`, ["a"]],
  ["old: list item", `Intro.${S("a")}\n\n- one${E("a")}\n- two`, ["a"]],
  ["old: second item", `- one${S("a")}\n- two${E("a")}`, ["a"]],
  ["old: note", `Intro.${S("a")}\n\n:::{note}\n## Title here${E("a")}\n:::`, ["a"]],
  ["old: note option", `Intro.${S("a")}\n\n:::{note}\n:class: tip\n\n## Title here${E("a")}\n:::`, ["a"]],
  ["old: container first line", `Intro.${S("a")}\n\n:::{note}\nBody${E("a")} text.\n:::`, ["a"]],
  ["old: titled", `Intro.${S("a")}\n\n:::{note}\n:::{tip}\n\nInner${E("a")} text\n:::\n:::`, ["a"]],
  ["old: admonition title", `Intro.${S("a")}\n\n:::{admonition} Title two\nBody${E("a")}\n:::`, ["a"]],
  ["old: table row", `| Name | Value |\n| --- | --- |\n| x | y |${S("a")}\n| cell${E("a")} | 2 |`, ["a"]],
  ["old: glued list", `${S("a")}- item${E("a")}\n- two`, ["a"]],
  ["old: glued item", `-${S("a")} item${E("a")}\n- two`, ["a"]],
  ["old: glued task", `- ${S("a")}[ ] item${E("a")}`, ["a"]],
  ["old: glued footnote", `Note.[^1]\n\n${S("a")}[^1]: A body${E("a")}.`, ["a"]],
  ["old: glued pipe", `| N |\n| --- |\n${S("a")}| cell${E("a")} |`, ["a"]],
  ["old: glued heading", `${S("a")}## Title here${E("a")}`, ["a"]],
  ["old: two before heading", `Intro.${S("a")}${S("b")}\n\n## Title here${E("a")}${E("b")}`, ["a", "b"]],
  ["old: two apart", `Intro.${S("a")}\n${S("b")}\n\n## Title here${E("a")}${E("b")}`, ["a", "b"]],
  ["start above para", `${S("a")}\nWord${E("a")} of a paragraph.`, ["a"]],
  ["quote", `> ${S("a")}quoted${E("a")} words\n> more`, ["a"]],
  ["old: quote", `Intro.${S("a")}\n\n> quoted${E("a")} words`, ["a"]],
  ["card", `::::{grid}\n:::{grid-item-card} A ${S("a")}card${E("a")}\nBody.\n:::\n::::`, ["a"]],
  ["details", `<details>\n<summary>S</summary>\n\nBody ${S("a")}text${E("a")}.\n</details>`, ["a"]],
];

const docOf = ([, content, ids, options = {}]) => `${content}\n\n${ids.map((id) => block(id, options.baddate ? "baddate" : "ok")).join("\n\n")}\n`;
const variants = (body) => ["\n", "\r\n", "\r"].flatMap((eol) => [false, true].map((fm) =>
  [`${eol === "\n" ? "LF" : eol === "\r" ? "CR" : "CRLF"}${fm ? "+fm" : ""}`, `${fm ? "---\ntitle: T\n---\n\n" : ""}${body}`.replaceAll("\n", eol)]));

const stats = { docs: 0, threads: 0, repaired: 0, edits: 0, reasons: {}, retarget: {}, textBetween: 0, defined: 0, errors: 0 };
const differences = [];
const attempt = async (run) => { try { return { value: await run() }; } catch (error) { return { error: String(error.message).slice(0, 200) }; } };
const same = (label, what, a, b, source) => {
  if (!isDeepStrictEqual(a, b)) differences.push({ label, what, source, base: inspect(a, { depth: 6 }).slice(0, 800), head: inspect(b, { depth: 6 }).slice(0, 800) });
};

async function compare(label, source) {
  stats.docs += 1;
  const b = await attempt(() => base.inFileSource.readThreadSource(source));
  const h = await attempt(() => head.inFileSource.readThreadSource(source));
  same(label, "readThreadSource", b, h, source);
  const br = await attempt(() => base.inFileRepair.planMarkerRepair(source));
  const hr = await attempt(() => head.inFileRepair.planMarkerRepair(source));
  same(label, "planMarkerRepair", br, hr, source);
  if (br.error || b.error) stats.errors += 1;
  if (br.value?.length) { stats.repaired += 1; stats.edits += br.value.length; }
  if (!h.value) return;
  const shared = { scan: head.scan.scanSource(source), comments: head.inFileStart.commentsByStart(head.inFileThreads.findThreadComments(source)) };
  for (const thread of h.value.threads) {
    stats.threads += 1;
    stats.reasons[thread.reason || "valid"] = (stats.reasons[thread.reason || "valid"] || 0) + 1;
    stats.retarget[thread.retarget || "none"] = (stats.retarget[thread.retarget || "none"] || 0) + 1;
    if (!thread.starts.length || !thread.ends.length) continue;
    stats.textBetween += 1;
    const was = await attempt(() => base.inFileSource.textBetween(source, thread));
    if (was.value !== undefined) stats.defined += 1;
    same(label, `textBetween alone ${thread.id}`, was, await attempt(() => head.inFileSource.textBetween(source, thread)), source);
    same(label, `textBetween shared ${thread.id}`, was, await attempt(() => head.inFileSource.textBetween(source, thread, shared)), source);
    const rs = await attempt(() => base.inFileStart.resolveStart(source, thread));
    same(label, `resolveStart alone ${thread.id}`, rs, await attempt(() => head.inFileStart.resolveStart(source, thread)), source);
    same(label, `resolveStart shared ${thread.id}`, rs, await attempt(() => head.inFileStart.resolveStart(source, thread, shared.scan, shared.comments)), source);
  }
}

// ---- random documents
let seed = 20261223;
const random = (n) => { seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0; return Math.floor((seed / 4294967296) * n); };
const pick = (list) => list[random(list.length)];
const PIECES = [
  "Some plain words in a paragraph.", "Two lines of words\nin one paragraph.", "## A heading of words", "Setext title words\n=====",
  "- one item\n- two item", "1. first\n2. second", "- [ ] a task\n- [x] done task", "| Name | Value |\n| --- | --- |\n| cell | 2 |",
  "Note.[^1]", "[^1]: A footnote body here.", ":::{note}\nBody of a note.\n:::", ":::{admonition} A title here\n:class: tip\n\nBody text.\n:::",
  "::::{tab-set}\n:::{tab-item} Tab title\nInside the tab.\n:::\n::::", "```ts\nconst a = 1;\n```", "![A picture](picture.png)", "> quoted words here",
  "```{dropdown} Drop title\nHidden words.\n```", "Words with `code span` inside.", "Math $a + b$ here.", "<div>\nraw words\n</div>", "(label)=\n## Labelled heading",
  "Term\n: definition words", "$$\nx = 1\n$$", "+++", "A line\\\nbroken here.",
];
function randomDoc(n) {
  let body = Array.from({ length: 1 + random(6) }, () => pick(PIECES)).join(pick(["\n\n", "\n\n", "\n"]));
  const ids = Array.from({ length: 1 + random(4) }, (_, i) => `t_${i}`);
  for (const id of ids) {
    const spots = () => {
      const out = [];
      for (let i = 0; i <= body.length; i += 1) {
        const before = body[i - 1] ?? "\n";
        const after = body[i] ?? "\n";
        if (/\s/u.test(before) || /\s/u.test(after) || (before === ">" && after === "<")) out.push(i);
      }
      return out;
    };
    const mode = random(10);
    if (mode < 2) { // whole block form
      const parts = body.split("\n\n"); const at = random(parts.length); parts[at] = around(id, parts[at]); body = parts.join("\n\n"); continue;
    }
    const all = spots();
    const first = pick(all);
    const later = all.filter((i) => i > first);
    const second = later.length ? later[random(Math.min(later.length, random(2) ? 12 : later.length))] : body.length;
    const [s, e] = mode === 9 ? [second, first] : [first, second];
    const marks = [[s, S(id)], [e, E(id)]].sort((x, y) => y[0] - x[0]);
    if (mode === 8) marks.pop();
    for (const [at, text] of marks) body = body.slice(0, at) + text + body.slice(at);
  }
  const blocks = ids.map((id) => block(id, random(15) === 0 ? "baddate" : "ok",
    random(12) === 0 ? { kind: "code", block: 1, start: { line: 1, column: 0 }, end: { line: 1, column: 5 }, text: "const" } : undefined));
  const eol = pick(["\n", "\n", "\r\n", "\r"]);
  const fm = random(5) === 0 ? "---\ntitle: T\n---\n\n" : "";
  return `${fm}${body}\n\n${blocks.join("\n\n")}\n`.replaceAll("\n", eol);
}

async function main() {
  for (const entry of HAND) for (const [name, source] of variants(docOf(entry))) await compare(`${entry[0]} ${name}`, source);
  // every hand case in one document, ids made distinct
  const contents = [];
  const blocks = [];
  HAND.forEach(([, content, ids, options = {}], i) => {
    let text = content;
    for (const id of ids) { text = text.split(`:${id}:`).join(`:${id}${i}:`); blocks.push(block(`${id}${i}`, options.baddate ? "baddate" : "ok")); }
    contents.push(text);
  });
  for (const [name, source] of variants(`${[...contents, ...blocks].join("\n\n")}\n`)) await compare(`all-in-one ${name}`, source);
  const hand = JSON.parse(JSON.stringify(stats));
  console.log("hand corpus:", JSON.stringify(hand));
  for (let n = 0; n < FUZZ; n += 1) await compare(`random ${n}`, randomDoc(n));
  console.log("hand + random:", JSON.stringify(stats));
  console.log(`differences: ${differences.length}`);
  for (const d of differences.slice(0, 5)) console.log(JSON.stringify(d, undefined, 1));
  process.exit(differences.length ? 1 : 0);
}
main().catch((error) => { console.error(error); process.exit(2); });
