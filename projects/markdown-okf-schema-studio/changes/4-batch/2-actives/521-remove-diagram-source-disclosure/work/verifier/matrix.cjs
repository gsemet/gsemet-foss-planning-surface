// Verifier real-flow matrix for CR-521 (judgment of the head after round 7).
//   node --import ./scripts/register-myst-patches.mjs <this file> <worktree> <output folder> <cases module> <set> [themes]
// It reuses realflow.cjs (real render pipeline, real page builder, the built bundles, headless Chromium, the real
// export controller, the export opened with JavaScript off). The built-in engine's !include requests go to the real
// PlantUmlController of the built session. A case is {name, want: "error"|"rendered"|"unavailable"|"any", lines,
// md?}. For each case, in each theme: render state, disclosure display/open, a click on a shown disclosure, in the
// preview and in the export. A case passes when state and display agree with want in both surfaces.
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const [worktree, outDir, casesFile, set, themeList = "light,dark"] = process.argv.slice(2);
const cases = require(path.resolve(casesFile))[set];
const source = fs.readFileSync(path.join(__dirname, "realflow.cjs"), "utf8");
const FIGURES_SRC = cases.map((c, i) => ({ word: "case" + i, kind: "plantuml", md: c.md ?? ["## " + c.name.replace(/[`*_<>\[\]#]/gu, " "), "", "```plantuml", ...c.lines, "```", ""] }));
const helpers = source.slice(0, source.indexOf("(async () => {"))
  .replace('const [worktree, outDir, mode = "assert"] = process.argv.slice(2);', "")
  .replace(/const figures = mode === [^\n]*\n/u, "const figures = FIGURES_SRC;\n");
const factory = new Function("require", "process", "__dirname", "console", "FIGURES_SRC", "worktree", "outDir", "mode",
  helpers + "\nreturn { chromium, buildPage, openPage, exportFile, pathToFileURL, root, workspace, documentPath, built, createNodeFileSystem, createMemoryLogger, HostRequestController };");
const h = factory(require, process, __dirname, console, FIGURES_SRC, worktree, outDir, "matrix");
for (const c of cases) {
  for (const [name, text] of Object.entries(c.files ?? {})) fs.writeFileSync(path.join(h.workspace, name), text);
}
const { PlantUmlController, createPlantUmlState } = h.built("src/session/features/plantUml");

async function connectIncludes(page, asked) {
  const files = h.createNodeFileSystem();
  const manager = {
    host: { files, logger: h.createMemoryLogger(), capabilities: { processes: true }, workspace: { trusted: true, folders: () => [{ path: h.workspace }] } },
    activePathOf: () => h.documentPath, canonicalPath: (p) => p,
  };
  manager.requests = new h.HostRequestController(manager);
  const controller = new PlantUmlController(manager);
  const handlers = new Map();
  controller.register({ on: (type, handler) => handlers.set(type, handler) });
  const preview = {
    plantUmlEngineSettings: { useJar: false }, workspaceRoot: h.workspace, restrictedReads: false, plantUml: createPlantUmlState(),
    postToPage: async (m) => { await page.evaluate((data) => window.dispatchEvent(new MessageEvent("message", { data })), m); return true; },
  };
  await page.exposeFunction("__toHost", async (message) => {
    asked.push(message.path);
    preview.documentUri = message.documentId;
    await handlers.get("previewPlantUmlInclude")(message, preview);
  });
  await page.evaluate(() => {
    const forward = (m) => { if (m.type === "previewPlantUmlInclude") window.__toHost(m); };
    const push = window.__posted.push.bind(window.__posted);
    window.__posted.forEach(forward);
    window.__posted.push = (m) => { forward(m); return push(m); };
  });
}

const read = (page) => page.evaluate(() => [...document.querySelectorAll(".myst-plantuml-diagram")].map((d) => {
  const s = d.parentElement.querySelector(":scope > details.myst-plantuml-source");
  const src = d.querySelector("img")?.getAttribute("src");
  const svg = src ? decodeURIComponent(src.slice(src.indexOf(",") + 1)) : "";
  const says = svg ? [...new DOMParser().parseFromString(svg, "image/svg+xml").querySelectorAll("text")].map((e) => e.textContent).join(" ") : "";
  const after = s ? Boolean(d.compareDocumentPosition(s) & Node.DOCUMENT_POSITION_FOLLOWING) : false;
  return {
    state: d.getAttribute("data-render-state"), dark: d.getAttribute("data-plantuml-dark"), picture: Boolean(src),
    display: s ? getComputedStyle(s).display : "NO-DETAILS", open: s ? s.open : null, after,
    box: s ? Math.round(s.querySelector("summary").getBoundingClientRect().height) : 0,
    says: says.replace(/\s+/g, " "), message: d.querySelector("p")?.textContent ?? "", src: src ?? "",
  };
}));

// A click on every shown disclosure: it opens, the code is visible.
async function clicks(page) {
  const panels = page.locator("details.myst-plantuml-source");
  const out = [];
  for (let i = 0; i < await panels.count(); i += 1) {
    const panel = panels.nth(i);
    if (!await panel.isVisible()) { out.push(null); continue; }
    await panel.locator("summary").click();
    out.push(await panel.evaluate((d) => d.open) && await panel.locator("pre").isVisible());
    await panel.locator("summary").click();
  }
  return out;
}

(async () => {
  const browser = await h.chromium.launch({ args: ["--allow-file-access-from-files"] });
  const noJs = await browser.newContext({ javaScriptEnabled: false, viewport: { width: 900, height: 1000 } });
  const report = {};
  let bad = 0;
  try {
    for (const themeId of themeList.split(",")) {
      const pagePath = await h.buildPage(set + "-" + themeId, "builtin", true);
      const { page, problems } = await h.openPage(browser, pagePath, themeId);
      const asked = [];
      await connectIncludes(page, asked);
      await page.waitForFunction(({ n, dark }) => {
        const all = [...document.querySelectorAll(".myst-plantuml-diagram")];
        return all.length === n && all.every((d) => d.hasAttribute("data-render-state") && d.getAttribute("data-plantuml-dark") === dark);
      }, { n: cases.length, dark: String(themeId === "dark") }, { timeout: 480_000 })
        .catch((e) => console.log("WAIT: " + e.message.split("\n")[0]));
      await page.waitForTimeout(4000);
      const preview = await read(page);
      if (process.env.MX_SHOT) await page.screenshot({ path: path.join(h.root, set + "-" + themeId + ".png"), fullPage: true });
      const previewClicks = await clicks(page);
      const exported = await h.exportFile(page, set + "-" + themeId);
      const scripts = (fs.readFileSync(exported.target, "utf8").match(/<script/giu) || []).length;
      const reader = await noJs.newPage();
      await reader.goto(h.pathToFileURL(exported.target).href);
      const out = await read(reader);
      const exportClicks = await clicks(reader);
      await reader.close();
      console.log(`== ${set} ${themeId}: figures ${preview.length}/${cases.length}, export ok=${exported.ok} scripts=${scripts}, includes asked=${asked.length}, pageErrors=${JSON.stringify(problems)}`);
      report[themeId] = cases.map((c, i) => {
        const p = preview[i] ?? {}; const e = out[i] ?? {};
        const shown = p.state === "error" || p.state === "unavailable";
        const agree = (r) => r.display === (shown ? "block" : "none") && r.open === false && r.after === true;
        const consistent = agree(p) && agree(e) && p.state === e.state && p.src === e.src && p.dark === String(themeId === "dark")
          && (shown ? previewClicks[i] === true && exportClicks[i] === true : previewClicks[i] === null && exportClicks[i] === null);
        const ok = consistent && (c.want === "any" || p.state === c.want);
        if (!ok) bad += 1;
        const row = { name: c.name, want: c.want, ok, consistent, state: p.state, preview: p.display, export: e.display, clickPreview: previewClicks[i], clickExport: exportClicks[i], says: (p.says || p.message || "").slice(0, 200) };
        console.log([ok ? "ok  " : "BAD ", row.state, "want=" + row.want, "prev=" + row.preview, "exp=" + row.export, "click=" + row.clickPreview + "/" + row.clickExport, consistent ? "" : "INCONSISTENT", "|", row.name, "|", row.says.slice(0, 110)].join(" "));
        return row;
      });
      await page.close();
    }
  } finally {
    await browser.close();
    fs.writeFileSync(path.join(h.root, "report-" + set + ".json"), JSON.stringify(report, null, 1));
  }
  console.log(`== ${set}: mismatches ${bad}`);
})().catch((error) => { console.error(error); process.exit(1); });
