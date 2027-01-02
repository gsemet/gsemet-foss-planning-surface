import fs from "node:fs";
export function differ(file, page, sleep) {
  let prev = fs.readFileSync(file, "utf8");
  return async (label, save = true) => {
    await sleep(900); if (save) { await page.keyboard.press("Control+s"); await sleep(1500); }
    const now = fs.readFileSync(file, "utf8");
    const a = prev.split("\n"), b = now.split("\n"); let s=0; while (s<a.length && s<b.length && a[s]===b[s]) s++; let e=0; while (e<a.length-s && e<b.length-s && a[a.length-1-e]===b[b.length-1-e]) e++;
    console.log(label, "| BOM", now.charCodeAt(0)===0xfeff, "| -", JSON.stringify(a.slice(s,a.length-e)), "+", JSON.stringify(b.slice(s,b.length-e)));
    prev = now;
  };
}
export const text = async (f, n = 600) => (await f.evaluate(() => document.body.innerText)).slice(0, n);
