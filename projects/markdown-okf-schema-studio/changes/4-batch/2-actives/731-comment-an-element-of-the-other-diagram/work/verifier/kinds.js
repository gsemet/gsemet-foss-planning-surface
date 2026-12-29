// CR-731 Verifier's probe, third part: every other diagram kind offers nothing (C11). Run: node kinds.js
"use strict";
const fs = require("node:fs");
const { test } = require("node:test");
const P = require("./probe.js");
const { HOVER, PICKED, COMMENT, settle, click, escape, withStudio } = P;
const WT = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-731";
const out = (...a) => console.log(...a);
const VEGA = ["```vega-lite", JSON.stringify({ data: { values: [{ a: "x", b: 3 }, { a: "y", b: 5 }] }, mark: "bar", width: 300, height: 120, encoding: { x: { field: "a", type: "nominal" }, y: { field: "b", type: "quantitative" } } }), "```"].join("\n");
const fixtureFence = (file, kind) => kind === "vega-lite" ? VEGA : fs.readFileSync(`${WT}/test/visual/fixtures/${file}`, "utf8").replace(/\r\n/g, "\n")
  .match(new RegExp("^```" + kind + "\\n[\\s\\S]*?\\n```$", "m"))[0];

test("kinds", { timeout: 600000 }, async (t) => {
  const kinds = [["plantuml", "48-plantuml-builtin.md"], ["vega-lite", "104-diagram-files.md"], ["excalidraw", "100-excalidraw.md"], ["drawio", "102-drawio.md"]];
  const doc = ["# Other kinds", "", "## control", "", "```mermaid", "sequenceDiagram", "  A->>B: Hello", "```", "",
    ...kinds.flatMap(([kind, file]) => [`## ${kind}`, "", fixtureFence(file, kind), ""]), "End.", ""].join("\n");
  await withStudio(t, doc, {}, 1, "light", async (page, frame) => {
    await frame.waitForTimeout(15000);
    const blocks = await frame.evaluate(() => Array.from(document.querySelectorAll(".myst-diagram"), (d) => ({
      classes: d.className, state: d.getAttribute("data-render-state"), drawn: d.querySelectorAll("img, svg, canvas").length })));
    out("diagrams:", JSON.stringify(blocks));
    for (let rank = 0; rank < blocks.length; rank += 1) {
      await frame.evaluate((at) => { document.querySelectorAll(".myst-diagram")[at].scrollIntoView({ block: "start" }); window.scrollBy(0, -100); }, rank);
      await settle(frame);
      const r = await frame.evaluate((at) => { const b = document.querySelectorAll(".myst-diagram")[at].getBoundingClientRect();
        return { left: b.left, top: b.top, width: b.width, height: Math.min(b.height, window.innerHeight - b.top - 10) }; }, rank);
      let clicks = 0, offered = 0;
      for (let x = 1; x < 8; x += 1) for (let y = 1; y < 8; y += 1) {
        await click(page, frame, { x: r.left + r.width * x / 8, y: r.top + r.height * y / 8 });
        clicks += 1;
        if (await frame.locator(`${HOVER}, ${PICKED}, ${COMMENT}`).count()) { offered += 1; await escape(frame); }
      }
      out(`${rank === 0 ? "control (mermaid sequence)" : kinds[rank - 1][0]}: size ${Math.round(r.width)}x${Math.round(r.height)} clicks ${clicks} offered ${offered}`);
    }
  });
});
