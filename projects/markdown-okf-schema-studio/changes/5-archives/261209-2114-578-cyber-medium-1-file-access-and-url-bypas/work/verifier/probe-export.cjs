// Verifier probe: node probe-export.cjs <worktree>. Which URL attributes survive the HTML export.
const path = require("node:path");
const { buildHtmlExport } = require(path.join(process.argv[2], "out/src/core/export/htmlExport.js"));
const mk = (c) => ({ contentHtml: `<main id="sphinx-myst-preview-content">${c}</main>`, rootAttributes: { "data-sphinx-preview-theme": "2", "data-sphinx-preview-width": "fixed" }, tokens: {}, mathStyles: "", shownTabs: [] });
const cases = {
  "tab": '<a href="java&#x09;script:alert(1)">x</a>',
  "LF+CR mixed case": '<a href="Ja&#x0A;vaS&#x0D;cript:alert(1)">x</a>',
  "leading NUL-ish 0x01": '<a href="&#x01;javascript:alert(1)">x</a>',
  "leading 0x1F + spaces": '<a href="&#x1F;  javascript:alert(1)">x</a>',
  "leading VT 0x0B": '<a href="&#x0B;javascript:alert(1)">x</a>',
  "leading nbsp": '<a href="&#xA0;javascript:alert(1)">x</a>',
  "plain": '<a href="javascript:alert(1)">x</a>',
  "svg set to": '<svg><a><set attributeName="href" to="javascript:alert(1)"/></a></svg>',
  "svg animate values": '<svg><a><animate attributeName="href" values="a;javascript:alert(1)"/></a></svg>',
  "svg animate from/by": '<svg><a><animate attributeName="href" from="java&#x09;script:1" by="javascript:2"/></a></svg>',
  "svg xlink:href": '<svg><a xlink:href="java&#x09;script:alert(1)"><text>t</text></a></svg>',
  "data: img (kept?)": '<img src="data:image/png;base64,AAAA" alt="">',
  "https link": '<a href="https://example.com/a?b=c">k</a>',
  "javascript word in text/title": '<a href="https://example.com/" title="javascript: is a word">k</a>',
  "values 0;1": '<svg><animate attributeName="opacity" values="0;1"/></svg>',
  "form action": '<form action="java&#x09;script:alert(1)"><button formaction="java&#x0A;script:1">b</button></form>',
};
for (const [name, html] of Object.entries(cases)) {
  const out = buildHtmlExport(mk(html), { stem: "n", maxContentWidth: 900, imageData: () => undefined }).html;
  const body = out.slice(out.indexOf("<main"));
  console.log(name.padEnd(34), /javascript|java\s*script/i.test(body) ? "STILL HAS javascript" : "clean", "|", body.replace(/<\/?main[^>]*>/g, "").slice(0, 110));
}
