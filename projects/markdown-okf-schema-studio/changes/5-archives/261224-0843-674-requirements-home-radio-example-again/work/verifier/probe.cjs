// Verifier probe (CR-674): writes the site from the real chunks, checks the home page in Chromium.
// usage: node probe.cjs <worktree> <siteDir> <shotDir>
const fs = require("node:fs");
const path = require("node:path");
const http = require("node:http");
const { createRequire } = require("node:module");
const [, , W, SITE, SHOTS] = process.argv;
const req = createRequire(path.join(W, "package.json"));
const { chromium } = req("playwright-core");
const { writeRequirementsPages } = req(path.join(W, "out/test/site/requirementsSite/write.js"));
const manifestMod = req(path.join(W, "out/test/site/requirementsSite/manifest.js"));

fs.rmSync(SITE, { recursive: true, force: true });
fs.mkdirSync(SITE, { recursive: true });
const manifest = writeRequirementsPages(SITE, manifestMod.CHUNKS_DIR(W), W);

const config = fs.readFileSync(path.join(W, "requirements/config.yml"), "utf8");
const id = /^report_example:\s*(\S+)/m.exec(config)[1];
console.log("report_example", id, "manifest path", manifest.requirements[id]?.path);

const TYPES = { ".html": "text/html; charset=utf-8", ".css": "text/css", ".js": "text/javascript", ".json": "application/json", ".svg": "image/svg+xml", ".png": "image/png", ".woff2": "font/woff2" };
const server = http.createServer((q, r) => {
  const p = decodeURIComponent(new URL(q.url, "http://127.0.0.1").pathname);
  for (const root of [path.resolve(SITE), path.resolve(W)]) {
    const asked = path.join(root, path.normalize(p));
    const file = p.endsWith("/") ? path.join(asked, "index.html") : asked;
    if (!file.startsWith(root + path.sep) || !fs.existsSync(file) || !fs.statSync(file).isFile()) continue;
    r.writeHead(200, { "content-type": TYPES[path.extname(file)] ?? "application/octet-stream" });
    r.end(fs.readFileSync(file));
    return;
  }
  r.writeHead(404).end();
});

(async () => {
  await new Promise((d) => server.listen(0, "127.0.0.1", d));
  const origin = `http://127.0.0.1:${server.address().port}`;
  const browser = await chromium.launch();
  let failed = 0;
  const check = (ok, what) => { console.log(ok ? "ok  " : "FAIL", what); if (!ok) failed += 1; };
  try {
    for (const width of [1128, 390]) {
      const page = await browser.newPage({ viewport: { width, height: 900 } });
      const errors = [];
      page.on("pageerror", (e) => errors.push(e.message));
      await page.route("**/*", (i) => (new URL(i.request().url()).origin === origin ? i.continue() : i.abort()));
      await page.goto(`${origin}/requirements/`, { waitUntil: "networkidle" });
      await page.evaluate(() => document.fonts.ready);
      console.log(`=== width ${width}`);
      const facts = await page.evaluate(() => {
        const ch = (c) => (c.match(/[\d.]+/g) ?? []).map(Number);
        const bg = (e) => { const own = getComputedStyle(e).backgroundColor; return ch(own)[3] !== 0 || !e.parentElement ? own : bg(e.parentElement); };
        const lum = (c) => { const [r, g, b] = ch(c).slice(0, 3).map((v) => v / 255).map((v) => (v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4)); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
        const ratio = (a, b) => { const [l, d] = [lum(a), lum(b)].sort((x, y) => y - x); return (l + 0.05) / (d + 0.05); };
        const art = document.querySelector("article.req-example");
        const link = art.querySelector(".req-kind a");
        const probe = document.createElement("div");
        probe.style.backgroundColor = "var(--code-bg)";
        art.appendChild(probe);
        const codeBg = getComputedStyle(probe).backgroundColor;
        probe.remove();
        const blocks = [...art.querySelectorAll("pre.req-code")].map((pre) => {
          const caption = pre.previousElementSibling;
          const lines = [...pre.querySelectorAll(".req-line")];
          const texts = [];
          for (const line of lines) {
            const before = getComputedStyle(line, "::before");
            texts.push({ kind: "line-number", colour: before.color, bg: bg(line) });
          }
          const walker = document.createTreeWalker(pre, NodeFilter.SHOW_TEXT);
          for (let n = walker.nextNode(); n; n = walker.nextNode()) {
            if (!n.textContent.trim()) continue;
            const p = n.parentElement;
            texts.push({ kind: p.className.includes("req-line") || p.tagName === "CODE" ? "plain" : p.className, colour: getComputedStyle(p).color, bg: bg(p) });
          }
          const seen = new Map();
          for (const t of texts) seen.set(`${t.kind} ${t.colour} on ${t.bg}`, ratio(t.colour, t.bg).toFixed(2));
          return {
            caption: caption.textContent, captionTag: caption.tagName, label: pre.getAttribute("aria-label"),
            lines: lines.map((l) => {
              const b = getComputedStyle(l, "::before");
              const r = l.getBoundingClientRect();
              return { n: Number(l.dataset.line), text: l.textContent.replace(/\n$/, ""), mark: l.classList.contains("req-mark"), bg: bg(l), before: b.content, beforeWidth: b.width, paddingLeft: getComputedStyle(l).paddingLeft, top: r.top, h: r.height };
            }),
            runs: [...pre.querySelectorAll(".req-comment,.req-keyword,.req-string,.req-number,.req-name")].map((s) => s.className),
            colours: [...seen],
            preScroll: [pre.scrollWidth, pre.clientWidth, getComputedStyle(pre).overflowX],
          };
        });
        return { id: link.textContent, href: link.getAttribute("href"), url: link.href, codeBg, blocks, count: document.querySelectorAll("article.req-example").length, sideways: document.documentElement.scrollWidth - document.documentElement.clientWidth };
      });
      check(facts.count === 1, "one example card");
      check(facts.id === id && id === "SwRS-MDOKFSTUDIO-MDEXT-005", `card names ${facts.id}, href ${facts.href}`);
      const target = await page.request.get(facts.url);
      const targetHtml = await target.text();
      check(target.status() === 200 && targetHtml.includes(`<title>Behaviour ${id}: `), `card link resolves (${target.status()}) to the page titled Behaviour ${id}`);
      check(facts.blocks.length === 2, `two excerpts (${facts.blocks.length})`);
      const kinds = [["In the code", "@implements_req"], ["In the test", "@tests_req"]];
      facts.blocks.forEach((b, i) => {
        const [kind, verb] = kinds[i];
        const m = /^(.*?)([^\s]+\/[^\s]+):(\d+)$/.exec(b.caption);
        const [, lead, file, line] = m;
        console.log(`--- excerpt ${i + 1}: caption "${b.caption}" lines ${b.lines[0].n}-${b.lines.at(-1).n}`);
        check(lead.startsWith(kind), `captioned "${kind}"`);
        check(b.label === `Marker in ${file}`, `aria-label "${b.label}"`);
        const src = fs.readFileSync(path.join(W, file), "utf8").split(/\r?\n/);
        check(b.lines.every((l, k) => l.n === b.lines[0].n + k), "line numbers consecutive");
        const bad = b.lines.filter((l) => l.text !== src[l.n - 1]);
        check(bad.length === 0, `every line text equals ${file} line (${b.lines.length} lines, ${bad.length} differ)`);
        const marked = b.lines.filter((l) => l.mark);
        check(marked.length === 1 && marked[0].n === Number(line), `one highlighted line, number ${marked.map((l) => l.n)} == caption ${line}`);
        check(marked[0].text.includes(`${verb} ${id}`), `marker line: ${marked[0].text.trim()}`);
        check(b.runs.length > 0, `coloured runs: ${b.runs.length} (${[...new Set(b.runs)].join(",")})`);
        const at = b.lines.indexOf(marked[0]);
        const near = [b.lines[at - 1], b.lines[at + 1]];
        check(near.every((n) => n && n.bg !== marked[0].bg), `marker bg ${marked[0].bg}, neighbours ${near.map((n) => n && n.bg).join(" / ")}`);
        check(marked[0].bg === facts.codeBg, `marker bg equals --code-bg ${facts.codeBg}`);
        check(b.lines.every((l) => l.before === `"${l.n}"` && parseFloat(l.beforeWidth) > 0 && parseFloat(l.beforeWidth) <= parseFloat(l.paddingLeft)), `line numbers drawn (::before ${b.lines[0].before}, width ${b.lines[0].beforeWidth} in padding ${b.lines[0].paddingLeft})`);
        check(b.lines.every((l, k) => k === 0 || l.top > b.lines[k - 1].top), "each line on its own row");
        for (const [k, v] of b.colours) console.log("      contrast", v, k);
        check(b.colours.every(([, v]) => Number(v) >= 4.5), `minimum contrast ${Math.min(...b.colours.map(([, v]) => Number(v))).toFixed(2)}`);
        console.log("      pre scrollWidth/clientWidth/overflowX", b.preScroll.join("/"));
        for (const l of b.lines) console.log(`      ${l.mark ? ">" : " "}${l.n}| ${l.text}`);
        if (i === 1) {
          const col = (k) => b.colours.find(([s]) => s.startsWith(k + " "))?.[0].split(" on ")[0].slice(k.length + 1);
          const four = ["plain", "req-comment", "req-keyword", "req-string"].map(col);
          check(four.every(Boolean) && new Set(four).size === 4, `plain/comment/keyword/string differ: ${four.join(" | ")}`);
        }
      });
      check(facts.sideways <= 0, `no sideways page scroll at ${width} px (${facts.sideways})`);
      check(errors.length === 0, `no page error ${errors}`);
      await page.locator("article.req-example").screenshot({ path: path.join(SHOTS, `verifier-card-${width}.png`) });
      await page.close();
    }
  } finally {
    await browser.close();
    server.closeAllConnections();
    server.close();
    console.log("failed checks:", failed);
  }
})();
