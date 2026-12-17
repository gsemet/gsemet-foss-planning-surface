import path from "node:path";
import { pathToFileURL } from "node:url";
const wt = process.argv[2];
const { renderMyst } = await import(pathToFileURL(path.join(wt, "out/src/core/render/mystRenderer.js")).href);
const { bareAddresses } = await import(pathToFileURL(path.join(wt, "out/src/core/render/bareAddresses.js")).href).catch(() => ({}));
for (const unit of ["a", "@", "a@", "xmpp:a@", "www.", "a@b."]) {
  const text = unit.repeat(Math.ceil(100000 / unit.length));
  let t = performance.now();
  await renderMyst(text + "\n", { sourcePath: "C:/probe/x.md" });
  const render = Math.round(performance.now() - t);
  let scan = "n/a";
  if (bareAddresses) { t = performance.now(); bareAddresses(text); scan = Math.round(performance.now() - t); }
  console.log(JSON.stringify({ unit, renderMs: render, scanMs: scan }));
}
const url = "https://example.com/" + "a".repeat(100000);
let t = performance.now(); await renderMyst(url + "\n", { sourcePath: "C:/probe/x.md" }); console.log(JSON.stringify({ unit: "long URL", renderMs: Math.round(performance.now() - t) }));
