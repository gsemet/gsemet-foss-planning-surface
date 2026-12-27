// Verifier probe of the host side of CR 698, on the compiled code at the head (out/).
// Usage: node host-probe.js <worktree>
"use strict";
const path = require("node:path");
const root = process.argv[2];
const load = (p) => require(path.join(root, "out", p));

const { diagramTargetOf } = load("src/core/comments/diagramTarget");
const { readFlowchart } = load("src/core/comments/flowchartSource");
const { markerText, serializeThreadBlock } = load("src/core/comments/inFileFormat");
const { readThreadSource } = load("src/core/comments/inFileSource");
const { codeTargetAt } = load("src/core/comments/codeTarget");
const { PAGE_TO_HOST_VALIDATORS } = load("src/core/protocol/pageToHost");
const box = load("test/session/boxHarness");
const h = load("test/session/commentHarness");

const FLOW = "flowchart LR\n  A[Request] --> B[Review]\n  B -->|yes| C\n  subgraph g1 [Group one]\n    D\n  end\n  subgraph Two words\n    E --> F\n  end";
const fence = (body = FLOW) => "```mermaid\n" + body + "\n```";
const element = (text, body = FLOW, diagram = 1) => {
  const found = readFlowchart(body).elements.find((e) => e.text === text);
  if (!found) throw new Error("no element " + text + ": " + readFlowchart(body).elements.map((e) => e.text).join(" / "));
  return diagramTargetOf(found, diagram);
};
const figure = (source, fenced, occurrence = "last") => {
  const at = occurrence === "first" ? source.indexOf(fenced) : source.lastIndexOf(fenced);
  const line = source.slice(0, at).split("\n").length;
  return { kind: "block", line, endLine: line + fenced.split("\n").length - 1 };
};
const show = (s) => s.replace(/\r\n/g, "\\r\\n");

async function create(label, source, selection, target, { changed, verbose } = {}) {
  const b = await box.openBox(source, () => ({ selection, target }));
  if (changed !== undefined) { await box.change(b, changed); box.render(b); }
  const before = b.document.getText();
  const applied0 = b.s.store.applied.length;
  await b.s.send("previewCommentCreate", box.createMessage(b), b.preview);
  const after = b.document.getText();
  const answer = box.answers(b.s).map((a) => [a.ok, a.reason]);
  const out = { label, answer, edits: b.s.store.applied.length - applied0 };
  if (after === before) out.document = "unchanged";
  else {
    const t = (await readThreadSource(after)).threads[0];
    out.target = t.target && { diagram: t.target.diagram, element: t.target.element, id: t.target.id, from: t.target.from, to: t.target.to, text: t.target.text, start: t.target.start };
    out.found = !!t.element;
    out.foundName = t.element && (t.element.id ?? `${t.element.from}>${t.element.to}` );
    // every line of the source survives, in order: only lines were added
    const oldLines = before.split("\n"); let i = 0;
    for (const line of after.split("\n")) if (line === oldLines[i]) i += 1;
    out.onlyAdditions = i === oldLines.length;
    if (verbose) out.written = after;
  }
  console.log(JSON.stringify(out, null, verbose ? 1 : 0));
  return after;
}

const MESSAGES = [{ id: "c_1", author: "Ada", createdAt: "2026-12-25T13:00:00Z", body: "Who reviews here?" }];
const wrapped = (inside, target, tail = fence("flowchart TB\n  X[Out] --> Y")) => [
  "# Title", "", markerText("t_1", "start"), "", inside, "", markerText("t_1", "end"), "",
  serializeThreadBlock("t_1", false, MESSAGES, "\n", target), "", tail, "",
].join("\n");

async function move(label, source, target) {
  const { s, document, preview } = box.shown(source);
  await h.postNow(s, preview);
  const posted = h.lastThreads(s)[0];
  await s.send("previewCommentRetarget", { threadId: "t_1", revision: document.revision, target }, preview);
  const strip = (t) => t.replace(/<target [\s\S]*?<\/target>\n/u, "");
  const after = document.getText();
  console.log(JSON.stringify({
    label, posted: { wrapsOneDiagram: posted?.wrapsOneDiagram, target: posted?.target?.kind, retarget: posted?.retarget, orphaned: posted?.orphaned },
    results: h.results(s), changed: after !== source, onlyTarget: strip(after) === strip(source), edits: s.store.applied.length,
  }));
  s.controller.clear(preview);
}

(async () => {
  console.log("=== Create");
  const SOURCE = `# Title\n\n${fence()}\n\nAfter.\n`;
  for (const text of ["[Review]", "-->|yes|", "-->", "[Group one]", "Two words"]) {
    await create(`fence ${text}`, SOURCE, figure(SOURCE, fence()), element(text));
  }
  await create("fence, verbose", SOURCE, figure(SOURCE, fence()), element("[Review]"), { verbose: true });
  const directive = "```{mermaid}\n:caption: One\n:width: 300px\n\n\n" + FLOW + "\n```";
  const other = fence("flowchart TB\n  X --> Y");
  const cases = [
    ["directive with options and blank lines", directive, directive, 1],
    ["colon fence directive", ":::{mermaid}\n" + FLOW + "\n:::", ":::{mermaid}\n" + FLOW + "\n:::", 1],
    ["list item", "- one\n\n" + fence().replace(/^/gm, "  "), fence().replace(/^/gm, "  "), 1],
    ["note", "::::{note}\nHello.\n\n" + fence() + "\n::::", fence(), 1],
    ["second of two in a note", "::::{note}\n" + other + "\n\n" + fence() + "\n::::", fence(), 2],
    ["second of two in a list item", "- one\n\n" + other.replace(/^/gm, "  ") + "\n\n" + fence().replace(/^/gm, "  "), fence().replace(/^/gm, "  "), 2],
    ["quote", fence().replace(/^/gm, "> "), fence().replace(/^/gm, "> "), 1],
    ["sequence then flowchart in a note", "::::{note}\n" + fence("sequenceDiagram\n  A->>B: hi") + "\n\n" + fence() + "\n::::", fence(), 2],
  ];
  for (const [label, block, aimed, rank] of cases) {
    const source = `# Title\n\n${block}\n\nAfter.\n`;
    await create(label, source, figure(source, aimed), element("[Review]", FLOW, rank));
  }
  const crlf = SOURCE.replace(/\n/g, "\r\n");
  await create("CRLF document", crlf, figure(SOURCE, fence()), element("[Review]"));

  console.log("=== Stale: the document changed while the box was open");
  const sel = figure(SOURCE, fence());
  const stale = async (label, text, changed, rank = 1, source = SOURCE, selection = sel, body = FLOW) =>
    create(label, source, selection, element(text, body, rank), { changed });
  await stale("lines added above", "[Review]", SOURCE.replace("# Title", "# Title\n\nNew words.\n\nMore."));
  await stale("another line of the diagram changed", "[Review]", SOURCE.replace("B -->|yes| C", "B -->|no| C"));
  await stale("its own text changed", "[Review]", SOURCE.replace("[Review]", "[Check]"));
  await stale("only its id", "[Review]", SOURCE.replace("B[Review]", "X[Review]"));
  await stale("end of a labelled arrow (to)", "-->|yes|", SOURCE.replace("|yes| C", "|yes| Z"));
  await stale("end of a labelled arrow (from)", "-->|yes|", SOURCE.replace("B -->|yes|", "Z -->|yes|"));
  await stale("end of a plain arrow", "-->", SOURCE.replace("A[Request] -->", "Z[Request] -->"));
  await stale("subgraph without id retitled", "Two words", SOURCE.replace("subgraph Two words", "subgraph Three words"));
  await stale("subgraph without id, line added above", "Two words", SOURCE.replace("# Title", "# Title\n\nNew."));
  await stale("diagram removed", "[Review]", "# Title\n\nAfter.\n");
  for (const [label, block, aimed] of [
    ["list item with two, edit above, second picked", "- one\n\n" + other.replace(/^/gm, "  ") + "\n\n" + fence().replace(/^/gm, "  "), fence().replace(/^/gm, "  ")],
    ["note with two, edit above, second picked", "::::{note}\n" + other + "\n\n" + fence() + "\n::::", fence()],
    ["list item with two IDENTICAL, edit above, second picked", "- one\n\n" + fence().replace(/^/gm, "  ") + "\n\n" + fence().replace(/^/gm, "  "), fence().replace(/^/gm, "  ")],
    ["directive with options, edit above", directive, directive],
  ]) {
    const source = `# Title\n\n${block}\n\nAfter.\n`;
    const rank = label.includes("two") ? 2 : 1;
    await create(label, source, figure(source, aimed), element("[Review]", FLOW, rank), { changed: source.replace("# Title", "# Title\n\nNew words."), verbose: false });
  }

  console.log("=== Set target");
  const aim = element("[Group one]");
  const lost = { ...element("[Review]"), id: "Z", text: "[Gone]" };
  await move("found target moved", wrapped(fence(), element("[Review]")), aim);
  await move("lost target replaced", wrapped(fence(), lost), aim);
  await move("whole-diagram thread narrowed", wrapped(fence()), aim);
  await move("whole-diagram thread around a directive", wrapped(directive), aim);
  await move("diagram thread around a note with code", wrapped("::::{note}\n" + fence() + "\n\n```py\nx = 1\n```\n::::", lost), aim);
  await move("refused: code target", wrapped("```py\nx = 1\n```\n\n" + fence(), codeTargetAt("x = 1", 1, 0, 1)), aim);
  const picture = { kind: "image", image: 1, src: "a.png", frames: [{ x: 1, y: 1, width: 9, height: 9 }] };
  await move("refused: picture target", wrapped("![A](a.png)\n\n" + fence(), picture), aim);
  await move("refused: picture target, note holding picture and diagram", wrapped("::::{note}\n![A](a.png)\n\n" + fence() + "\n::::", picture), aim);
  await move("refused: no target, paragraph + diagram", wrapped("Words.\n\n" + fence()), aim);
  await move("refused: no target, two diagrams", wrapped(fence() + "\n\n" + fence("flowchart TB\n  P --> Q")), aim);
  await move("refused: no target, note with words and diagram", wrapped("::::{note}\nWords.\n\n" + fence() + "\n::::"), aim);
  await move("refused: no target, list with words and diagram", wrapped("- Words.\n\n" + fence().replace(/^/gm, "  ")), aim);
  await move("no target, note holding only the diagram", wrapped("::::{note}\n" + fence() + "\n::::"), aim);
  await move("refused: no target, picture only", wrapped("![A](a.png)"), aim);
  await move("refused: no target, code only", wrapped("```py\nx = 1\n```"), aim);
  const textThread = ["# Title", "", `${markerText("t_1", "start")}Some words${markerText("t_1", "end")} here.`, "", fence(), "",
    serializeThreadBlock("t_1", false, MESSAGES, "\n"), ""].join("\n");
  await move("refused: text thread", textThread, aim);
  const textAround = ["# Title", "", `Some ${markerText("t_1", "start")}words.`, "", fence(), "", `More${markerText("t_1", "end")} words.`, "",
    serializeThreadBlock("t_1", false, MESSAGES, "\n"), ""].join("\n");
  await move("refused: text thread spanning a diagram", textAround, aim);
  await move("refused: diagram outside the markers", wrapped(fence(), aim), element("[Out]", "flowchart TB\n  X[Out] --> Y", 2));
  await move("refused: element not there", wrapped(fence(), aim), { ...aim, id: "Z" });
  await move("refused: other positions", wrapped(fence(), aim), { ...element("[Review]"), start: { line: 2, column: 1 } });
  await move("refused: sequence diagram", wrapped(fence("sequenceDiagram\n  A->>B: hi")), element("[Review]"));

  console.log("=== Messages (C6)");
  const base = { type: "previewCommentCreate", documentId: "doc", revision: 1, requestId: 1, selection: { kind: "block", line: 3, endLine: 6 }, body: "Q" };
  const good = {
    box: element("[Review]"), arrow: element("-->|yes|"), "arrow no label": element("-->"),
    subgraph: element("[Group one]"), "subgraph without id": element("Two words"),
  };
  const bad = {
    "box without id": { ...good.box, id: undefined }, "unknown element": { ...good.box, element: "node" },
    "rank 0": { ...good.box, diagram: 0 }, "arrow without to": { ...good.arrow, to: undefined },
    "arrow with id": { ...good.arrow, id: "x" }, "no text": { ...good.box, text: "" },
    "no start": { ...good.box, start: undefined }, "column 0": { ...good.box, start: { line: 2, column: 0 } },
    "rank string": { ...good.box, diagram: "1" },
  };
  const accepts = (target) => ({
    create: PAGE_TO_HOST_VALIDATORS.previewCommentCreate({ ...base, target }),
    retarget: PAGE_TO_HOST_VALIDATORS.previewCommentRetarget({ ...base, type: "previewCommentRetarget", threadId: "t_1", target }),
    locate: PAGE_TO_HOST_VALIDATORS.previewCommentBoxLocate({ ...base, type: "previewCommentBoxLocate", boxId: "box-1", target }),
  });
  for (const [name, target] of Object.entries(good)) console.log("valid", name, JSON.stringify(accepts(target)));
  for (const [name, target] of Object.entries(bad)) console.log("malformed", name, JSON.stringify(accepts(target)));
  process.exit(0);
})().catch((error) => { console.error(error); process.exit(1); });
