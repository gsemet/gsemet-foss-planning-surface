// Verifier probe of CR-736. (1) On random documents, the head page is the base page minus some literal
// closing tag paragraphs, nothing else. (2) Comments on a closing tag made by base, read by head.
// (3) Render time on hostile documents.
// Run from the worktree: node --import ./scripts/register-myst-patches.mjs <this file> <headRoot> <baseRoot>
const path = require("node:path");

const [headRoot, baseRoot] = process.argv.slice(2).map((p) => path.resolve(p));
const load = (root) => {
  const at = (file) => require(path.join(root, "out/src/core", file));
  return { ...at("render/mystRenderer.js"), ...at("comments/inFilePlacement.js"), ...at("comments/inFileSource.js"),
    ...at("comments/inFileThreads.js"), ...at("edits/textEdit.js") };
};
const base = load(baseRoot);
const head = load(headRoot);

const FRAGMENTS = [
  "Some text.", "Some text.", "<context>", "<context>", "</context>", "</context>", "<a>", "</a>", "", "", "",
  "> [!NOTE]", "> Alerted.", "- item", "- Some text.", "  <context>", "  </context>", "  Held.", "> Quote.", "> <context>",
  "> </context>", ">", ":::{card} T", ":::", ":::{note}", "```", "# H", "---", "After.", "<div>", "</div>",
  "See <context> here.", "<context> more", "</context> more", "Term", ": <context>", "<context />", "<context x=1>",
  "| a |", "| - |", "[^1]: note", "    <context>", "(l)=", "<!-- c -->", "<other>", "1. one", "   <a>", "   </a>",
];
let seed = Number(process.argv[5] ?? 736);
const random = (n) => { seed = (seed * 48271) % 2147483647; return seed % n; };
const document = () => Array.from({ length: 2 + random(12) }, () => FRAGMENTS[random(FRAGMENTS.length)]).join("\n") + "\n";

const escape = (text) => text.replace(/[.*+?^${}()|[\]\\]/gu, "\\$&");
const LITERAL = /<p\b[^>]*>&#x3C;\/[a-z][a-z0-9_-]*\s*><\/p>\n?/gu;
/** A pattern that matches `html` with any of its literal closing tag paragraphs taken out. */
function without(html) {
  let pattern = "";
  let from = 0;
  for (const found of html.matchAll(LITERAL)) {
    pattern += `${escape(html.slice(from, found.index))}(?:${escape(found[0])})?`;
    from = found.index + found[0].length;
  }
  return new RegExp(`^${pattern}${escape(html.slice(from))}$`, "u");
}
/** Anchors move with their block (a stated gap) and the last line break goes with the last block: neither counts. */
const normal = (html) => html.replace(/<span class="okf-anchor"[^>]*><\/span>/gu, "")
  .replace(/<div class="okf-anchor[^"]*"[^>]*>(?:<span[^>]*><\/span>)?<\/div>/gu, "").replace(/>\s*\n\s*</gu, "><").trim();
const literals = (html) => [...html.matchAll(LITERAL)].length;

async function differential(count) {
  let changed = 0;
  let removed = 0;
  let thrown = 0;
  const bad = [];
  for (let index = 0; index < count; index += 1) {
    const source = document();
    let before;
    try {
      before = (await base.renderMyst(source)).html;
    } catch {
      thrown += 1;
      continue;
    }
    const after = (await head.renderMyst(source)).html;
    if (before === after) continue;
    changed += 1;
    removed += literals(before) - literals(after);
    // A removed closing tag needs a line holding its opening tag directly under a line that is not blank.
    const under = /(?:^|\n)[^\n]*[^\s>-][^\n]*\n[ \t>-]*<(context|a|other)>[ \t]*(?=\n|$)/u.test(source);
    if (!without(normal(before)).test(normal(after)) || literals(after) >= literals(before) || !under) bad.push(source);
  }
  console.log(`differential: ${count} random documents, ${changed} render differently, ${removed} literal closing tag paragraphs gone, ${thrown} refused by base, ${bad.length} differences of another kind`);
  for (const source of bad.slice(0, 5)) {
    console.log(JSON.stringify(source));
    console.log(` base ${JSON.stringify((await base.renderMyst(source)).html)}`);
    console.log(` head ${JSON.stringify((await head.renderMyst(source)).html)}`);
  }
}

const THREAD = { id: "t_1", resolved: false,
  comments: [{ id: "c_1", author: "Ada", createdAt: "2026-12-03T13:00:00.000Z", body: "why?" }] };
const stripMarkers = (html) => html.replace(/\sdata-(?:[a-z]+-)*line="[^"]*"/gu, "");

async function comments() {
  for (const source of [
    "Some text.\n<context>\n\nHeld words.\n\n</context>\n\nAfter it.\n",
    "Some text.\n<context>\n> [!NOTE]\n> Alerted.\n</context>\n",
    "- Some text.\n  <context>\n\n  Held.\n\n  </context>\n",
  ]) {
    const start = source.indexOf("</context>") + 2;
    const selection = { kind: "offsets", start, end: start + "context".length };
    const placed = await base.planNewThread(source, selection, THREAD);
    console.log(`comment on ${JSON.stringify(source)}`);
    if (!("edits" in placed)) {
      console.log(`  base refuses it: ${placed.refused}`);
      continue;
    }
    const commented = base.applyTextEdits(source, placed.edits);
    console.log(`  base writes ${JSON.stringify(commented.split("<!-- COMMENT:t_1:thread")[0])} + thread block`);
    for (const [name, side] of [["base", base], ["head", head]]) {
      const html = (await side.renderMyst(commented)).html;
      const { threads } = await side.readThreadSource(commented);
      const deleted = side.applyTextEdits(commented, side.planDelete(commented, threads[0]));
      console.log(`  ${name}: literal tags=${literals(html.replace(/<(span|div)\b[^>]*data-okf-comment[^>]*><\/\1>/gu, ""))} | threads=${threads.length} reason=${threads[0].reason ?? "none"} | delete gives the source back=${deleted === source}`);
      console.log(`  ${name} page: ${stripMarkers(html).replace(/\n/gu, "\\n")}`);
    }
    const line = source.slice(0, start).split("\n").length;
    for (const [name, side] of [["base", base], ["head", head]]) {
      const html = (await side.renderMyst(source)).html;
      console.log(`  ${name}: page element that starts at line ${line} (the closing tag): ${new RegExp(`data-line="${line}"`, "u").test(html)}`);
    }
  }
}

async function timing() {
  const shapes = {
    "20k unclosed tags": "<x>\n\n".repeat(20_000),
    "20k closing tags": "</x>\n\n".repeat(20_000),
    "20k opening lines under text, then 20k closing": "t\n<x>\n\n".repeat(20_000) + "</x>\n\n".repeat(20_000),
    "one paragraph of 20k opening lines": "t\n" + "<x>\n".repeat(20_000) + "\n" + "</x>\n\n".repeat(20_000),
    "one paragraph of 20k names": "t\n" + Array.from({ length: 20_000 }, (_, i) => `<x${i}>`).join("\n") + "\n",
    "long runs of spaces between tags": "t\n" + `<x>${" ".repeat(2000)}a\n`.repeat(200) + "\n",
  };
  await head.renderMyst("warm\n");
  await base.renderMyst("warm\n");
  for (const [name, source] of Object.entries(shapes)) {
    const time = async (side) => { const t = process.cpuUsage(); await side.renderMyst(source); const u = process.cpuUsage(t); return Math.round((u.user + u.system) / 1000); };
    const headMs = await time(head);
    const baseMs = await time(base);
    console.log(`time ${name}: head ${headMs} ms, base ${baseMs} ms (processor time)`);
  }
}

(async () => {
  await differential(6000);
  if (process.argv[4] === "differential") return;
  await comments();
  await timing();
})();
