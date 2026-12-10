// Verifier probe: on the built preview page of the head, screenshot the pending link's cell with
// the head's anchor, then with the base's markup (a span with tabindex 0, as 5e18bc12 renders it),
// and compare, per theme mode, with and without the OS forced-colours mode. Run from the worktree root.
const path = require("node:path");
const fs = require("node:fs");
const { test } = require("node:test");
const from = (file) => require(path.resolve("out", file));
const { buildPage, drawn, launch, openPage } = from("test/page/chromiumPage.js");

const link = {
  value: "docs/pending.md", fieldPath: "reference", arrayIndex: undefined, syntax: "plain",
  resolution: "document-relative", target: "docs/pending.md", normalizedTarget: "docs/pending.md",
  resolvedPath: undefined, query: undefined, fragment: undefined, label: undefined,
  status: "pending", code: undefined, severity: undefined, message: "",
};
const properties = {
  present: true,
  fields: [{ name: "reference", value: link.value, valueKind: "scalar", nullable: false, fieldType: "text",
    doc: null, enums: null, issues: [], known: true, linkResults: [link] }],
  orderMode: "yaml", schemaFound: false, missingRequiredFields: [], info: [],
  summary: { errors: 0, warnings: 0, infos: 0 },
};
const vscodeLinks = "a, a code { color: var(--vscode-textLink-foreground); } a:hover { color: var(--vscode-textLink-activeForeground); } a:focus { outline: 1px solid -webkit-focus-ring-color; outline-offset: -1px; }";
const hosts = {
  dark: { "editor-foreground": "#cccccc", "textLink-foreground": "#4daafc", "textLink-activeForeground": "#4daafc" },
  light: { "editor-foreground": "#3b3b3b", "textLink-foreground": "#005fb8", "textLink-activeForeground": "#005fb8" },
};
const selector = "[data-okf-properties] [data-okf-link-status=\"pending\"]";

test("probe", async (t) => {
  const browser = await launch(t);
  if (!browser) return;
  try {
    const pagePath = await buildPage("Intro.\n", properties);
    for (const forced of ["none", "active"]) {
      for (const [mode, host] of [["current", "dark"], ["current", "light"], ["dark", "dark"], ["white", "dark"], ["cream", "dark"]]) {
        const page = await openPage(browser, pagePath);
        await page.emulateMedia({ forcedColors: forced });
        await page.evaluate(([css, mode, host, variables]) => {
          const sheet = new CSSStyleSheet();
          sheet.replaceSync(css + " .okf-link-spinner { animation: none !important; } * { transition: none !important; }");
          document.adoptedStyleSheets = [sheet, ...document.adoptedStyleSheets];
          document.documentElement.setAttribute("data-sphinx-preview-theme-mode", mode);
          document.body.classList.remove("vscode-dark", "vscode-light");
          document.body.classList.add(`vscode-${host}`);
          for (const [name, value] of Object.entries(variables)) document.documentElement.style.setProperty(`--vscode-${name}`, value);
          // Freeze the spinner so that two screenshots compare.
          const still = document.createElement("style");
          still.textContent = ".okf-link-spinner { animation: none !important; }";
          document.head.append(still);
        }, [vscodeLinks, mode, host, hosts[host]]);
        const read = () => page.evaluate((selector) => {
          const element = document.querySelector(selector);
          const style = getComputedStyle(element);
          return { tag: element.tagName, color: style.color, cursor: style.cursor, display: style.display, font: style.font };
        }, selector);
        const shoot = async () => {
          await page.mouse.move(0, 0);
          await page.evaluate(() => document.activeElement && document.activeElement.blur());
          await drawn(page);
          return page.locator(selector).locator("xpath=ancestor::tr[1]").screenshot();
        };
        const head = await read();
        const headImage = await shoot();
        await page.evaluate((selector) => {
          const anchor = document.querySelector(selector);
          const span = document.createElement("span");
          span.className = anchor.className;
          span.setAttribute("data-okf-link-status", "pending");
          span.setAttribute("aria-busy", "true");
          span.setAttribute("tabindex", "0");
          span.innerHTML = anchor.innerHTML;
          anchor.replaceWith(span);
        }, selector);
        const base = await read();
        const baseImage = await shoot();
        fs.mkdirSync("out/reports/probe",{recursive:true});fs.writeFileSync(`out/reports/probe/${forced}-${mode}-${host}-head.png`,headImage);fs.writeFileSync(`out/reports/probe/${forced}-${mode}-${host}-base.png`,baseImage);console.log(JSON.stringify({ forced, mode, host, sameRowPixels: Buffer.compare(headImage, baseImage) === 0, head, base: { tag: base.tag, color: base.color, cursor: base.cursor, display: base.display }, sameFont: head.font === base.font }, (key, value) => (key === "font" ? undefined : value)));
        await page.close();
      }
    }
  } finally {
    await browser.close();
  }
});
