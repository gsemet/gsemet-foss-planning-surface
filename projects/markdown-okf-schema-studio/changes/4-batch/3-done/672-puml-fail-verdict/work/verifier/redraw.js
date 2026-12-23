// Verifier's own re-draw for CR-672: the seven cases of Evidence 1, the five extra forms the log
// entry states, and two controls that must end "rendered" (so the probe can tell the states apart).
// Reads out/test/page/chartPage.js of the worktree; writes nothing in the worktree.
//   node --import file:///<worktree>/scripts/register-myst-patches.mjs redraw.js <worktree>
const path = require("node:path");
const { execFileSync } = require("node:child_process");

const worktree = path.resolve(process.argv[2]);
const { openPreviewPage } = require(path.join(worktree, "out/test/page/chartPage.js"));
const engine = require(path.join(worktree, "node_modules/@plantuml/core/package.json")).version;
const commit = execFileSync("git", ["-C", worktree, "rev-parse", "HEAD"], { encoding: "utf8" }).trim();

const uml = (...lines) => ["@startuml", ...lines, "@enduml"];
const ebnf = (...lines) => ["@startebnf", ...lines, "@endebnf"];
const TOOLTIP = "[[http://example.com{[From textarea (line 3) ]} t]]";
const BAD_RULE = 'a = [ "x" ;';

// [group, name, source, expected state]
const CASES = [
  ["seven", "banner, in the line that fails", uml("this is not plantuml [From textarea (line 3) ] ((("), "error"],
  ["seven", "banner, on the @start line", ["@startuml [From textarea (line 3) ]", "Alice -> -> Bob", "@enduml"], "error"],
  ["seven", "banner, in the link tooltip of a title", uml(`title ${TOOLTIP}`, "Alice -> -> Bob"), "error"],
  ["seven", "unsupported kind, on the @start line", ["@startflow Diagram not supported by this release of PlantUML Sorry, but the following directive", "((((", "@endflow"], "error"],
  ["seven", "EBNF, in a rule after the one that fails", ebnf(BAD_RULE, 'b = "Syntax error!" ;'), "error"],
  ["seven", "EBNF, in a title after it", ebnf(BAD_RULE, "title Syntax error!"), "error"],
  ["seven", "EBNF, in a comment after it", ebnf(BAD_RULE, "(* Syntax error! *)"), "error"],
  ["extra", "banner, link tooltip in a message before the failing line", uml(`Alice -> Bob : ${TOOLTIP}`, "Alice -> -> Bob"), "error"],
  ["extra", "banner, link tooltip in a note before the failing line", uml(`note over Alice : ${TOOLTIP}`, "Alice -> -> Bob"), "error"],
  ["extra", "EBNF, in a legend after the rule that fails", ebnf(BAD_RULE, "legend", "Syntax error!", "end legend"), "error"],
  ["extra", "EBNF, in a header after it", ebnf(BAD_RULE, "header Syntax error!"), "error"],
  ["extra", "EBNF, in a caption after it", ebnf(BAD_RULE, "caption Syntax error!"), "error"],
  ["control", "a valid diagram", uml("Alice -> Bob: hello"), "rendered"],
  ["control", "EBNF, message in the rule that fails (a form that counts as drawn)", ebnf('a = [ "Syntax error!" ;'), "rendered"],
];

const DOCUMENT = ["# Cases", "", ...CASES.flatMap(([, , source]) => ["```plantuml", ...source, "```", ""])].join("\n");

async function main() {
  console.log(`engine: @plantuml/core ${engine}`);
  console.log(`commit: ${commit}`);
  const total = {};
  const off = {};
  for (const themeId of ["light", "dark"]) {
    const opened = await openPreviewPage(DOCUMENT, {}, themeId, undefined, "plantuml");
    if (!opened) throw new Error("no Chromium can start here");
    try {
      await opened.page.waitForFunction(({ count, dark }) => document.querySelectorAll(".myst-plantuml-diagram[data-render-state]").length === count
        && [...document.querySelectorAll(".myst-plantuml-diagram")].every((diagram) => diagram.getAttribute("data-plantuml-dark") === dark),
      { count: CASES.length, dark: String(themeId === "dark") }, { timeout: 120_000 });
      const rows = await opened.page.evaluate(() => [...document.querySelectorAll(".myst-plantuml-diagram")].map((diagram) => ({
        state: diagram.getAttribute("data-render-state"),
        dark: diagram.getAttribute("data-plantuml-dark"),
        pictures: diagram.querySelectorAll("img.myst-plantuml-image").length,
      })));
      rows.forEach((row, index) => {
        const [group, name, , expected] = CASES[index];
        total[group] = (total[group] ?? 0) + 1;
        off[group] = (off[group] ?? 0) + (row.state === expected ? 0 : 1);
        console.log(`${themeId}: [${group}] ${name}: state=${row.state} expected=${expected} pictures=${row.pictures} data-plantuml-dark=${row.dark}`);
      });
      console.log(`${themeId}: page problems: ${opened.problems.length}${opened.problems.length ? " " + JSON.stringify(opened.problems) : ""}`);
    } finally {
      await opened.close();
    }
  }
  for (const group of Object.keys(total)) console.log(`${group}: renders off the expected state: ${off[group]} of ${total[group]}`);
}

main().catch((error) => {
  console.error(error);
  process.exit(1);
});
