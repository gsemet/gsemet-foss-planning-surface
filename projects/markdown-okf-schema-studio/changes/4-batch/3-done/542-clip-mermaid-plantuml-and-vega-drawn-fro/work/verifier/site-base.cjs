// usage: node site-base.cjs <worktree> <page.md> <repo path of the page>
const fs = require("node:fs");
const path = require("node:path");
const [root, file, repoPath] = process.argv.slice(2);
const { renderMyst } = require(path.join(root, "out/src/core/render/mystRenderer.js"));
const { clipVideos } = require(path.join(root, "out/test/site/siteClips.js"));
(async () => {
  const rendered = await renderMyst(fs.readFileSync(file, "utf8"));
  const html = clipVideos(rendered.html, repoPath, (p) => fs.existsSync(path.join(root, p)));
  console.log(repoPath, "video of the diagram files clip:", html.includes('<video src="../demo-video/clips/diagram-files-mermaid-plantuml-vega/'));
})();
