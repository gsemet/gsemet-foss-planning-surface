// Bundles probe.ts with the project's own MyST patch and aliases. Usage: <worktree>.
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const tree = process.argv[2];
const here = path.dirname(fileURLToPath(import.meta.url));
const load = (file) => import(pathToFileURL(path.join(tree, file)).href);
const { build } = await load("node_modules/esbuild/lib/main.js");
const { mystPatchPlugin } = await load("scripts/myst-patches.mjs");
await build({ entryPoints: [path.join(here, "probe.ts")], bundle: true, platform: "node", format: "cjs", logLevel: "error",
  plugins: [mystPatchPlugin], nodePaths: [path.join(tree, "node_modules")], outfile: path.join(here, "probe.cjs") });
