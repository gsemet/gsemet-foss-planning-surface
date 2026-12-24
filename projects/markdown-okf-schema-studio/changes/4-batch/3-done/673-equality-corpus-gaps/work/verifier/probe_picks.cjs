// Which paragraphs of docs/how-we-test.md the equality tests pick, before and after the change.
// Run from the CR worktree: node probe_picks.cjs <baseSha>
const { execFileSync } = require("node:child_process");
const show = (ref) => execFileSync("git", ["show", `${ref}:docs/how-we-test.md`], { encoding: "utf8" }).replace(/\r\n/gu, "\n");
const patternOf = (ref) => {
  const source = execFileSync("git", ["show", `${ref}:test/page/editEqualityCorpus.ts`], { encoding: "utf8" });
  const literal = source.match(/^const PROSE = \/(.*)\/u;\r?$/mu)[1];
  return new RegExp(literal, "u");
};
for (const [label, ref] of [["before", process.argv[2]], ["after", "HEAD"]]) {
  const pattern = patternOf(ref);
  const prose = show(ref).split("\n\n").filter((part) => pattern.test(part));
  console.log(`== ${label} ${ref}: pattern ${pattern}, ${prose.length} paragraphs`);
  for (const [place, part] of [["first", prose[0]], ["middle", prose[Math.floor(prose.length / 2)]], ["last", prose[prose.length - 1]]]) {
    console.log(`  ${place}: ${JSON.stringify(part.slice(0, 70))}`);
  }
}
