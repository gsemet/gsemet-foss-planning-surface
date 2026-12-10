// Read only: prints how the shipped parser reports each picture form (address and position).
// Run: node probe-image-nodes.mjs <project root that holds node_modules>
import { createRequire } from "node:module";
import { join } from "node:path";
import { pathToFileURL } from "node:url";

const require = createRequire(join(process.argv[2], "package.json"));
const { mystParse } = await import(pathToFileURL(require.resolve("myst-parser")).href);

const source = [
  "![a](<images/my pic é.png>)", "",
  "![c][r] and ![f](a%20b.png) and ![g](x&amp;y.png)", "",
  "[r]: images/é&x.png", "",
  "text <img src=\"é b.png\"> text", "",
  "```{image} é b.png", "```", "",
  "```{figure} é b.png", "caption", "```", "",
  "<svg viewBox=\"0 0 1 1\"></svg>", "",
  "[![l](in-link.png)](https://example.org)", "",
  "note[^n]", "", "[^n]: ![fn](foot.png)", "",
].join("\n");

const walk = (node, depth) => {
  const value = node.url ?? node.args ?? (node.type === "html" || node.type === "mystDirective" ? node.value : undefined);
  console.log("  ".repeat(depth) + node.type + (node.name ? " " + node.name : ""),
    value === undefined ? "" : JSON.stringify(value), node.position ? "L" + node.position.start.line : "-");
  (node.children ?? []).forEach((child) => walk(child, depth + 1));
};
walk(mystParse(source), 0);
