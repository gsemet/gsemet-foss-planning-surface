// Replays commentOnCode() of test/integration/commentWrite.test.ts on the in-memory host, against the
// compiled out/ of the CR worktree. From the worktree root:
// node --import ./scripts/register-myst-patches.mjs <this file> <worktree root>
// (needs `npm run compile` done in that worktree). Writes nothing.
const path = require("node:path");

const root = path.resolve(process.argv[2]);
const load = (name) => require(path.join(root, "out", name));
const { setup, postNow, lastThreads } = load("test/session/commentHarness");
const { readThreadSource } = load("src/core/comments/inFileSource");

(async () => {
  const s = setup();
  const document = s.openDocument("# Notes\n\n```py\nfirst = 1\nanswer = 42\n```\n");
  const preview = s.preview();
  await s.send("previewCommentCreate", {
    selection: { kind: "block", line: 3, endLine: 6 },
    target: { kind: "code", block: 1, start: { line: 2, column: 1 }, end: { line: 2, column: 6 }, text: "answer" },
    body: "Why this value?",
    revision: document.revision,
  }, preview);

  const result = s.posted.filter((message) => message.type === "previewCommentResult").at(-1);
  console.log("create result: ok=%s kind=%s threadId=%s reason=%s", result.ok, result.kind, result.threadId, result.reason);

  const saved = document.getText();
  const realId = (await readThreadSource(saved)).threads[0].id;
  for (const [label, id] of [["threadId of the result (what the test does)", result.threadId], ["id read from the document", realId]]) {
    console.log("start marker before block, %s: %s", label, saved.includes(`<!-- COMMENT:${id}:start -->\n`));
  }
  console.log("code unchanged:", saved.includes("```py\nfirst = 1\nanswer = 42\n```"));
  console.log("target element:", saved.includes('<target kind="code" block="1" start="2:1" end="2:6">\nanswer\n</target>'));

  const show = async (label) => {
    await postNow(s, preview);
    const [thread] = lastThreads(s);
    console.log("%s: %j targetNotFound=%s", label, thread.target, thread.targetNotFound);
  };
  const edit = async (from, to) => {
    const start = document.getText().indexOf(from);
    await s.store.applyEdits(document, [{ start, end: start + from.length, text: to }], {});
  };
  await show("after create (test expects 10..16)");
  await edit("first = 1", "# a new first line\nfirst = 1");
  await show("line added above (test expects 29..35)");
  await edit("answer = 42", "reply = 42");
  await show("passage gone (test expects targetNotFound)");
  s.controller.clear(preview);
})();
