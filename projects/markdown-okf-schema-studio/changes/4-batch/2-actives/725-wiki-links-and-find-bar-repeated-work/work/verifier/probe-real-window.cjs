"use strict";
// CR-725 verifier probe, one real VS Code window on a tiny workspace, no timing:
// - wiki links: a file created where files.watcherExclude hides it from the watcher shows whether a
//   link check searches again (a search sees it, a kept result does not);
// - find bar: how many top-level blocks have their child nodes read by each action.
// Run: node probe-real-window.cjs <worktree> <Code.exe>   (after compile and bundle).
const fs = require("node:fs");
const path = require("node:path");

const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
const PARAGRAPHS = 40;

async function run() {
  const vscode = require("vscode");
  const { chromium } = require(process.env.PROBE_PLAYWRIGHT);
  const workspace = process.env.PROBE_WORKSPACE;
  const log = [];
  const say = (line) => {
    log.push(line);
    fs.writeFileSync(process.env.PROBE_RESULT, `${log.join("\n")}\n`);
  };

  const document = await vscode.workspace.openTextDocument(path.join(workspace, "doc.md"));
  await vscode.window.showTextDocument(document);
  await vscode.commands.executeCommand("markdown-okf-schema-studio.openPreview");
  const browser = await chromium.connectOverCDP(`http://127.0.0.1:${process.env.PROBE_CDP_PORT}`);
  let frame;
  let page;
  for (let attempt = 0; attempt < 600 && !frame; attempt += 1) {
    for (const candidatePage of browser.contexts().flatMap((context) => context.pages())) {
      for (const candidate of candidatePage.frames()) {
        try {
          if (await candidate.locator("#sphinx-myst-preview-content").count() > 0) {
            frame = candidate;
            page = candidatePage;
          }
        } catch {
          // a frame that detaches while it is probed
        }
      }
    }
    if (!frame) await sleep(100);
  }
  if (!frame) throw new Error("no preview frame");
  await frame.waitForFunction(() => {
    const links = [...window.document.querySelectorAll("a[data-sphinx-preview-navigation]")];
    return links.length === 2 && links.every((link) => link.hasAttribute("data-sphinx-preview-link-state"));
  }, undefined, { timeout: 60_000 });
  await sleep(3000);

  // --- wiki links ---
  const focus = async (what) => {
    await sleep(2500);
    const answers = await frame.evaluate(() => new Promise((resolve, reject) => {
      const found = {};
      const listener = (event) => {
        if (event.data?.type !== "previewLinkTargets") return;
        for (const target of event.data.targets) found[target.request] = target.kind;
        if (Object.keys(found).length < 2) return;
        window.removeEventListener("message", listener);
        resolve(found);
      };
      window.addEventListener("message", listener);
      setTimeout(() => reject(new Error("no link answer")), 30_000);
      window.dispatchEvent(new Event("focus"));
    }));
    say(`links | ${what} | Alpha=${answers["wiki:Alpha"]} Nowhere=${answers["wiki:Nowhere"]}`);
  };
  const file = (name) => path.join(workspace, name);
  await focus("start: one Alpha.md, no Nowhere.md");
  fs.writeFileSync(file("hidden/Alpha.md"), "# Second Alpha\n");
  fs.writeFileSync(file("hidden/Nowhere.md"), "# Nowhere\n");
  await focus("after hidden/Alpha.md and hidden/Nowhere.md (not reported by the watcher)");
  fs.writeFileSync(file("seen.md"), "# Seen\n");
  await focus("after seen.md is created (reported by the watcher)");
  fs.rmSync(file("hidden/Nowhere.md"));
  await focus("after hidden/Nowhere.md, the kept answer, is deleted (not reported)");

  // --- find bar ---
  await frame.locator("#sphinx-myst-preview-content h1").click();
  await page.keyboard.press("Control+f");
  await frame.waitForSelector("[data-find-input]", { timeout: 15_000 });
  await sleep(500);
  const top = await frame.evaluate(() => window.document.getElementById("sphinx-myst-preview-content").children.length);
  say(`find | top-level blocks in the page: ${top}`);
  const start = () => frame.evaluate(() => {
    const read = new Set();
    const native = Object.getOwnPropertyDescriptor(Node.prototype, "childNodes");
    Object.defineProperty(Node.prototype, "childNodes", {
      configurable: true,
      get() {
        if (this.parentNode?.id === "sphinx-myst-preview-content") read.add(this);
        return native.get.call(this);
      },
    });
    window.__read = () => {
      Object.defineProperty(Node.prototype, "childNodes", native);
      return read.size;
    };
  });
  const measure = async (what, act) => {
    await start();
    await act();
    await sleep(800);
    const read = await frame.evaluate(() => window.__read());
    const count = await frame.locator("[data-find-count]").textContent();
    say(`find | ${what} | blocks read: ${read} | count: ${count}`);
  };
  const input = frame.locator("[data-find-input]");
  await measure("first character", () => input.pressSequentially("n"));
  await measure("five more characters", () => input.pressSequentially("eedle"));
  await measure("case option on and off", async () => {
    await frame.locator("[data-find-case]").click();
    await frame.locator("[data-find-case]").click();
  });
  await measure("Enter, Shift+Enter, Next", async () => {
    await input.press("Enter");
    await input.press("Shift+Enter");
    await frame.locator("[data-find-next]").click();
  });
  // A real content update: the source document is edited, the host renders it and patches the page.
  const edit = async (from, to) => {
    const current = await vscode.workspace.openTextDocument(path.join(workspace, "doc.md"));
    const offset = current.getText().indexOf(from);
    if (offset < 0) throw new Error(`no ${from}`);
    const change = new vscode.WorkspaceEdit();
    change.replace(current.uri, new vscode.Range(current.positionAt(offset), current.positionAt(offset + from.length)), to);
    await vscode.workspace.applyEdit(change);
    await frame.waitForFunction((text) => window.document.body.textContent.includes(text), to, { timeout: 30_000 });
  };
  await measure("one paragraph edited in the source (whole update, the search it runs included)",
    () => edit("Paragraph 11 holds a needle.", "Paragraph 11 holds a nail."));
  await measure("search again after that edit", async () => {
    await frame.locator("[data-find-case]").click();
    await frame.locator("[data-find-case]").click();
  });
  await measure("lines added above with no new block", () => edit("Paragraph 1 holds a needle.", "Paragraph 1\nholds a needle."));
  await input.press("Escape");
  await sleep(800);
  await edit("Paragraph 21 holds a needle.", "Paragraph 21 holds a haystack.");
  await sleep(800);
  await frame.locator("#sphinx-myst-preview-content h1").click();
  await measure("closed, edited, then opened again (with the search it runs) and a new query", async () => {
    await page.keyboard.press("Control+f");
    await sleep(500);
    await input.fill("haystack");
  });
  await browser.close();
}

async function main() {
  delete process.env.ELECTRON_RUN_AS_NODE;
  const worktree = path.resolve(process.argv[2]);
  const executable = path.resolve(process.argv[3]);
  const nodeModules = path.resolve(process.argv[4]);
  const scratch = path.resolve(process.argv[5]);
  const shared = (name) => require(path.join(worktree, "out", "test", "shared", name));
  const { runTests } = require(path.join(nodeModules, "@vscode", "test-electron"));
  const { testProfileLaunchArgs, writeTestProfileSettings } = shared("testProfile.js");
  const { createRunDirectories, freePort, newInstanceId } = shared("runIsolation.js");

  fs.mkdirSync(scratch, { recursive: true });
  const workspace = fs.mkdtempSync(path.join(scratch, "ws-"));
  const directories = createRunDirectories(newInstanceId());
  const resultFile = path.join(workspace, "..", `result-${path.basename(workspace)}.txt`);
  try {
    for (const folder of [".vscode", "a", "hidden"]) fs.mkdirSync(path.join(workspace, folder));
    fs.writeFileSync(path.join(workspace, ".vscode", "settings.json"),
      JSON.stringify({ "files.watcherExclude": { "**/hidden/**": true } }));
    fs.writeFileSync(path.join(workspace, "a", "Alpha.md"), "# Alpha\n");
    const paragraphs = Array.from({ length: PARAGRAPHS }, (_, index) => `Paragraph ${index + 1} holds a needle.`);
    fs.writeFileSync(path.join(workspace, "doc.md"), `# Probe\n\n[[Alpha]] [[Nowhere]]\n\n${paragraphs.join("\n\n")}\n`);
    writeTestProfileSettings(directories.userDataDirectory);
    const port = await freePort();
    await runTests({
      vscodeExecutablePath: executable,
      extensionDevelopmentPath: worktree,
      extensionTestsPath: __filename,
      extensionTestsEnv: {
        PROBE_PLAYWRIGHT: path.join(nodeModules, "playwright-core"), PROBE_WORKSPACE: workspace,
        PROBE_CDP_PORT: String(port), PROBE_RESULT: resultFile,
      },
      launchArgs: [workspace, "--user-data-dir", directories.userDataDirectory, "--extensions-dir", directories.extensionsDirectory,
        `--remote-debugging-port=${port}`, "--remote-debugging-address=127.0.0.1", ...testProfileLaunchArgs()],
    });
  } finally {
    if (fs.existsSync(resultFile)) console.log(fs.readFileSync(resultFile, "utf8"));
    fs.rmSync(workspace, { recursive: true, force: true, maxRetries: 5 });
    directories.dispose();
  }
}

exports.run = run;
if (require.main === module) {
  main().catch((error) => {
    console.error(error);
    process.exitCode = 1;
  });
}
