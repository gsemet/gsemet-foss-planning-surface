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
// PlantUML is drawn as <img> with an SVG data URL: find the page point of a text of the drawing.
export async function point(f, page, i, label, nth = 0) {
  const img = f.locator("#sphinx-myst-preview-content img.myst-plantuml-image").nth(i);
  await img.scrollIntoViewIfNeeded();
  const p = await img.evaluate((el, [label, nth]) => {
    const host = document.createElement("div"); host.style.cssText = "position:absolute;visibility:hidden";
    const doc = new DOMParser().parseFromString(decodeURIComponent(el.src.slice(el.src.indexOf(",") + 1)), "image/svg+xml");
    host.appendChild(document.importNode(doc.documentElement, true)); document.body.appendChild(host);
    const svg = host.firstChild, t = [...svg.querySelectorAll("text")].filter((x) => x.textContent === label)[nth];
    const vb = svg.viewBox.baseVal, b = t && t.getBBox();
    host.remove();
    return b ? { x: (b.x + b.width / 2) / vb.width, y: (b.y + b.height / 2) / vb.height } : null;
  }, [label, nth]);
  if (!p) throw new Error("no text " + label);
  const r = await img.boundingBox();
  return { x: r.x + p.x * r.width, y: r.y + p.y * r.height };
}
// one line per PlantUML figure under its heading: state, drawn texts or message
export async function plantuml(f, sleep) {
  const h = await f.locator("#sphinx-myst-preview-content h2").count();
  for (let i = 0; i < h; i++) { await f.locator("#sphinx-myst-preview-content h2").nth(i).evaluate((e) => e.scrollIntoView()); await sleep(900); }
  await sleep(4000);
  return f.evaluate(() => {
    let head = ""; const out = [];
    for (const e of document.querySelectorAll("#sphinx-myst-preview-content h2, #sphinx-myst-preview-content [data-diagram-kind]")) {
      if (e.tagName === "H2") { head = e.textContent; continue; }
      const img = e.querySelector("img.myst-plantuml-image");
      let shown = e.innerText.replace(/\s+/g, " ").slice(0, 230);
      if (img) { const d = new DOMParser().parseFromString(decodeURIComponent(img.src.slice(img.src.indexOf(",") + 1)), "image/svg+xml"); shown = [...d.querySelectorAll("text")].map((t) => t.textContent).join(",").slice(0, 230); }
      out.push(`${head} [${e.getAttribute("data-render-state")} ${e.getAttribute("data-plantuml-engine")}] ${shown}`);
    }
    return out.join("\n");
  });
}
