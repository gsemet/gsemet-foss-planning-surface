import path from "node:path"; import { pathToFileURL } from "node:url";
const { renderMyst } = await import(pathToFileURL(path.join(process.argv[2], "out/src/core/render/mystRenderer.js")).href);
const nine = ["title","textarea","style","xmp","iframe","noembed","noframes","script","plaintext"];
const bad = (h) => nine.filter((n) => new RegExp("<" + n + "[\\s>/]", "i").test(h));
let fails = 0;
const run = async (label, src) => { const { html } = await renderMyst(src, { sourcePath: "C:/probe/x.md" }); const live = bad(html); const shown = nine.filter((n) => html.includes("&#x3C;" + n) || html.includes("&lt;" + n)); if (live.length) fails++; console.log(label.padEnd(26), "live elements:", JSON.stringify(live), "escaped tags shown:", shown.length); };
for (const n of nine) {
  await run(n + " alone", `<${n} src="x">\n`);
  await run(n + " closed+attr", `<${n.toUpperCase()} a="b">hi</${n.toUpperCase()}>\n`);
  await run(n + " in table cell", `<table><tr><td><${n}>X</${n}></td></tr></table>\n`);
  await run(n + " in details", `<details><summary>s</summary>\n\n<${n}>X\n\n</details>\n`);
}
await run("nested", "<script><style><iframe>x</iframe></style></script>\n");
const t = performance.now(); await run("100k unclosed", "<script ".repeat(12500) + "\n"); console.log("100k unclosed ms", Math.round(performance.now() - t));
await run("comment holds tag", "<!-- <script>x</script> -->\n");
await run("svg title", `<svg viewBox="0 0 10 10"><title>T</title><rect width="5" height="5"/></svg>\n`);
console.log("FAILS", fails);
