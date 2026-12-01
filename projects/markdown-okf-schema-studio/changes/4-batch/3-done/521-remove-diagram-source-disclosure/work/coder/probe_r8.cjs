// Coder round 8: what the built preview page does with each start-line form that SwRS DIAG-032 S8 names.
//   node --import ./scripts/register-myst-patches.mjs <this file> <worktree> <output folder> <set> [themes]
// Sets: "chars" (U+2003, U+3000, U+200B, U+FEFF, U+0085, U+202F before @start), "row" (the other forms
// of the S8 row on the start line). The flow is that of verifier/matrix.cjs: it reuses verifier/realflow.cjs
// (read only): real render pipeline, real page builder, the built bundles, headless Chromium, the real
// built-in engine, the real export controller, the export opened with JavaScript off.
// Per case and theme it logs: the render state, the kind of picture the engine drew, the characters before
// the start word as the page holds them ("page") and after JavaScript trim ("trim"), the source panel in the
// preview and in the export, and a click on a shown panel. "ok" means the state and the picture are the
// expected ones and the preview and the export agree.
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const [worktree, outDir, set, themeList = "light,dark"] = process.argv.slice(2);

const ch = (cp) => String.fromCharCode(cp);
const U = (cp) => "U+" + cp.toString(16).toUpperCase().padStart(4, "0");
const NL = ch(10);
const BADJ = "{ \"a\": ";
const BADY = ["\t- : : :", "  x"];
const BADE = "a = [ \"x\" ;";
const COMMENT = ["' c"];
const BLOCK_COMMENT = ["/' a", "b '/"];

// want: the picture the case expects: "json" | "yaml" | "ebnf" (that data message), "banner", "drawn".
const c = (name, want, lines, extra = {}) => ({ name, want, lines, ...extra });
const seq = (p) => [p + "@startuml", "Alice -> Bob: hi", "@enduml"];
const goodJson = (p) => [p + "@startjson", "[1, 2]", "@endjson"];
const badJson = (p) => [p + "@startjson", BADJ, "@endjson"];
const badYaml = (p) => [p + "@startyaml", ...BADY, "@endyaml"];
const badEbnf = (p) => [p + "@startebnf", BADE, "@endebnf"];

const TRIMMED = new Set([0x2003, 0x3000, 0xfeff, 0x202f]);
const SIX = [0x2003, 0x3000, 0x200b, 0xfeff, 0x0085, 0x202f];

function charsCases() {
  return SIX.flatMap((cp) => {
    const p = ch(cp);
    const n = U(cp);
    // The row's expectation for the two characters trim keeps is the banner everywhere.
    const own = (kind) => TRIMMED.has(cp) ? kind : "banner";
    const out = [
      c(n + " first, valid sequence", own("drawn"), seq(p)),
      c(n + " first, valid json", own("drawn"), goodJson(p)),
      c(n + " first, bad json", own("json"), badJson(p)),
      c(n + " first, bad yaml", own("yaml"), badYaml(p)),
      c(n + " first, bad ebnf", own("ebnf"), badEbnf(p)),
      c(n + " after blank lines at the start, bad json", own("json"), ["", "", ...badJson(p)]),
      c(n + " after a space and a tab at the start, bad json", own("json"), badJson(" \t" + p)),
      c(n + " after a comment line, valid sequence", "banner", [...COMMENT, ...seq(p)]),
      c(n + " after a comment line, valid json", "banner", [...COMMENT, ...goodJson(p)]),
      c(n + " after a comment line, bad json", "banner", [...COMMENT, ...badJson(p)]),
      c(n + " after a comment line, bad yaml", "banner", [...COMMENT, ...badYaml(p)]),
      c(n + " after a comment line, bad ebnf", "banner", [...COMMENT, ...badEbnf(p)]),
      c(n + " after a comment of several lines, bad json", "banner", [...BLOCK_COMMENT, ...badJson(p)]),
    ];
    if (cp === 0x3000 || cp === 0x200b) {
      const file = "start-" + cp.toString(16) + ".puml";
      out.push(
        c(n + " first in a uml directive, bad json", own("json"), [], { md: ["```{uml}", ...badJson(p), "```", ""] }),
        c(n + " first in a puml file, bad json", own("json"), [],
          { md: ["```{uml} " + file, "```", ""], files: { [file]: [...badJson(p), ""].join(NL) } }),
        c(n + " first in a fence of a list item, bad json", own("json"), [],
          { md: ["- item", "", "  ```plantuml", ...badJson(p).map((line) => "  " + line), "  ```", ""] }),
      );
    }
    return out;
  });
}

function rowCases() {
  const skipped = [...Array.from({ length: 0x21 }, (_, i) => i), 0xa0].flatMap((cp) => [
    c(U(cp) + " first, bad json", "json", badJson(ch(cp))),
    c(U(cp) + " after a comment line, bad json", "json", [...COMMENT, ...badJson(ch(cp))]),
  ]);
  const nulFiles = [
    c("U+0000 first in a puml file, bad json", "json", [],
      { md: ["```{uml} nul-first.puml", "```", ""], files: { "nul-first.puml": [...badJson(ch(0)), ""].join(NL) } }),
    c("U+0000 after a comment line in a puml file, bad json", "json", [],
      { md: ["```{uml} nul-later.puml", "```", ""], files: { "nul-later.puml": [...COMMENT, ...badJson(ch(0)), ""].join(NL) } }),
  ];
  const mixed = [c("tab, no-break space, U+0001, U+001F and space after a comment line, bad json", "json",
    [...COMMENT, ...badJson("\t" + ch(0xa0) + ch(1) + ch(0x1f) + " ")])];
  const refused = [
    ["backslash start json", ["\\startjson", BADJ, "\\endjson"]],
    ["backslash start json with an at end line", ["\\startjson", BADJ, "@endjson"]],
    ["backslash start uml", ["\\startuml", "Alice -> Bob: hi", "\\enduml"]],
    ["upper case START JSON", ["@STARTJSON", BADJ, "@ENDJSON"]],
    ["capital Start json", ["@Startjson", BADJ, "@endjson"]],
    ["upper case START UML", ["@STARTUML", "Alice -> Bob: hi", "@ENDUML"]],
    ["at space start json", ["@ startjson", BADJ, "@ endjson"]],
    ["at space start json with an end line", ["@ startjson", BADJ, "@endjson"]],
    ["at space start uml", ["@ startuml", "Alice -> Bob: hi", "@ enduml"]],
  ].flatMap(([name, lines]) => [
    c(name + ", first", "banner", lines),
    c(name + ", after a comment line", "banner", [...COMMENT, ...lines]),
  ]);
  const firstLine = [
    c("start line after a comment line, bad json", "json", [...COMMENT, ...badJson("")]),
    c("a comment line that holds a start word, then startjson", "json", ["' @startuml", ...badJson("")]),
    c("two start lines, json then uml", "json", [...badJson(""), "@startuml", "@enduml"]),
    c("two start lines, uml then json", "drawn", [...seq(""), ...badJson("")]),
  ];
  const inComment = [
    c("startjson5 inside a comment of several lines", "json", ["/' a", "@startjson5", "'/", BADJ]),
    c("startyamlx inside a comment of several lines", "yaml", ["/' a", "@startyamlx", "'/", ...BADY]),
    c("startebnf inside a comment of several lines", "ebnf", ["/'", "@startebnf", "'/", BADE]),
  ];
  const words = [
    ["startJSON5", "json", [BADJ], "json"], ["startjson_x", "json", [BADJ], "json"],
    ["startjsonyaml", "json", [BADJ], "json"], ["startJson", "json", [BADJ], "json"],
    ["startYAML", "yaml", BADY, "yaml"], ["startyaml_x", "yaml", BADY, "yaml"],
    ["startEBNF123", "ebnf", [BADE], "ebnf"], ["startEbnf", "ebnf", [BADE], "ebnf"],
  ].flatMap(([word, want, body, end]) => [
    c(word + " with an end line", want, ["@" + word, ...body, "@end" + end]),
    c(word + " with no end line", want, ["@" + word, ...body]),
  ]);
  return [...skipped, ...nulFiles, ...mixed, ...refused, ...firstLine, ...inComment, ...words];
}

const cases = { chars: charsCases, row: rowCases }[set]();

const verifier = path.join(__dirname, "..", "verifier");
const source = fs.readFileSync(path.join(verifier, "realflow.cjs"), "utf8");
const heading = (name) => "## " + name.replace(/[`*_<>\[\]#\\@'{}]/gu, " ");
const FIGURES_SRC = cases.map((entry, i) => ({
  word: "case" + i, kind: "plantuml",
  md: [heading(entry.name), "", ...(entry.md ?? ["```plantuml", ...entry.lines, "```", ""])],
}));
const helpers = source.slice(0, source.indexOf("(async () => {"))
  .replace('const [worktree, outDir, mode = "assert"] = process.argv.slice(2);', "")
  .replace(/const figures = mode === [^\n]*\n/u, "const figures = FIGURES_SRC;\n");
const requireHere = require;
const factory = new Function("require", "process", "__dirname", "console", "FIGURES_SRC", "worktree", "outDir", "mode",
  helpers + "\nreturn { chromium, buildPage, openPage, exportFile, pathToFileURL, root, workspace };");
const h = factory(requireHere, process, verifier, console, FIGURES_SRC, worktree, outDir, "probe");
for (const entry of cases) {
  for (const [name, text] of Object.entries(entry.files ?? {})) fs.writeFileSync(path.join(h.workspace, name), text);
}

// The characters before the start word, printable ASCII as written, the rest as <U+XXXX>.
const shown = (text) => {
  const at = text.search(/[@\\](?! ?end)\s?start/iu);
  const prefix = at < 0 ? text.slice(0, 12) : text.slice(0, at);
  return Array.from(prefix, (x) => {
    const cp = x.codePointAt(0);
    return cp >= 0x20 && cp < 0x7f ? x : "<" + U(cp) + ">";
  }).join("");
};

const read = (page) => page.evaluate(() => [...document.querySelectorAll(".myst-plantuml-diagram")].map((d) => {
  const s = d.parentElement.querySelector(":scope > details.myst-plantuml-source");
  const src = d.querySelector("img")?.getAttribute("src");
  const svg = src ? decodeURIComponent(src.slice(src.indexOf(",") + 1)) : "";
  const says = svg ? [...new DOMParser().parseFromString(svg, "image/svg+xml").querySelectorAll("text")].map((e) => e.textContent).join(" ") : "";
  return {
    state: d.getAttribute("data-render-state"), dark: d.getAttribute("data-plantuml-dark"), picture: Boolean(src),
    display: s ? getComputedStyle(s).display : "NO-DETAILS", open: s ? s.open : null,
    after: s ? Boolean(d.compareDocumentPosition(s) & Node.DOCUMENT_POSITION_FOLLOWING) : false,
    says: says.replace(/\s+/g, " "), message: d.querySelector("p")?.textContent ?? "", src: src ?? "",
  };
}));

const pictureOf = (row) => {
  if (!row.picture) return "message";
  const compact = row.says.replace(/\s+/gu, "");
  if (/\[From[^[\]]*\(line\d+\)\]/u.test(compact)) return "banner";
  if (compact.includes("DiagramnotsupportedbythisreleaseofPlantUML")) return "unsupported";
  if (compact.includes("YourdatadoesnotsoundlikeJSONdata")) return "json";
  if (compact.includes("YourdatadoesnotsoundlikeYAMLdata")) return "yaml";
  if (compact.includes("Syntaxerror!")) return "ebnf";
  return compact ? "drawn" : "empty";
};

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
  let bad = 0;
  console.log(`probe_r8 set=${set} cases=${cases.length} engine=@plantuml/core ${require(path.join(worktree, "node_modules", "@plantuml", "core", "package.json")).version}`);
  try {
    for (const themeId of themeList.split(",")) {
      const pagePath = await h.buildPage(set + "-" + themeId, "builtin", true);
      // The text each diagram element holds before any script runs: what render() reads.
      const still = await noJs.newPage();
      await still.goto(h.pathToFileURL(pagePath).href);
      const texts = await still.evaluate(() => [...document.querySelectorAll(".myst-plantuml-diagram")].map((d) => d.textContent));
      await still.close();
      const { page, problems } = await h.openPage(browser, pagePath, themeId);
      await page.waitForFunction(({ n, dark }) => {
        const all = [...document.querySelectorAll(".myst-plantuml-diagram")];
        return all.length === n && all.every((d) => d.hasAttribute("data-render-state") && d.getAttribute("data-plantuml-dark") === dark);
      }, { n: cases.length, dark: String(themeId === "dark") }, { timeout: 480_000 })
        .catch((error) => console.log("WAIT: " + error.message.split("\n")[0]));
      await page.waitForTimeout(4000);
      const preview = await read(page);
      const previewClicks = await clicks(page);
      const exported = await h.exportFile(page, set + "-" + themeId);
      const scripts = (fs.readFileSync(exported.target, "utf8").match(/<script/giu) || []).length;
      const reader = await noJs.newPage();
      await reader.goto(h.pathToFileURL(exported.target).href);
      const out = await read(reader);
      const exportClicks = await clicks(reader);
      await reader.close();
      console.log(`== ${set} ${themeId}: figures ${preview.length}/${cases.length}, export ok=${exported.ok} scripts=${scripts}, pageErrors=${JSON.stringify(problems)}`);
      cases.forEach((entry, i) => {
        const p = preview[i] ?? {}; const e = out[i] ?? {};
        const failed = p.state === "error" || p.state === "unavailable";
        const agree = (r) => r.display === (failed ? "block" : "none") && r.open === false && r.after === true;
        const consistent = agree(p) && agree(e) && p.state === e.state && p.src === e.src && p.dark === String(themeId === "dark")
          && (failed ? previewClicks[i] === true && exportClicks[i] === true : previewClicks[i] === null && exportClicks[i] === null);
        const picture = pictureOf(p);
        const wantState = entry.want === "drawn" ? "rendered" : "error";
        const ok = consistent && p.state === wantState && picture === entry.want;
        if (!ok) bad += 1;
        const raw = texts[i] ?? "";
        console.log([ok ? "ok " : "BAD", themeId, "#" + i, entry.name, "| want", entry.want, "| got", p.state, picture,
          "| page=[" + shown(raw) + "] trim=[" + shown(raw.trim()) + "]",
          "| prev=" + p.display, "exp=" + e.display, "click=" + previewClicks[i] + "/" + exportClicks[i], consistent ? "" : "INCONSISTENT",
          "|", (p.says || p.message || "").slice(0, 150)].join(" "));
      });
      await page.close();
    }
  } finally {
    await browser.close();
  }
  console.log(`== ${set}: mismatches ${bad}`);
})().catch((error) => { console.error(error); process.exit(1); });
