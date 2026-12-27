// Verifier probe of CR 698: what is written when, while the box is open, a diagram is added before the
// picked one inside the same block (a note). Usage: node --import <register-myst-patches> rank-probe.js <worktree>
"use strict";
const path = require("node:path");
const root = process.argv[2];
const load = (p) => require(path.join(root, "out", p));

const { diagramTargetOf } = load("src/core/comments/diagramTarget");
const { readFlowchart } = load("src/core/comments/flowchartSource");
const { readThreadSource } = load("src/core/comments/inFileSource");
const box = load("test/session/boxHarness");

const FLOW = "flowchart LR\n  A[Request] --> B[Review]";
const fence = (body) => "```mermaid\n" + body + "\n```";
const SEQUENCE = fence("sequenceDiagram\n  Alice->>Bob: Hi");
const CHART = fence("flowchart TB\n  X[Out] --> Y[In]");
const source = `# Title\n\n::::{note}\nWords.\n\n${fence(FLOW)}\n::::\n\nAfter.\n`;

(async () => {
  for (const [label, added] of [["sequence diagram added before", SEQUENCE], ["flowchart added before", CHART]]) {
    const line = source.slice(0, source.indexOf("```mermaid")).split("\n").length;
    const target = diagramTargetOf(readFlowchart(FLOW).elements.find((e) => e.text === "[Review]"), 1);
    const b = await box.openBox(source, () => ({ selection: { kind: "block", line, endLine: line + 3 }, target }));
    await box.change(b, source.replace("Words.\n\n", "Words.\n\n" + added + "\n\n"));
    box.render(b);
    const before = b.document.getText();
    await b.s.send("previewCommentCreate", box.createMessage(b), b.preview);
    const after = b.document.getText();
    const answers = box.answers(b.s).map((a) => [a.ok, a.reason]);
    const thread = after === before ? undefined : (await readThreadSource(after)).threads[0];
    console.log(JSON.stringify({ label, answers, changed: after !== before, rank: thread?.target?.diagram, found: thread && !!thread.element }));
  }
})();
