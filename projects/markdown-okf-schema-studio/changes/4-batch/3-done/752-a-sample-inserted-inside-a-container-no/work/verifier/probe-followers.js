// C7 widened: a block with another construct directly under it (no blank line), caret in the first block.
// "renders" = the HTML with the sample equals the HTML without it plus the sample block somewhere between
// top-level content (nothing of the old content changes). Base and head.
const { base, head, parse, place } = require("./lib");
const { renderMyst } = head.m("core/render/mystRenderer");
const html = async (s) => (await renderMyst(s)).html.replace(/ data-(?:okf-footnote-|end-|okf-label-)?line="\d+"/g, "").replace(/\n+/g, "\n");
const BLOCKS = [["list", "- a‸a"], ["quote", "> a‸a"], ["table", "| a |\n| - |\n| b‸b |"], ["definition list", "Term\n: de‸f"], ["footnote", "[^1]: n‸n"]];
const FOLLOWERS = ["(x)=\n\nZed.", "(x)=\n# Head", "(x)=\nZed.", "$$\ny\n$$\n\nZed.", "+++\n\nZed.", "***\n\nZed.", "```\nc\n```", "# Head", "<div>x</div>"];
(async () => {
  for (const [name, block] of BLOCKS) {
    for (const follower of FOLLOWERS) {
      const marked = `${block}\n${follower}\n` + (name === "footnote" ? "\nx[^1]\n" : "");
      const { value, start } = parse(marked);
      const without = await html(value);
      const sample = (await html(head.apply("mermaid", "", 0, 0).result)).trim();
      const same = async (side) => (await html(side.apply("mermaid", value, start, start).result)).replace(sample, "").replace(/\n+/g, "\n").trim() === without.trim();
      const h = await same(head), b = await same(base);
      if (!h) console.log(`${name} + ${JSON.stringify(follower)}: head changes the old content (base ${b ? "keeps it" : "changes it"})\n  head -> ${place(head, "mermaid", undefined, marked)}`);
    }
  }
  console.log("done");
})();
