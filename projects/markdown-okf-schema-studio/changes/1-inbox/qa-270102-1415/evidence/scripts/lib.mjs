export const box = (f) => f.evaluate(() => document.body.innerText.slice(document.body.innerText.indexOf("Orphaned comments")));
export const pop = (f) => f.evaluate(() => [...document.querySelectorAll("[data-okf-comment-popover]")].map((e) => e.innerText).join("\n--\n"));
export function differ(fs, file) {
  let prev = fs.readFileSync(file, "utf8");
  return () => {
    const a = prev.split("\n"), b = fs.readFileSync(file, "utf8").split("\n");
    let s = 0; while (s < a.length && s < b.length && a[s] === b[s]) s++;
    let e = 0; while (e < a.length - s && e < b.length - s && a[a.length - 1 - e] === b[b.length - 1 - e]) e++;
    const out = `line ${s + 1}: - ${JSON.stringify(a.slice(s, a.length - e))} + ${JSON.stringify(b.slice(s, b.length - e))}`;
    prev = b.join("\n");
    return out;
  };
}
