const path = require("node:path");
const { renderMyst } = require(path.resolve("out/src/core/render/mystRenderer"));
const F = "```py\nk1\n```";
const G = "```py\nk2\n```";
const cases = {
  blockBreak: "x\n\n+++\n\n```\nk1\n```\n\n```\nk2\n```\n\n+++\n\n```\nk3\n```",
  detailsMarked: "<details>\n<summary>s</summary>\n\n```\nk1\n```\n\n<!-- COMMENT:t_1:start -->\n\n```\nk2\n```\n\n<!-- COMMENT:t_1:end -->\n\n</details>",
  divMarked: "<div>\n\n```\nk1\n```\n\n<!-- COMMENT:t_1:start -->\n\n```\nk2\n```\n\n<!-- COMMENT:t_1:end -->\n\n</div>",
  quoteTag: "<blockquote>\n\n```\nk1\n```\n\n</blockquote>",
  span: "<span>\n\n```\nk1\n```\n\n```\nk2\n```\n\n</span>",
  tableTag: "<table><tr><td>\n\n```\nk1\n```\n\n</td></tr></table>",
  section: "<section>\n\n```\nk1\n```\n\n```\nk2\n```\n\n</section>",
  defList: "T\n: ```\n  k1\n  ```",
};
(async () => {
  for (const [name, source] of Object.entries(cases)) {
    const { html } = await renderMyst(source + "\n");
    console.log(`=== ${name}\n${html.replace(/<span class="[^"]*">|<\/span>/g, "").trim()}`);
  }
})();
