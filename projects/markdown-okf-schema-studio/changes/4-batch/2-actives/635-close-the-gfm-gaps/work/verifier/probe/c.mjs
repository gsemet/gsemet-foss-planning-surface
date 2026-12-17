import path from "node:path"; import { pathToFileURL } from "node:url";
const { renderMyst } = await import(pathToFileURL(path.join(process.argv[2], "out/src/core/render/mystRenderer.js")).href);
for (const s of ["<!-- <script>x</script> -->\n", "<table><tr><td><SCRIPT a=b>hi</SCRIPT></td></tr></table>\n", "<ScRiPt>x</ScRiPt>\n"]) console.log(JSON.stringify((await renderMyst(s, { sourcePath: "C:/probe/x.md" })).html.replace(/ data-[a-z-]+="[^"]*"/g, "")));
