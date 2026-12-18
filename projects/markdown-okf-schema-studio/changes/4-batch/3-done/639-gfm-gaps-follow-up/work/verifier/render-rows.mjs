// usage: node --import ./scripts/register-myst-patches.mjs <this> <worktree root>
import { pathToFileURL } from "node:url";
import * as path from "node:path";
const root = process.argv[2];
const { renderMyst } = await import(pathToFileURL(path.join(root, "out/src/core/render/mystRenderer.js")).href);
const rows = [
  "react@19.0.0-rc", "pkg@1.x", "lodash@4.17.21", "ada@example.com", "pkg@v2.x", "ana@163.com",
  "mailto:pkg@1.x", "xmpp:pkg@1.x", "xmpp:ana@example.com/laptop2", "mailto:ana@example.com",
  "[x](mailto:pkg@1.x)", "<mailto:pkg@1.x>",
  "5~10 and 20~30", "a~b~c", "H~2~O", "5~10 and ~x~", "~x~", "This ~x~ text", "(~x~)", "**~x~**", "~*y*~", "a~~b~~c", "~~~x~~~", "~x~~",
  "`5~10 and ~x~`", "git@github.com:org/repo.git",
];
for (const row of rows) {
  const { html } = await renderMyst(row + "\n");
  console.log(JSON.stringify(row) + "\n  -> " + html.trim().replace(/\n/g, "\\n"));
  const braces = await renderMyst(row + "\n\n`{`\n");
  const a = braces.html.trim().split("\n")[0];
  if (a !== html.trim().split("\n")[0]) console.log("  !! stock path differs: " + a);
}
