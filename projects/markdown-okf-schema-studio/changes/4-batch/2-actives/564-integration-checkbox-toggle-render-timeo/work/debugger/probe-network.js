// Probe of the README page of test/site/siteLayout.browser.test.ts: which requests keep it from "networkidle".
// Usage: node probe-network.js <worktree> <mode> [rounds]   (the worktree must be compiled)
// mode: plain | abort-external | hang-external | no-video
// Writes no file: index.html is served from memory, other paths from the worktree, as the test does.
const fs = require("node:fs");
const http = require("node:http");
const path = require("node:path");
const { createRequire } = require("node:module");

const [worktree, mode = "plain", rounds = "1"] = process.argv.slice(2);
const root = path.resolve(worktree);
const load = createRequire(path.join(root, "package.json"));
const { chromium } = load("playwright-core");
const { pageDocument, renderMarkdownBody } = load("./out/test/site/buildSite.js");
const TYPES = { ".html": "text/html; charset=utf-8", ".css": "text/css", ".js": "text/javascript", ".png": "image/png", ".svg": "image/svg+xml", ".webp": "image/webp", ".jpg": "image/jpeg" };

(async () => {
  let body = await renderMarkdownBody(fs.readFileSync(path.join(root, "README.md"), "utf8"), "README.md", "index.html");
  if (mode === "no-video") body = body.replace(/<video[\s\S]*?<\/video>/g, "");
  const html = pageDocument("index", "index.html", body);
  const server = http.createServer((request, response) => {
    const pathname = decodeURIComponent(new URL(request.url, "http://127.0.0.1").pathname);
    if (pathname === "/index.html") return response.writeHead(200, { "content-type": TYPES[".html"] }).end(html);
    const file = path.join(root, path.normalize(pathname));
    if (!file.startsWith(root + path.sep) || !fs.existsSync(file) || !fs.statSync(file).isFile()) return response.writeHead(404).end();
    response.writeHead(200, { "content-type": TYPES[path.extname(file)] ?? "application/octet-stream" }).end(fs.readFileSync(file));
  });
  await new Promise((resolve) => server.listen(0, "127.0.0.1", resolve));
  const origin = `http://127.0.0.1:${server.address().port}`;
  const browser = await chromium.launch();
  console.log(`mode=${mode} external URLs in the HTML: ${[...html.matchAll(/(?:src|poster)="(https?:\/\/[^"]+)"/g)].map((m) => m[1]).join(" ")}`);
  for (let round = 1; round <= Number(rounds); round += 1) {
    const page = await browser.newPage({ viewport: { width: 1128, height: 900 } });
    const started = Date.now();
    const at = () => Date.now() - started;
    const open = new Map();
    const done = [];
    const name = (url) => url.replace(origin, "");
    page.on("request", (r) => open.set(r, at()));
    page.on("requestfinished", (r) => { done.push([at(), at() - open.get(r), name(r.url())]); open.delete(r); });
    page.on("requestfailed", (r) => { done.push([at(), at() - open.get(r), `${name(r.url())} FAILED ${r.failure()?.errorText}`]); open.delete(r); });
    if (mode === "abort-external" || mode === "hang-external") {
      await page.route((url) => url.origin !== origin, (route) => (mode === "abort-external" ? route.abort() : new Promise(() => {})));
    }
    let outcome = "networkidle";
    try {
      await page.goto(`${origin}/index.html`, { waitUntil: "networkidle" });
    } catch (error) {
      outcome = error.message.split("\n")[0];
    }
    console.log(`round ${round}: ${outcome} after ${at()} ms; requests done ${done.length}, still open ${open.size}`);
    for (const [r, since] of open) console.log(`  OPEN since ${since} ms: ${name(r.url())}`);
    const slow = done.filter(([end, , url]) => /^https?:/.test(url) || / FAILED/.test(url) || end > 1500);
    for (const [end, took, url] of slow) console.log(`  done at ${end} ms (took ${took} ms): ${url}`);
    await page.close();
  }
  await browser.close();
  server.closeAllConnections();
  server.close();
})();
