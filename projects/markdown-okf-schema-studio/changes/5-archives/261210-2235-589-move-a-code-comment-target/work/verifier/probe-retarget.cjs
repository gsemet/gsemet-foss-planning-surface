// Verifier probe (CR-589): what the host classifies and posts for each marker location,
// and what planCodeRetarget writes or refuses. Read-only: it only loads the compiled out/ of the
// worktree given as the first argument.
const path = require("node:path");
const wt = process.argv[2];
const core = (name) => require(path.join(wt, "out/src/core/comments", name));
const { readThreadSource } = core("inFileSource.js");
const { markerText, serializeThreadBlock } = core("inFileFormat.js");
const { codeTargetAt } = core("codeTarget.js");
const { applyTextEdits } = require(path.join(wt, "out/src/core/edits/textEdit.js"));
const { postedDocumentThreads, planCodeRetarget } = require(path.join(wt, "out/src/session/features/documentComments.js"));

const CODE = "first = 1\nanswer = 42";
const MESSAGES = [{ id: "c_1", author: "Ada", createdAt: "2026-12-10T10:00:00Z", body: "why?" }];
const FENCE = "```";
const fence = `${FENCE}py\n${CODE}\n${FENCE}`;
const indent = (text, by) => text.split("\n").map((line) => by + line).join("\n");
const start = markerText("t_1", "start");
const end = markerText("t_1", "end");
const around = (content) => ["# T", "", start, "", content, "", end, ""];
const inside = {
  list: ["- item", "", indent([start, "", fence, "", end].join("\n"), "  ")].join("\n"),
  admonition: [":::{note}", start, "", fence, "", end, ":::"].join("\n"),
  quote: indent([start, "", fence, "", end].join("\n"), "> "),
  card: [":::{card}", start, "", fence, "", end, ":::"].join("\n"),
  tab: ["::::{tab-set}", ":::{tab-item} A", start, "", fence, "", end, ":::", "::::"].join("\n"),
  figure: [":::{figure}", start, "", fence, "", end, ":::"].join("\n"),
};
const containers = {
  list: `- item\n\n${indent(fence, "  ")}`,
  admonition: `:::{note}\n${fence}\n:::`,
  quote: indent(fence, "> "),
  card: `:::{card}\n${fence}\n:::`,
  tab: `::::{tab-set}\n:::{tab-item} A\n${fence}\n:::\n::::`,
  figure: `:::{figure}\n${fence}\n:::`,
};

const cases = [["around the code block", around(fence).join("\n")], ["+++ section", ["a", "", "+++", "", ...around(fence)].join("\n")]];
for (const [name, text] of Object.entries(inside)) cases.push([`inside ${name}, around the code`, ["# T", "", text, ""].join("\n")]);
for (const [name, text] of Object.entries(containers)) cases.push([`around ${name} holding code`, around(text).join("\n")]);
cases.push(["inside a line of text", `# T\n\nsome ${start}words${end} here\n\n${fence}\n`]);

(async () => {
  const old = codeTargetAt(CODE, 1, 0, 5);
  const aim = codeTargetAt(CODE, 1, 10, 16);
  for (const eol of ["\n", "\r\n"]) {
    console.log(`line ending ${JSON.stringify(eol)}`);
    for (const [name, body] of cases) {
      const row = [];
      for (const [label, target] of [["target", old], ["no target", undefined]]) {
        const lf = `${body}\n${serializeThreadBlock("t_1", false, MESSAGES, "\n", target)}\n`;
        const source = lf.split("\n").join(eol);
        const read = (await readThreadSource(source)).threads.find((thread) => thread.id === "t_1");
        const [posted] = await postedDocumentThreads(source);
        const planned = await planCodeRetarget(source, "t_1", aim);
        let write = planned.refused ? `refused "${planned.refused}"` : "written";
        if (planned.edits) {
          const after = applyTextEdits(source, planned.edits);
          const expected = `${body}\n${serializeThreadBlock("t_1", false, MESSAGES, "\n", aim)}\n`.split("\n").join(eol);
          write = after === expected ? "written, only <target> differs" : "WRITTEN, DOCUMENT DIFFERS";
        }
        row.push(`${label}: reason=${read.reason ?? "-"} retarget=${read.retarget ?? "-"} posted=${posted.retarget ?? "-"} ${write}`);
      }
      console.log(`  ${name}\n    ${row.join("\n    ")}`);
    }
  }
})();
