const t = (text, n, at) => ({ t: text, n, at });
const cases = [];
const B = {
  "div then words": "<div>x</div>\nhello world",
  "br then words": "<br>\nhello world",
  "img then div": "<img src=\"a.png\">\n<div>hello world</div>",
  "div around p": "<div>\n<p>hello world</p>\n<p>more</p>\n</div>",
  "two divs": "<div>hello</div>\n<div>world</div>",
  "details": "<details>\n<summary>hello</summary>\nworld\n</details>",
  "table": "<table><tr><td>hello world</td></tr></table>",
  "ul": "<ul>\n<li>hello world</li>\n</ul>",
};
for (const [kind, block] of Object.entries(B)) {
  cases.push({ name: kind, source: `Intro text.\n\n${block}\n\nAfter words.\n`, from: t("hello"), to: t("world") });
}
module.exports = cases;
