// What the page holds for the item with an HTML comment line.
const path = require("node:path");
const root = path.resolve(process.argv[2]);
const { renderPage } = require(path.join(root, "out/test/core/mapping/rawCopyFrames.js"));
const { renderMyst } = require(path.join(root, "out/src/core/render/mystRenderer.js"));
(async () => {
  const source = "- alpha\n  <!-- bravo -->\n  charlie\n- delta\n";
  console.log(JSON.stringify((await renderMyst(source)).html));
  const page = await renderPage(source);
  const visit = (node) => { if (node.nodeName !== "#text" && node.nodeName.startsWith("#")) console.log("node", node.nodeName, JSON.stringify(node.data)); if (node.nodeName === "#text" && /bravo/.test(node.value)) console.log("text node", JSON.stringify(node.value), node.parentNode.nodeName); (node.childNodes || []).forEach(visit); };
  visit(page.main);
})();
