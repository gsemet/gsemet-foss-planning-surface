"""Writes harness-top.cjs: harness.cjs plus the scenario `tops`, a removed top-level {include}.

Usage: python -I sbs-top.py   (reads and writes next to this file; harness.cjs is not changed)
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCENARIO = r'''
  // A top-level {include} removed since the last commit: other contents of the included document.
  async tops(browser) {
    const directive = "```{include} chapters/review.md\n```\n";
    const fence = "```plantuml\n@startuml\n!include roles.puml\nAuthor -> Editor : submit\n@enduml\n```\n";
    const umlFile = "```{uml} flow.puml\n```\n";
    const shapes = {
      "uml-file": { block: directive, inner: umlFile },
      "in-note": { block: directive, inner: ":::{note}\n" + fence + ":::\n" },
      "in-list": { block: directive, inner: "- Step:\n\n  ```plantuml\n  @startuml\n  !include roles.puml\n  Author -> Editor : submit\n  @enduml\n  ```\n" },
      "in-quote": { block: directive, inner: "> ```{uml} flow.puml\n> ```\n" },
      "in-dropdown": { block: directive, inner: "::::{dropdown} More\n" + fence + "::::\n" },
      "in-tabs": { block: directive, inner: "::::{tab-set}\n:::{tab-item} One\n" + fence + ":::\n::::\n" },
      "with-paragraph": { block: "An old sentence that goes too.\n\n" + directive, inner: fence },
      "replaced": { block: directive, inner: fence, instead: "A new sentence takes the place of the chapter.\n" },
    };
    const kept = "\n## Kept\n\n```plantuml\n@startuml\nBob -> Alice : hello\n@enduml\n```\n";
    const lead = "# Handbook\n\nThe review step is written in a chapter of its own.\n";
    for (const [shape, { block, inner, instead }] of Object.entries(shapes)) {
      say(`== top ${shape}`);
      const before = lead + "\n" + block + kept;
      const after = lead + (instead ? "\n" + instead : "") + kept;
      const files = {
        ...includedCase,
        "docs/handbook.md": before,
        "docs/chapters/review.md": "## Review step\n\n" + inner,
        "docs/chapters/flow.puml": "@startuml\n!include roles.puml\nAuthor -> Editor : submit\n@enduml\n",
      };
      const p = await open(browser, `t-${shape}`, files, "docs/handbook.md", { headText: before });
      try {
        // Control: with the include in place, the page holds the included diagram.
        await p.render();
        await sleep(1500);
        const control = await p.page.evaluate(() => window.document.querySelectorAll("#sphinx-myst-preview-content [data-sphinx-preview-included] .myst-plantuml-diagram, #sphinx-myst-preview-content .myst-plantuml-diagram[data-sphinx-preview-included]").length);
        await p.edit(p.document, after);
        await p.render();
        await p.page.evaluate(() => window.document.querySelector("[data-sphinx-preview-sbs-toggle]").click());
        await sleep(4000);
        const seen = await p.page.evaluate(() => ({
          cards: [...window.document.querySelectorAll("[data-okf-sbs-card]")].map((card) => ({
            kind: card.getAttribute("data-okf-sbs-card"),
            diagrams: card.querySelectorAll(".myst-plantuml-diagram").length,
            text: card.textContent.replace(/\s+/g, " ").trim().slice(0, 160),
          })),
        }));
        say(`    included diagrams before the removal: ${control}`);
        say("    cards: " + JSON.stringify(seen.cards));
        check(`top ${shape}: no diagram in the comparison`, control > 0 && seen.cards.every((card) => card.diagrams === 0), seen.cards);
      } finally {
        await p.close();
      }
    }
  },
'''
source = (HERE / "harness.cjs").read_text(encoding="utf-8")
marker = "const scenarios = {\n"
assert source.count(marker) == 1
(HERE / "harness-top.cjs").write_text(source.replace(marker, marker + SCENARIO), encoding="utf-8", newline="\n")
print("written")
