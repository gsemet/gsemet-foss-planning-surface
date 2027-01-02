// change bars: disk change, removed block, front matter field, tooltip, click, Escape, Diff button, side-by-side, unsaved edit, commit
import fs from "node:fs";
import { execFileSync } from "node:child_process";
import { disk, say, edit } from "./h.mjs";
export default async (c) => {
  const { page, sleep, ws, studio } = c; await c.command("View: Close All Editors"); await c.open("bars.md"); let f = await studio(); await sleep(1500);
  const bars = () => f.evaluate(() => ({ marked: [...document.querySelectorAll("*")].filter((e) => [...e.attributes].some((a) => /data-okf-(changed|incoming)/.test(a.name))).map((e) => e.tagName + " " + (e.innerText || "").slice(0, 18).replace(/\n/g, " ")), other: [...new Set([...document.querySelectorAll("[class*=change],[class*=incoming],[class*=removed]")].map((e) => e.className.toString()))] }));
  say("clean", await bars());
  let t = disk(ws, "bars.md").replace("Will change.", "Has now changed.").replace("Will be removed.\n\n", "").replace("owner: Ann", "owner: Bob").replace("| 1 | 2 |", "| 1 | 9 |").replace("- item two", "- item two\n- item three").replace("Stable three.", "Stable three.\n\nBrand new block.");
  fs.writeFileSync(ws + "/bars.md", t); await sleep(4000); f = await studio(); say("after disk change", await bars()); await page.screenshot({ path: ws + "/../full.png" });
};
