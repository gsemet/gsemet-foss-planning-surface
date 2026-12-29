// usage: node --import ./scripts/register-myst-patches.mjs c4-name.cjs <root> <scratchDir>
// The real StudioActivation over the fake vscode module; the fake Git extension runs real `git config`
// processes in a scratch repository, with a scratch global configuration (made-up names).
const fs = require("node:fs");
const path = require("node:path");
const { execFileSync } = require("node:child_process");
const { test } = require("node:test");
const [root, scratch] = process.argv.slice(2);
const h = require(path.resolve(root, "out/test/host/lifeReqHarness.js"));
const repo = path.join(scratch, "repo");
const globalFile = path.join(scratch, "gitconfig-global");
fs.rmSync(repo, { recursive: true, force: true });
fs.mkdirSync(repo, { recursive: true });
fs.writeFileSync(globalFile, "[user]\n\tname = Probe Global\n");
process.env.GIT_CONFIG_GLOBAL = globalFile;
process.env.GIT_CONFIG_NOSYSTEM = "1";
const git = (...args) => execFileSync("git", ["-C", repo, ...args], { encoding: "utf8", env: process.env });
git("init", "-q");
git("config", "--local", "user.name", "Probe Local");
let calls = [];
const listeners = new Set();
const repository = () => ({
  rootUri: { fsPath: repo },
  show: async () => "",
  getConfig: async (key) => { calls.push("local"); try { return git("config", "--get", "--local", key).trim(); } catch { return ""; } },
  getGlobalConfig: async (key) => { calls.push("global"); try { return git("config", "--get", "--global", key).trim(); } catch { return ""; } },
  state: { HEAD: { commit: "c" }, onDidChange: (l) => { listeners.add(l); return { dispose: () => listeners.delete(l) }; } },
});
const extension = { isActive: true, activate: async () => {}, exports: { getAPI: () => ({ getRepository: () => repository() }) } };
const extensions = h.fake.vscode.extensions;
extensions.getExtension = (id) => (id === "vscode.git" ? extension : undefined);
const authorOf = (html) => /threadAuthor(?:&quot;|"):(?:&quot;|")(.*?)(?:&quot;|")/u.exec(html)?.[1];

test("probe", async (t) => {
  const studio = h.start(t);
  const file = h.writeFile("# Side\n\nText.\n");
  const { document, panel } = await studio.openSide(file);
  await studio.settle();
  const count = () => ({ local: calls.filter((c) => c === "local").length, global: calls.filter((c) => c === "global").length });
  const say = (label, extra = {}) => console.log(label.padEnd(58), JSON.stringify({ ...count(), ...extra }));
  say("after opening the side preview");
  const renders = async (n, tag) => {
    for (let i = 0; i < n; i += 1) {
      const before = panel.posted.length + panel.htmlAssignments.length;
      h.fake.controls.changeDocument(document, `# Side\n\nText ${tag} ${i}.\n`);
      await studio.advance(600);
      await studio.until(() => panel.posted.length + panel.htmlAssignments.length > before, "a render");
      // A full page load, which is when the page's runtime context (with the author) is built.
      studio.manager.choices.refreshThreadAuthor(document.uri.toString());
      await studio.settle();
    }
  };
  const author = () => studio.manager.choices.threadAuthor;
  await renders(5, "a");
  say("after 5 edits, each rendered", { author: author() });
  h.fake.controls.events.changeConfiguration.fire({ affectsConfiguration: () => false });
  await studio.settle();
  await renders(5, "b");
  say("after a settings change + 5 renders", { author: author() });
  for (const l of [...listeners]) l();
  await studio.settle();
  await renders(5, "c");
  say("after a repository state change + 5 renders", { author: author(), listeners: listeners.size });
  const other = h.newPanel("markdown-okf-schema-studio.editor");
  const otherDocument = await h.fake.controls.showDocument(h.writeFile("# Editor\n\nText.\n"));
  await h.captured.provider.resolveCustomTextEditor(otherDocument, other);
  await studio.renderDone(other);
  await studio.settle();
  await renders(5, "d");
  say("after another preview opens + 5 renders", { author: author() });
  // The repository sets no name of its own: the global one, after an event.
  git("config", "--local", "--unset", "user.name");
  await renders(2, "e");
  say("local name removed by git config only, 2 renders", { author: author() });
  for (const l of [...listeners]) l();
  await studio.settle();
  await renders(5, "f");
  say("after the next state change + 5 renders", { author: author() });
});
