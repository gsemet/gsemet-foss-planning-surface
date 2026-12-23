// Throwaway check of CR-672, Evidence point 1: the seven cases drawn in the real preview page by the
// bundled PlantUML engine, light and dark, read by data-render-state.
// Run after `npm run compile` in the worktree:
//   node --import file:///<worktree>/scripts/register-myst-patches.mjs seven-cases.js <worktree>
const path = require("node:path");
const { execFileSync } = require("node:child_process");

const worktree = path.resolve(process.argv[2]);
const { openPreviewPage } = require(path.join(worktree, "out/test/page/chartPage.js"));
const engine = require(path.join(worktree, "node_modules/@plantuml/core/package.json")).version;
const commit = execFileSync("git", ["-C", worktree, "rev-parse", "HEAD"], { encoding: "utf8" }).trim();

const CASES = [
  ["banner, in the line that fails", ["@startuml", "this is not plantuml [From textarea (line 3) ] (((", "@enduml"]],
  ["banner, on the @start line", ["@startuml [From textarea (line 3) ]", "Alice -> -> Bob", "@enduml"]],
  ["banner, in the link tooltip of a title", ["@startuml", "title [[http://example.com{[From textarea (line 3) ]} t]]", "Alice -> -> Bob", "@enduml"]],
  ["unsupported kind, on the @start line", ["@startflow Diagram not supported by this release of PlantUML Sorry, but the following directive", "((((", "@endflow"]],
  ["EBNF, in a rule after the one that fails", ["@startebnf", 'a = [ "x" ;', 'b = "Syntax error!" ;', "@endebnf"]],
  ["EBNF, in a title after it", ["@startebnf", 'a = [ "x" ;', "title Syntax error!", "@endebnf"]],
  ["EBNF, in a comment after it", ["@startebnf", 'a = [ "x" ;', "(* Syntax error! *)", "@endebnf"]],
];

const DOCUMENT = ["# Cases", "", ...CASES.flatMap(([, source]) => ["```plantuml", ...source, "```", ""])].join("\n");

async function main() {
  console.log(`engine: @plantuml/core ${engine}`);
  console.log(`commit: ${commit}`);
  let unexpected = 0;
  for (const themeId of ["light", "dark"]) {
    const opened = await openPreviewPage(DOCUMENT, {}, themeId, undefined, "plantuml");
    if (!opened) throw new Error("no Chromium can start here");
    try {
      await opened.page.waitForFunction(({ count, dark }) => document.querySelectorAll(".myst-plantuml-diagram[data-render-state]").length === count
        && [...document.querySelectorAll(".myst-plantuml-diagram")].every((diagram) => diagram.getAttribute("data-plantuml-dark") === dark),
      { count: CASES.length, dark: String(themeId === "dark") }, { timeout: 60_000 });
      const rows = await opened.page.evaluate(() => [...document.querySelectorAll(".myst-plantuml-diagram")].map((diagram) => ({
        state: diagram.getAttribute("data-render-state"),
        dark: diagram.getAttribute("data-plantuml-dark"),
        pictures: diagram.querySelectorAll("img.myst-plantuml-image").length,
      })));
      rows.forEach((row, index) => {
        if (row.state !== "error") unexpected += 1;
        console.log(`${themeId}: ${CASES[index][0]}: state=${row.state} pictures=${row.pictures} data-plantuml-dark=${row.dark}`);
      });
    } finally {
      await opened.close();
    }
  }
  console.log(`renders not in state error: ${unexpected} of ${CASES.length * 2}`);
}

main().catch((error) => {
  console.error(error);
  process.exit(1);
});
