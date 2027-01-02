// In memory: each compiled src module is loaded from the source of ea11446b2, transpiled with esbuild.
// Run from the worktree root. No file of the worktree is written.
import { execFileSync } from "node:child_process";
import { createRequire, registerHooks } from "node:module";
import { pathToFileURL } from "node:url";

const { transformSync } = createRequire(pathToFileURL(`${process.cwd()}/package.json`))("esbuild");

registerHooks({
  load(url, context, nextLoad) {
    const match = /\/out\/(src\/.+)\.js$/u.exec(url);
    if (!match) return nextLoad(url, context);
    const source = execFileSync("git", ["show", `ea11446b2:${match[1]}.ts`], { encoding: "utf8", maxBuffer: 1 << 26 });
    const { code } = transformSync(source, { loader: "ts", format: "cjs", target: "node24" });
    if (match[1].endsWith("mystInlineTransforms")) process.stderr.write("loaded from ea11446b2: src/core/render/mystInlineTransforms\n");
    return { format: "commonjs", source: code, shortCircuit: true };
  },
});
