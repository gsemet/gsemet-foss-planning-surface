// Round 9: an image, an autolink or a URL alone in its block, in each container.
"use strict";
const forms = { image: ["![alt](a.png)", "alt"], linked: ["[![alt](a.png)](b.md)", "alt"], auto: ["<https://example.com/x>", "example"], bare: ["https://example.com/x", "example"], img: ["<img src=\"a.png\" alt=\"alt\">", "alt"], diagram: ["![alt](d.mmd)", "alt"] };
const cases = [];
for (const [kind, [whole, mid]] of Object.entries(forms)) {
  const places = {
    top: `Intro.\n\n${whole}\n\nAfter.\n`,
    first: `${whole}\n\nAfter.\n`,
    "item only": `- ${whole}\n`,
    "item second": `- one\n- ${whole}\n`,
    "item two paragraphs": `- ${whole}\n\n  more\n`,
    quote: `Intro.\n\n> ${whole}\n`,
    note: `Intro.\n\n:::{note}\n${whole}\n:::\n`,
    alert: `Intro.\n\n> [!NOTE]\n> ${whole}\n`,
    "definition": `Term\n: ${whole}\n`,
    footnote: `x[^1]\n\n[^1]: ${whole}\n`,
    cell: `Intro.\n\n| a | b |\n| --- | --- |\n| ${whole} | z |\n`,
    "second paragraph": `- one\n\n  ${whole}\n`,
  };
  for (const [where, source] of Object.entries(places)) cases.push({ name: `lone ${kind} ${where}`, source, from: mid });
}
module.exports = cases;
