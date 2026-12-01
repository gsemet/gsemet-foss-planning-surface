"""Writes harness-nested.cjs: harness.cjs plus the scenario `nested`, an {include} inside another block.

Usage: python -I sbs-nested.py   (reads and writes next to this file; harness.cjs is not changed)
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCENARIO = r'''
  // An {include} at the top level or inside another block, removed (with that block) since the last commit.
  async nested(browser) {
    const directive = "```{include} chapters/review.md\n```\n";
    const shapes = {
      top: directive,
      note: ":::{note}\n" + directive + ":::\n",
      list: "- The review step:\n\n  ```{include} chapters/review.md\n  ```\n",
      quote: "> ```{include} chapters/review.md\n> ```\n",
    };
    const kept = "\n## Kept\n\n```plantuml\n@startuml\nBob -> Alice : hello\n@enduml\n```\n";
    const lead = "# Handbook\n\nThe review step is written in a chapter of its own.\n";
    for (const [shape, block] of Object.entries(shapes)) for (const seen of [false, true]) {
      say(`== nested ${shape}: ${seen ? "the preview was open before the removal" : "the preview opened after the removal"}`);
      const before = lead + "\n" + block + kept;
      const after = lead + kept;
      const p = await open(browser, `n-${shape}-${seen ? "s" : "u"}`, { ...includedCase, "docs/handbook.md": seen ? before : after }, "docs/handbook.md", { headText: before });
      try {
        await p.render();
        if (seen) {
          await p.edit(p.document, after);
          await p.render();
        }
        const mark = p.inbound.length;
        await p.page.evaluate(() => window.document.querySelector("[data-sphinx-preview-sbs-toggle]").click());
        await sleep(4000);
        say("    cards: " + JSON.stringify(await p.page.evaluate(() => [...window.document.querySelectorAll("[data-okf-sbs-card]")].map((card) => ({
          kind: card.getAttribute("data-okf-sbs-card"),
          diagramsOfLastCommit: card.querySelectorAll("[data-okf-sbs-side='base'] .myst-plantuml-diagram").length,
          visible: card.getBoundingClientRect().height > 0,
        })))));
        await p.page.evaluate(() => {
          window.document.body.classList.replace("vscode-light", "vscode-dark");
          window.document.body.style.setProperty("--vscode-editor-background", "#1f1f1f");
          window.document.body.style.backgroundColor = "#1f1f1f";
        });
        await p.page.waitForFunction(() => [...window.document.querySelectorAll(".myst-plantuml-diagram")].every((d) => d.hasAttribute("data-render-state")), undefined, { timeout: 60_000 })
          .catch((error) => say("    cards not drawn after a theme switch: " + error.message.split("\n")[0]));
        await sleep(2000);
        say("    after a theme switch:");
        p.showFigures(await p.figures());
        say("    include exchanges: " + JSON.stringify(p.exchanges(mark)));
        await p.page.screenshot({ path: path.join(outRoot, `nested-${shape}-${seen ? "s" : "u"}.png`) });
      } finally {
        await p.close();
      }
    }
  },
'''
source = (HERE / "harness.cjs").read_text(encoding="utf-8")
marker = "const scenarios = {\n"
assert source.count(marker) == 1
(HERE / "harness-nested.cjs").write_text(source.replace(marker, marker + SCENARIO), encoding="utf-8", newline="\n")
print("written")
