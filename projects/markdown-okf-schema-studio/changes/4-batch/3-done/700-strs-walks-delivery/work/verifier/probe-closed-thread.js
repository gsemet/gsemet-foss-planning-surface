// Calls the agent's `reply` action on a resolved thread, through the built plugin of the current folder.
// usage (cwd = the checkout whose plugin is built): node probe-closed-thread.js <CR worktree>
const fs = require("node:fs/promises");
const os = require("node:os");
const path = require("node:path");

const head = process.argv[2];
const { installPlugin } = require(path.join(head, "out/test/embed/copilotStandIn.js"));
const { serializeThreadBlock } = require(path.join(head, "out/src/core/comments/inFileFormat.js"));

(async () => {
  const root = await fs.realpath(await fs.mkdtemp(path.join(os.tmpdir(), "studio-probe-")));
  const workspace = path.join(root, "workspace");
  await fs.mkdir(workspace);
  const file = path.join(workspace, "doc.md");
  const comment = { id: "c_user", author: "Reviewer", body: "Please explain.", createdAt: "2026-12-18T10:00:00.000Z" };
  await fs.writeFile(file, `# A document\n\nA paragraph.\n\n${serializeThreadBlock("t_closed", true, [comment], "\n")}\n`);
  const plugin = await installPlugin(root, workspace, path.join(root, "session"));
  try {
    await plugin.open("studio", { path: "doc.md", userName: "Reviewer" });
    const before = await fs.readFile(file, "utf8");
    const { thread } = await plugin.action("studio", "comments", { threadId: "t_closed" });
    console.log(`thread resolved: ${thread.resolved}, comments: ${thread.comments.length}`);
    try {
      const answer = await plugin.action("studio", "reply", { threadId: "t_closed", commentId: "c_user", body: "Too late." });
      console.log(`reply: ACCEPTED ${JSON.stringify(answer)}`);
    } catch (error) {
      console.log(`reply: REFUSED (${error.code ?? error.status ?? "no code"}) ${error.message}`);
    }
    const after = await fs.readFile(file, "utf8");
    console.log(`file: ${after === before ? "UNCHANGED" : "CHANGED"} (${before.length} -> ${after.length} characters), holds "Too late.": ${after.includes("Too late.")}`);
  } finally {
    await plugin.dispose();
    await fs.rm(root, { recursive: true, force: true });
  }
})().catch((error) => { console.error(error); process.exit(1); });
