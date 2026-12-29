// CR-731 description pass: proof for facts the posted PR text states. Run with --experimental-transform-types.
"use strict";
const WT = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-731";
const BASE = __dirname + "/../scratch/base-readers";
const { readDiagram } = require(`${WT}/out/src/core/comments/readDiagram.js`);
const { readFlowchart } = require(`${BASE}/flowchartSource.ts`);
const { chromium } = require(`${WT}/node_modules/playwright-core`);
const L = (...lines) => lines.join("\n");
const listed = (chart) => chart ? chart.elements.map((e) => `${e.element} ${e.id ?? `${e.from}>${e.to}`} ${JSON.stringify(e.text)} ${e.start.line}:${e.start.column}-${e.end.line}:${e.end.column}`) : "none";
const CASES = {
  flowDirection: L("flowchart TD", "  A --> direction", "  LR --> B", "  C --> D"),
  exampleLine4: L("sequenceDiagram", "  participant Alice", "  participant Bob", "  Alice->>Bob: Hello"),
  stateAt: L("stateDiagram-v2", "  A --> B", "  A@{ shape: rect }"),
  boxFrame: L("sequenceDiagram", "  box Aqua Team A", "  participant A", "  end", "  A->>A: x"),
  compositeColon: L("stateDiagram-v2", "  state P {", "    A", "    : waiting", "  }"),
  compositeArrow: L("stateDiagram-v2", "  state P {", "    A --> B", "    : done", "  }"),
  compositeState: L("stateDiagram-v2", "  state P {", "    state", "    Q {", "      A --> B", "    }", "  }"),
  compositeAs: L("stateDiagram-v2", "  state P {", "    state \"Long\"", "    as S", "    S --> B", "  }"),
};
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.setContent("<div id=host></div>");
  await page.addScriptTag({ path: `${WT}/node_modules/mermaid/dist/mermaid.min.js` });
  let n = 0;
  const drawn = (source) => page.evaluate(async ([source, id]) => {
    mermaid.initialize({ startOnLoad: false });
    try {
      const { svg } = await mermaid.render(id, source);
      const host = document.getElementById("host");
      host.innerHTML = svg;
      return [...host.querySelectorAll("g.node, g.cluster, g.statediagram-cluster, g.edge, path.transition, path.flowchart-link, g.box, [data-et]")]
        .map((e) => e.getAttribute("data-id") ?? e.getAttribute("class")).filter((v, i, a) => a.indexOf(v) === i);
    } catch (error) { return `syntax error: ${error.message.split("\n")[0]}`; }
  }, [source, `d${n++}`]);
  for (const [name, source] of Object.entries(CASES)) {
    console.log(`== ${name} ${JSON.stringify(source)}`);
    console.log("head", JSON.stringify(listed(readDiagram(source))));
    console.log("base", JSON.stringify(listed(readFlowchart(source))));
    console.log("drawn", JSON.stringify(await drawn(source)));
  }
  await browser.close();
})();
