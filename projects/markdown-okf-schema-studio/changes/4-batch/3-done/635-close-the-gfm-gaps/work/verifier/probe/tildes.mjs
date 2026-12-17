import path from "node:path"; import { pathToFileURL } from "node:url";
const { renderMyst } = await import(pathToFileURL(path.join(process.argv[2], "out/src/core/render/mystRenderer.js")).href);
const cases = ["~x~ and ~~y~~", "a ~~~z~~~ b", "~x~~ here", "~~x~ here", "H{sub}`2`O and ~x~", "~~~\ncode\n~~~", "x{sub}`1` ~~~z~~~ and ~~y~~", "x{sub}`1` ~x~~ and ~~y~"];
for (const c of cases) { const { html } = await renderMyst(c + "\n", { sourcePath: "C:/probe/x.md" }); console.log(JSON.stringify(c), "=>", html.replace(/ data-[a-z-]+="[^"]*"/g, "").trim().replace(/\n/g, "")); }
