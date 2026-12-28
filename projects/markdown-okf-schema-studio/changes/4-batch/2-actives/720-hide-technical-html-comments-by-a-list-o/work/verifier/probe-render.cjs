// Verifier probe (C1-C9, C12, C14): drives the compiled renderer of the worktree (argv[2]) directly.
// Run: node probe-render.cjs <worktree>
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");

const root = path.resolve(process.argv[2]);
const req = (file) => require(path.join(root, "out/src", file));
const { renderMyst } = req("core/render/mystRenderer");
const { createMystRenderContext } = req("core/render/mystRenderContext");
const { renderPreviewSource } = req("core/render/renderPipeline");
const { renderedPage } = req("core/comments/inFilePlacement");
const { clearIncrementalRenderCache } = req("core/render/incrementalRender");
const { createNodeFileSystem } = req("node-services/nodeFileSystem");
const { createWorkerRenderer } = req("node-services/renderWorker");
const { readPreviewConfiguration } = req("core/configuration/previewConfiguration");

const dir = fs.mkdtempSync(path.join(os.tmpdir(), "vf720-"));
const ctx = (hidden, extra) => createMystRenderContext({
  documentPath: path.join(dir, "doc.md"), workspaceRoot: dir, restrictedReads: false,
  ...(hidden ? { hiddenComments: hidden } : {}), ...(extra || {}),
}, createNodeFileSystem());
const html = async (source, hidden) => (await renderMyst(source, ctx(hidden))).html;
// Chips: kind and title of each okf-chip.
const chips = (h) => [...h.matchAll(/<span([^>]*\bokf-chip\b[^>]*)>/g)].map((m) => {
  const title = /title="([^"]*)"/.exec(m[1]);
  const kind = /okf-chip--(\w+)/.exec(m[1]);
  return `${kind ? kind[1] : "comment"}:${title ? title[1] : ""}`;
});
const wrappers = (h) => (h.match(/class="okf-comment"/g) || []).length;
const visible = (h) => h.replace(/<!--[\s\S]*?-->/g, "").replace(/\n+/g, "\n").trim();
const out = (label, value) => console.log(label.padEnd(58), typeof value === "string" ? value : JSON.stringify(value));
const L = ["markspec:"];

async function main() {
  console.log("== C1 empty list = no list");
  const mix = [
    "<!-- markspec:begin table -->", "", "Text.", "", "<!-- markspec:end -->", "", "<!-- markspec:end-list -->", "",
    "<!-- a note -->", "", "<!-- TODO: cite -->", "", "<!-- toc -->", "",
    "<!-- THREAD", "Ada (2026-10-16 10:47):", "  first line", "-->", "",
    "Some <!-- COMMENT:t_1:start -->marked words<!-- COMMENT:t_1:end --> here.", "",
    "<!-- COMMENT:t_1:thread", '<comment id="c_1" name="Ada" date="2026-12-03T13:00:00.000Z">', "body", "</comment>", "-->", "",
  ].join("\n");
  const none = await html(mix, undefined);
  const empty = await html(mix, []);
  out("empty list html === no list html", empty === none);
  out("chips with empty list", chips(empty));

  console.log("== C2/C4 table rows, list [markspec:]");
  const rows = {
    "own line x3": "<!-- markspec:begin -->\n\nMiddle.\n\n<!-- markspec:end -->\n\n<!-- markspec:end-list -->\n",
    "in paragraph": "Text <!-- markspec:begin --> in a paragraph <!-- markspec:end --> goes on.\n",
    "heading": "# Title <!-- markspec:x -->\n",
    "list item": "- item <!-- markspec:x -->\n- <!-- markspec:y -->\n",
    "table cell": "| a |\n| - |\n| b <!-- markspec:x --> |\n",
    "blockquote": "> <!-- markspec:x -->\n> quoted <!-- markspec:y -->\n",
    "admonition": "```{note}\n<!-- markspec:x -->\nInside.\n```\n",
    "colon admonition": ":::{note}\n<!-- markspec:x -->\n\nInside <!-- markspec:y -->.\n:::\n",
    "dropdown": ":::{dropdown} T\n<!-- markspec:x -->\nBody.\n:::\n",
    "tab-set": "::::{tab-set}\n:::{tab-item} A\n<!-- markspec:x -->\nBody.\n:::\n::::\n",
    "grid card": "::::{grid}\n:::{grid-item-card} T\n<!-- markspec:x -->\nBody.\n:::\n::::\n",
    "list-table": "```{list-table}\n* - a <!-- markspec:x -->\n  - b\n```\n",
    "footnote": "Text[^1].\n\n[^1]: note <!-- markspec:x -->\n",
    "emphasis": "**bold <!-- markspec:x --> text** and [link <!-- markspec:y -->](a.md)\n",
    "two on one line": "<!-- markspec:begin --> <!-- a note -->\n",
    "several, one listed, in paragraph": "a <!-- markspec:begin --> b <!-- a note --> c\n",
    "multi-line comment": "<!--\nmarkspec:end\n-->\n",
    "no space": "<!--markspec:begin-->\n",
    "before a list": "<!-- markspec:begin -->\n- a\n- b\n<!-- markspec:end-list -->\n",
    "see markspec:begin": "<!-- see markspec:begin -->\n",
    "MarkSpec:begin": "<!-- MarkSpec:begin -->\n",
  };
  for (const [name, source] of Object.entries(rows)) {
    const h = await html(source, L);
    out(name, `chips=${JSON.stringify(chips(h))} wrappers=${wrappers(h)} visibleMarker=${/markspec/i.test(visible(h))}`);
  }
  out("middle paragraph kept", /Middle\./.test(await html(rows["own line x3"], L)));
  const lits = "<!-- markspec:begin -->\n\n<!-- markspec:end -->\n\n<!-- markspec:end-list -->\n";
  out("list [markspec:*]", chips(await html(lits, ["markspec:*"])));
  out("list [markspec:end-list]", chips(await html(lits, ["markspec:end-list"])));

  console.log("== C3 no empty row: markers vs built-in tool comments, same line count; reading and edit data");
  const lines = (a, b, c, d) => ["# Title", "", a, "", "Paragraph one.", b, "", "- a", "- b", "", c, "Paragraph two.", "",
    "| a |", "| - |", "| b |", "", "<!--", d, "-->", "", "```{note}", a, "x", "```", "", "Last <!-- " + d + " --> line.", ""].join("\n");
  const listed = await html(lines("<!-- markspec:begin -->", "<!-- markspec:end -->", "<!-- markspec:begin -->", "markspec:end"), L);
  const tool = await html(lines("<!-- toc -->", "<!-- /toc -->", "<!-- toc -->", "toc"), L);
  out("visible elements and data-line identical", visible(listed) === visible(tool));
  out("data-line attributes", (visible(listed).match(/data-line="\d+"/g) || []).join(" "));

  console.log("== C5 entries TODO, THREAD, COMMENT:");
  const protectedSource = [
    "<!-- TODO: cite -->", "", "<!-- check the TODO list -->", "", "A TODO in prose and an inline <!-- TODO inline --> one.", "",
    "<!-- THREAD", "Ada (2026-10-16 10:47):", "  first line", "-->", "",
    "Some <!-- COMMENT:t_1:start -->marked words<!-- COMMENT:t_1:end --> here.", "",
    "<!-- COMMENT:t_1:thread", '<comment id="c_1" name="Ada" date="2026-12-03T13:00:00.000Z">', "body", "</comment>", "-->", "",
  ].join("\n");
  const P = ["TODO", "THREAD", "COMMENT:"];
  const a = await html(protectedSource, P);
  const b = await html(protectedSource, []);
  out("html identical to empty list", a === b);
  out("chips", chips(a));
  out("extra: entry 'check' on a comment holding the word TODO", `${JSON.stringify(chips(await html("<!-- check the TODO list -->\n", ["TODO"])))} with [TODO]; ${JSON.stringify(chips(await html("<!-- check the TODO list -->\n", ["check"])))} with [check]`);
  out("entry 'Ada' on thread", (await html(protectedSource, ["Ada"])) === b);

  console.log("== C6 built-in tool comments under [markspec:]");
  out("chips", chips(await html("<!-- markdownlint-disable MD013 -->\n\n<!-- prettier-ignore -->\n\n<!-- toc -->\n\n<!-- /toc -->\n\n<!-- cspell:ignore x -->\n\n<!-- vale off -->\n", L)));

  console.log("== C7 code and include (renderPreviewSource)");
  fs.writeFileSync(path.join(dir, "part.md"), "Included.\n\n<!-- markspec:in-include -->\n\n<!-- kept -->\n");
  const c7 = await renderPreviewSource({
    text: "`<!-- markspec:inline -->`\n\n```text\n<!-- markspec:fenced -->\n```\n\n```{include} part.md\n```\n",
    documentPath: path.join(dir, "doc.md"), workspaceRoot: dir, restrictedReads: false, hiddenComments: L,
  }, createNodeFileSystem());
  out("inline code shown", c7.html.includes("markspec:inline"));
  out("fenced code shown", c7.html.includes("markspec:fenced"));
  out("include text shown, include marker chip", `${c7.html.includes("Included.")} ${JSON.stringify(chips(c7.html))}`);

  console.log("== C8 normalization through readPreviewConfiguration");
  for (const value of [undefined, "markspec:", 3, null, { a: 1 }, [1, ""], ["   "], [" markspec: "], [1, "a", null, " b "]]) {
    const section = { get: (key, fallback) => (key === "hiddenComments" && value !== undefined ? value : fallback) };
    out(`value ${JSON.stringify(value)}`, readPreviewConfiguration(section).hiddenComments);
  }
  const norm = (value) => readPreviewConfiguration({ get: (key, fallback) => (key === "hiddenComments" ? value : fallback) }).hiddenComments;
  const two = "<!-- a note -->\n\n<!-- markspec:begin -->\n\n<!-- notebook -->\n";
  out("chips with ['', '  '] normalized", chips(await html(two, norm(["", "  "]))));
  out("chips with [' markspec: '] normalized", chips(await html(two, norm([" markspec: "]))));
  out("chips with ['note '] normalized", chips(await html(two, norm(["note "]))));

  console.log("== C9 caches");
  clearIncrementalRenderCache();
  const big = Array.from({ length: 200 }, (_, i) => `## Section ${i}\n\nSome text of section ${i} with a few words in it.\n\n<!-- markspec:${i} -->\n`).join("\n");
  const r1 = await renderMyst(big, ctx(L));
  out("chunked render", Array.isArray(r1.htmlChunks) ? `yes, ${r1.htmlChunks.length} chunks` : "no");
  out("chips: list", chips(r1.html).length);
  out("chips: then no list", chips((await renderMyst(big, ctx())).html).length);
  out("chips: then list again", chips((await renderMyst(big, ctx(L))).html).length);
  out("chips: then another list [markspec:1]", chips((await renderMyst(big, ctx(["markspec:1"]))).html).length);
  const held = "Held <!-- markspec:held --> page.\n";
  out("placement page: list then none", `${chips(await renderedPage(held, ctx(L))).length} ${chips(await renderedPage(held, ctx())).length}`);

  console.log("== C14 worker thread");
  const renderer = createWorkerRenderer();
  const w = await renderer.render({ text: two, documentPath: path.join(dir, "doc.md"), workspaceRoot: dir, restrictedReads: false, hiddenComments: L });
  out("worker chips", chips(w.html));
  out("worker stats", renderer.stats());
  const w2 = await renderer.render({ text: two, documentPath: path.join(dir, "doc.md"), workspaceRoot: dir, restrictedReads: false });
  out("worker chips, next render without list", chips(w2.html));
  renderer.dispose();
  fs.rmSync(dir, { recursive: true, force: true });
}
main().catch((error) => { console.error(error); process.exit(1); });
