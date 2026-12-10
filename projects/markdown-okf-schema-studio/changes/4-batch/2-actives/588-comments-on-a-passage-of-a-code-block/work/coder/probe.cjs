const path = require("node:path");
const { renderMyst } = require(path.resolve("out/src/core/render/mystRenderer"));
const F = "```py\nk1\n```";
const G = "```py\nk2\n```";
const cases = {
  div: `<div>\n\n${F}\n\n${G}\n\n</div>`,
  divAdm: `<div>\n\n:::{note}\n${F}\n\n${G}\n:::\n\n</div>`,
  unclosed: `<div>\n\n${F}\n\n${G}`,
  admonition: `:::{note}\n${F}\n\n${G}\n:::`,
  list: "- a\n\n  ```\n  k1\n  ```\n\n- b\n\n  ```\n  k2\n  ```",
  github: "> [!NOTE]\n> ```\n> k1\n> ```",
  quote: "> ```\n> k1\n> ```\n>\n> ```\n> k2\n> ```",
  grid: "::::{grid} 2\n:::{grid-item-card} T\n```\nk1\n```\n^^^\n```\nk2\n```\n:::\n:::{grid-item}\n```\nk3\n```\n:::\n::::",
  card: `:::{card} Title\n${F}\n\n${G}\n:::`,
  tabs: "::::{tab-set}\n:::{tab-item} A\n```\nk1\n```\n:::\n:::{tab-item} B\n```\nk2\n```\n:::\n::::",
  version: "```{versionadded} 1.0\n~~~\nk1\n~~~\n\n~~~\nk2\n~~~\n```",
  details: `<details>\n<summary>s</summary>\n${F}\n${G}\n</details>`,
  detailsBlocks: `<details>\n<summary>s</summary>\n\n${F}\n\n${G}\n\n</details>`,
  table: ":::{list-table}\n* - ```\n    k1\n    ```\n  - ```\n    k2\n    ```\n:::",
  unknown: "````{no-such-directive}\n```\nhidden\n```\n````\n\n```\nk1\n```",
  heading: `# H\n\n${F}\n\n## I\n\n${G}`,
  directives: "```{code-block} python\n:caption: c\n\nk1\n```",
  dropdown: `:::{dropdown} T\n${F}\n\n${G}\n:::`,
  svgBad: "```svg\nk1\n```",
};
(async () => {
  for (const [name, source] of Object.entries(cases)) {
    const { html } = await renderMyst(source + "\n");
    console.log(`=== ${name}\n${html.replace(/<span class="[^"]*">|<\/span>/g, "").trim()}`);
  }
})();
