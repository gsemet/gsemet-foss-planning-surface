// shared helpers of the step files
import fs from "node:fs";
import path from "node:path";
import { execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";
const here = path.dirname(fileURLToPath(import.meta.url));
export function clip(ws, kind, content) {
  let f = content;
  if (kind !== "image") { f = path.resolve(ws, "../clip.in"); fs.writeFileSync(f, content); }
  execFileSync("powershell", ["-NoProfile", "-STA", "-ExecutionPolicy", "Bypass", "-File", path.join(here, "setclip.ps1"), kind, path.resolve(f)]);
}
export const disk = (ws, n) => fs.readFileSync(path.join(ws, n), "utf8");
export async function edit(c, name) {
  await c.command("File: Save All"); await c.command("View: Close All Editors");
  await c.open(name); const f = await c.studio(); const em = f.getByRole("button", { name: /edit mode/ }).first();
  if ((await em.getAttribute("aria-pressed")) !== "true") await em.click(); await c.sleep(700); return f;
}
export const state = (f) => f.evaluate(() => ({ ta: [...document.querySelectorAll("textarea,input[type=text]")].filter(t => t.offsetParent).map(t => t.value), sel: (() => { const a = document.activeElement; return a && a.selectionStart != null ? a.value.slice(a.selectionStart, a.selectionEnd) : null; })(), status: [...document.querySelectorAll("[role=status],[role=alert]")].map(e => e.innerText).filter(Boolean) }));
export const say = (l, v) => console.log(l.padEnd(34), JSON.stringify(v));
