// Verifier, CR-665: seeded differential of every changed function and its callers, base build against head build.
// Also checks that a comment list given to one caller shares no object with the next (claim 2).
// Usage (from the worktree): node --import <register-myst-patches.mjs> callers-diff.cjs <builds folder> <documents> <seed>
const path = require("node:path");
const util = require("node:util");

const [builds, countArg, seedArg] = process.argv.slice(2);
const modules = (side) => {
  const load = (module) => require(path.join(builds, side, "dist", "src", module));
  return {
    threads: load("core/comments/inFileThreads.js"),
    source: load("core/comments/inFileSource.js"),
    format: load("core/comments/inFileFormat.js"),
    blank: load("core/mapping/blankRuns.js"),
    catalogue: load("core/comments/inFileCatalogue.js"),
    scan: load("core/mapping/rawCopyScan.js"),
    repair: load("core/comments/inFileRepair.js"),
    find: load("core/edits/findReplace.js"),
    change: load("core/comments/threadOnlyChange.js"),
    place: load("core/comments/inFilePlacement.js"),
    move: load("core/comments/inFileMove.js"),
    inline: load("core/comments/inlineThread.js"),
    svg: load("core/security/svgSanitizer.js"),
    pipeline: load("core/render/renderPipeline.js"),
    edit: load("core/edits/textEdit.js"),
  };
};
const base = modules("base");
const head = modules("head");

let state = Number(seedArg ?? 1);
const random = (n) => { state = (state * 48_271) % 2_147_483_647; return state % n; };
const pick = (list) => list[random(list.length)];
const times = (n, make) => Array.from({ length: n }, make);

const DATE = "2026-12-03T13:00:00.000Z";
const ids = ["t_1", "t_2", "t_3", "t_4"];
const S = (id) => `<!-- COMMENT:${id}:start -->`;
const E = (id) => `<!-- COMMENT:${id}:end -->`;
const spaces = () => " ".repeat(pick([1, 2, 3, 40]));
const element = () => `<comment id="${pick(["c_1", "c_2"])}" name="Ada" date="${DATE}">${pick(["", " \t"])}\n${pick(["why?", "a &lt;b&gt; &amp;  ", "x\n\n\ny", `l${spaces()}r`, ""])}\n</comment>${pick(["", " "])}`;
const target = () => pick([
  `<target kind="code" block="1" start="1:1" end="1:4">\nabc\n</target>`,
  `<target kind="image" image="1" src="a.png">\n<frame x="1" y="2" width="3" height="4"/>\n</target>`,
  "<target>", "</target>", `<target kind="code" block="1" start="1:1" end="1:4">\nabc`,
]);
const threadBlock = (id) => [`<!-- COMMENT:${id}:thread${pick(["", "", " resolved", "  "])}`, ...times(random(2), target), ...times(random(3), element), ...times(random(8) === 0 ? 1 : 0, () => "stray"), "-->"].join("\n");
const goodBlock = (id, aim) => head.format.serializeThreadBlock(id, random(4) === 0, [{ id: "c_1", author: "Ada", createdAt: DATE, body: "why?\n\nbecause  " }], "\n", aim);
const word = () => pick(["Alpha", "beta", "gamma", "studio", "title", "here"]);
const sentence = () => `${word()} ${word()} ${word()} ${word()}.`;
const around = (id, text) => pick([
  `${S(id)}${text}${E(id)}`, `${S(id)}\n\n${text}\n\n${E(id)}`, `${S(id)}${text}`, `${text}${E(id)}`, text,
]);
const fragments = [
  () => around(pick(ids), sentence()),
  () => `${pick(["## ", "- ", "> ", "1. ", ""])}${around(pick(ids), sentence())}`,
  () => `${S("t_1")}## ${sentence()}${E("t_1")}`,
  () => `${S("t_1")}- ${sentence()}\n- ${sentence()}${E("t_1")}`,
  () => `${word()} | ${word()}\n--- | ---\n${word()} | ${around("t_1", word())}${spaces()}${pick(["", "\t", "\u00a0"])}\n${word()} | b\\|${spaces()}`,
  () => around(pick(ids), "```js\nabc def\n```"),
  () => around(pick(ids), "![pic](a.png)"),
  () => `<img src="z.png">\n${S("t_1")}\n<img src="a.png">\n${E("t_1")}`,
  () => `<svg xmlns="http://www.w3.org/2000/svg" width="4" height="4"><rect style="fill: red${pick(["", " !important", "!IMPORTANT ", " ! important", "\t\n!Important"])}"/></svg>`,
  () => `<details>\n<summary>s</summary>\n\n${around("t_2", sentence())}\n</details>`,
  () => `::::{note}\n${around(pick(ids), sentence())}\n::::`,
  () => `Text[^n].\n\n[^n]: ${around("t_2", sentence())}`,
  () => `<!-- THREAD\nAda (2026-10-17 08:00):\n  ${sentence()}${spaces()}\n\n\n  ${word()}\u00a0 \t\n\n\n-->`,
  () => goodBlock(pick(ids)),
  () => goodBlock(pick(ids), { kind: "code", block: 1, start: { line: 1, column: 1 }, end: { line: 1, column: 4 }, text: "abc" }),
  () => threadBlock(pick(ids)),
  // Overlapping openings before one closing.
  () => [...times(1 + random(4), () => pick([
    `<!-- COMMENT:${pick(ids)}:thread`, `<!--COMMENT:${pick(ids)}:thread resolved`, `<!-- COMMENT:${pick(ids)}:start`, `<!-- COMMENT:${pick(ids)}:end`, "<!-- ",
    element(), target(), "", `text ${word()}`, `- ${word()}`,
  ])), pick(["-->", "-->", "--> tail", ""])].join("\n"),
  () => `\`x <!-- COMMENT:t_1:thread \` studio <!-- COMMENT:t_2:start --> studio.`,
  () => `<!-- COMMENT:t_1:thread studio <!-- COMMENT:t_2:start --> studio.`,
  () => times(1 + random(5), () => "").join("\n"),
  () => `>${spaces()}\n>\n> ${sentence()}`,
  () => sentence(),
];
const aimAt = { kind: "code", block: 1, start: { line: 1, column: 1 }, end: { line: 1, column: 4 }, text: "abc" };
const picture = `<target kind="image" image="1" src="a.png">\n<frame x="1" y="2" width="3" height="4"/>\n</target>`;
const written = (id, aim) => goodBlock(id, aim);
/** Well-formed anchored threads: a passage, a code target, a picture target, a marker left in its old place. */
const anchored = [
  (id) => [`${S(id)}${sentence()}${E(id)}`, written(id)],
  (id) => [`${S(id)}\n\n\`\`\`js\nabc def\n\`\`\`\n\n${E(id)}`, written(id, aimAt)],
  (id) => [`![first](z.png)\n\n${S(id)}\n\n![pic](a.png)\n\n${E(id)}`,
    `<!-- COMMENT:${id}:thread\n${picture}\n<comment id="c_1" name="Ada" date="${DATE}">\nfix\n</comment>\n-->`],
  (id) => [`...scanner output.${S(id)}\n\n## Title here${E(id)}\n\nText ${sentence()}`, written(id)],
  (id) => [`- [x] ${S(id)}Inner task${E(id)}`, written(id)],
];
function clean() {
  const content = [];
  const blocks = [];
  for (const id of ids.slice(0, 1 + random(3))) {
    const [text, block] = pick(anchored)(id);
    content.push(text);
    blocks.push(block);
  }
  const extra = times(random(3), () => pick(fragments)());
  return random(2) ? [...extra, ...content, ...blocks] : [...content, ...blocks, ...extra];
}
function document() {
  const parts = random(3) === 0 ? clean() : times(2 + random(6), () => pick(fragments)());
  const front = random(6) === 0 ? "---\ntitle: x\n---\n\n" : "";
  const text = front + parts.map((part, index) => (index ? pick(["\n", "\n\n", "\n\n", "\n\n\n\n", "\n  \n\t\n"]) : "") + part).join("") + pick(["", "\n"]);
  const eol = pick(["\n", "\n", "\r\n", "\r", "mixed"]);
  let n = 0;
  return eol === "mixed" ? text.replace(/\n/g, () => ["\n", "\r\n", "\r"][n++ % 3]) : text.replace(/\n/g, eol);
}

/** The value or the error of `run`, new ids named alike. */
async function outcome(run) {
  let value;
  try { value = await run(); } catch (error) { value = { threw: String(error.message).slice(0, 300) }; }
  return value;
}
const renamed = (value) => value === undefined ? "undefined" : JSON.stringify(value, (_, held) => held instanceof Set ? [...held] : held instanceof Map ? [...held] : held)?.replace(/\b([tc])_[0-9a-f]{8}\b/g, "$1_NEW");

const counts = {};
const count = (key, by = 1) => { counts[key] = (counts[key] ?? 0) + by; };
const differences = [];
async function compare(name, source, run) {
  const left = await outcome(() => run(base));
  const right = await outcome(() => run(head));
  count(`compared ${name}`);
  if (right && right.threw) count(`threw ${name}`);
  if (renamed(left) !== renamed(right) && differences.length < 8) differences.push({ name, source, base: renamed(left)?.slice(0, 600), head: renamed(right)?.slice(0, 600) });
  else if (renamed(left) !== renamed(right)) count(`further differences ${name}`);
  return right;
}

/** The objects of a value, in the order a walk meets them. */
function objects(value, found = new Set()) {
  if (typeof value !== "object" || value === null || found.has(value)) return found;
  found.add(value);
  for (const held of Object.values(value)) objects(held, found);
  return found;
}
/** The shape of the references: which places hold one same object. */
function topology(value, seen = new Map(), where = "$", out = []) {
  if (typeof value !== "object" || value === null) return out;
  if (seen.has(value)) { out.push(`${where}=${seen.get(value)}`); return out; }
  seen.set(value, where);
  for (const [key, held] of Object.entries(value)) topology(held, seen, `${where}.${key}`, out);
  return out;
}
function spoil(value) {
  for (const object of objects(value)) {
    for (const key of Object.keys(object)) if (typeof object[key] !== "object") object[key] = "spoiled";
    if (Array.isArray(object)) object.push("spoiled"); else object.spoiled = true;
  }
}

async function cacheCheck(source) {
  const first = await head.source.readThreadSource(source);
  const expected = structuredClone(first);
  const shape = topology(first).join();
  for (const object of objects(first)) {
    const prototype = Object.getPrototypeOf(object);
    if (prototype !== Object.prototype && prototype !== Array.prototype) { differences.push({ name: "cache: a result holds a non-plain object", source, head: util.inspect(object) }); return; }
  }
  const second = await head.source.readThreadSource(source);
  const fault = (text) => { if (differences.length < 8) differences.push({ name: text, source }); else count("further cache faults"); };
  const mine = objects(first);
  if ([...objects(second)].some((object) => mine.has(object))) fault("cache: two results share an object");
  if (!util.isDeepStrictEqual(second, expected) || topology(second).join() !== shape) fault("cache: the second result differs from the first");
  spoil(first);
  spoil(second);
  const third = await head.source.readThreadSource(source);
  if (!util.isDeepStrictEqual(third, expected) || topology(third).join() !== shape) fault("cache: a change to a result reached the next");
  count("cache checked");
  count("cache objects checked", objects(third).size);
  if (topology(third).length) count("cache results with a shared reference inside");
}

async function main() {
  const started = Date.now();
  const total = Number(countArg);
  for (let done = 0; done < total && Date.now() - started < 520_000; done += 1) {
    const source = document();
    count("documents");
    const found = await compare("findThreadComments", source, (m) => m.threads.findThreadComments(source));
    const thread = found.filter((c) => /COMMENT:[^\s:]+:thread/.test(c.body));
    if (new Set(found.map((c) => c.end)).size < found.length) count("documents with overlapping comments");
    await compare("readThreads", source, (m) => m.threads.readThreads(source, m.threads.findThreadComments(source).map((c) => ({ ...c, topLevel: true }))));
    for (const name of ["blankRuns", "quoteBlankRuns", "shownBlankLines"]) await compare(name, source, (m) => m.blank[name](source));
    if (thread.length && base.blank.shownBlankLines(source).length < base.blank.shownBlankLines(source.replace(/COMMENT:/g, "CIMMENT:")).length) count("documents with a blank run hidden by a block");
    const read = await compare("readThreadSource", source, (m) => m.source.readThreadSource(source));
    await cacheCheck(source);
    await compare("readThreadSource again (cached)", source, (m) => m.source.readThreadSource(source));
    const threads = read.threads ?? [];
    count("anchored threads", threads.filter((t) => !t.reason).length);
    count("threads with a target read", threads.filter((t) => t.target).length);
    count("threads with pictures before", threads.filter((t) => t.picturesBefore).length);
    await compare("markerLines", source, (m) => m.catalogue.markerLines(source, m.scan.scanSource(source)));
    const repair = await compare("planMarkerRepair", source, (m) => m.repair.planMarkerRepair(source));
    if (repair.length) count("documents with a repair");
    await compare("renderPreviewDocument html", source, async (m) => (await m.pipeline.renderPreviewDocument({
      document: { uri: { scheme: "file", fsPath: path.join(builds, "docroot", "doc.md") }, languageId: "markdown", getText: () => source },
      workspaceRoot: path.join(builds, "docroot"), requestId: 1, documentIdentity: "file:///doc.md", revision: 1,
      isWorkspaceTrusted: () => true,
      files: require(path.join(builds, "head", "dist", "src", "node-services", "nodeFileSystem.js")).createNodeFileSystem(),
    })).html.replace(/okf-svg:[0-9a-f]{24}/g, "okf-svg:TOKEN")); // svgPictures.ts draws a random token per render

    const lines = source.split(/\r\n|\r|\n/);
    for (let attempt = 0; attempt < 4; attempt += 1) {
      const line = 1 + random(lines.length);
      const endLine = Math.min(lines.length, line + random(4));
      const find = pick(["studio", "beta", "a", " "]);
      const occurrences = 1 + random(3);
      const items = [{ line, endLine, find, occurrence: random(occurrences), occurrences, replacement: "atelier" }];
      const planned = await compare("planFindReplace", source, (m) => m.find.planFindReplace(source, items));
      if (planned.edits?.length) count("find-replace with an edit");
      const whole = [{ line: 1, endLine: lines.length, find, occurrence: 0, occurrences: 1 + random(8), replacement: "atelier" }];
      await compare("planFindReplace whole", source, (m) => m.find.planFindReplace(source, whole));
    }

    for (const one of threads.slice(0, 3)) {
      const actions = {
        delete: (m) => m.threads.planDelete(source, one),
        resolve: (m) => m.threads.planResolve(source, one, !one.resolved),
        reply: (m) => m.threads.planReply(source, one, { id: "c_9", author: "Bob", createdAt: DATE, body: "ok" }),
      };
      for (const [kind, plan] of Object.entries(actions)) {
        const edits = await compare(`plan ${kind}`, source, plan);
        if (!Array.isArray(edits)) continue;
        const update = await compare("classifyThreadChange", source, (m) => m.change.classifyThreadChange({ before: source, edits, thread: one, kind }));
        if (update) count(`thread-only ${kind}`);
      }
    }

    const offsets = [...source.matchAll(/Alpha|beta|gamma|studio/g)];
    if (offsets.length) {
      const at = pick(offsets);
      const placed = await compare("planNewThread", source, async (m) => {
        const result = await m.place.planNewThread(source, { kind: "offsets", start: at.index, end: at.index + at[0].length }, { id: "t_9", resolved: false, comments: [{ id: "c_1", author: "Ada", createdAt: DATE, body: "why?" }] });
        return "refused" in result ? { refused: result.refused } : { edits: result.edits, exact: result.exact };
      });
      if (placed.edits) count("new thread placed");
    }
    if (random(3) === 0) {
      const taken = pick([...ids, "t_free"]);
      const anchorWord = pick(["Alpha", "studio", "nowhere-in-it"]);
      const json = { id: taken, resolved: false, createdAt: DATE, comments: [{ id: "c_1", author: "Ada", createdAt: DATE, body: "moved" }], anchor: { quote: anchorWord, prefix: "", suffix: "", line: 1, endLine: 1 } };
      const moved = await compare("planJsonMove", source, async (m) => {
        const result = await m.move.planJsonMove(source, json);
        return "refused" in result ? { refused: result.refused } : { edits: result.edits };
      });
      if (moved.edits) count(/t_[0-9a-f]{8}/.test(JSON.stringify(moved.edits)) ? "moved under a new id" : "moved under its id");
    }

    await compare("sealThreadDrafts", source, (m) => m.format.sealThreadDrafts(source, new Map([["c_1", pick(ids)]].map(() => ["c_1", "t_1"]))));
    const sealed = `<!-- COMMENT:t_1:thread\n<comment id="c_new" name="Ada" date="${DATE}">\n<b>${spaces()}\n${source}`;
    await compare("sealThreadDrafts typed", sealed, (m) => m.format.sealThreadDrafts(sealed, new Map([["c_new", "t_1"]])));
    const body = ` THREAD\nAda (2026-10-17 08:00):\n  ${times(random(9), () => pick(["a", " ", "  ", "\t", "\n", "\r\n", "\u00a0", "  b \t\n", "\n\n", "Bob (2026-10-17 09:00):\n"])).join("")}`;
    await compare("parseThreadBody", body, (m) => m.inline.parseThreadBody(body));
    const commentLines = `<!-- THREAD\nAda (2026-10-17 08:00):\n  x${spaces()}${pick(["-->", "\n-->", "\t -->  ", "--> t"])}`.split("\n");
    const reply = times(1 + random(6), () => pick(["a", " ", "\t", "\n", "-->", "\u00a0", "\r\n"])).join("");
    await compare("threadReplyEdit", commentLines.join("\n") + reply, (m) => m.inline.threadReplyEdit(commentLines, "Bob", "2026-10-17 08:00", reply));
    const value = times(1 + random(6), () => pick(["red", " ", "\t", "\n", "\u00a0", "\ufeff", "!important", "!IMPORTANT", "! important", "!", "\u0130", "url(#a)", ";", "fill:"])).join("");
    const picture = `<svg><rect style="fill: ${value}; stroke:${value}!Important ;x:${value}"/></svg>`;
    await compare("sanitizeSvg", picture, (m) => m.svg.sanitizeSvg(picture, "p-"));
  }
  console.log(JSON.stringify(counts, null, 1));
  console.log(`differences: ${differences.length}`);
  for (const difference of differences) console.log(JSON.stringify(difference));
  console.log(`seed ${seedArg}, ${Math.round((Date.now() - started) / 1000)} s`);
}

main().catch((error) => { console.error(error.stack); process.exit(1); });
