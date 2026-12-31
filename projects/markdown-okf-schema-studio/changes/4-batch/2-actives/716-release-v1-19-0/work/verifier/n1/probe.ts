import { planNewThread } from "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-716/src/core/comments/inFilePlacement";
void (async () => {
  const thread = { id: "c1", resolved: false, comments: [{ id: "m1", author: "a", createdAt: "2026-12-31T00:00:00Z", body: "x" }] };
  const cases: [string, string][] = [
    ["percent line directly after the block", "alpha\n% note\n"],
    ["blank line between block and percent line", "alpha\n\n% note\n"],
  ];
  for (const [name, source] of cases) {
    const start = source.indexOf("alpha");
    const result = await planNewThread(source, { kind: "offsets", start, end: start + 5 }, thread);
    console.log(name, "=>", "refused" in result ? "refused: " + result.refused : "placed");
  }
})();
