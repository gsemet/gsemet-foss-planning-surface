// Bundles the core of one source tree into one file: node build.cjs <worktree> <src tree root> <out file>
const path = require("node:path");
const fs = require("node:fs");
const [worktree, root, out] = process.argv.slice(2);
const esbuild = require(path.join(worktree, "node_modules", "esbuild"));
const src = (p) => JSON.stringify(path.join(root, "src", p).replace(/\\/g, "/"));
const entry = [
  `export * from ${src("core/frontmatter/okfFrontmatter")};`,
  `export { renderPropertiesTable } from ${src("core/frontmatter/propertiesTable")};`,
  `export { nodeSchemaFiles } from ${src("node-services/schemaFiles")};`,
  `export { createNodeFileSystem } from ${src("node-services/nodeFileSystem")};`,
].join("\n");
const entryFile = out + ".entry.ts";
fs.writeFileSync(entryFile, entry);
esbuild.buildSync({
  entryPoints: [entryFile], bundle: true, platform: "node", format: "cjs", outfile: out,
  nodePaths: [path.join(worktree, "node_modules")], logLevel: "warning",
});
console.log("built", path.basename(out));
