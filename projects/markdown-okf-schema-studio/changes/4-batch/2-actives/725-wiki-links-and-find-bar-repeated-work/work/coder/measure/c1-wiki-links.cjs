"use strict";
// CR-725 C1: in a real VS Code window, the time from the return of the focus to the preview to the last
// answer for 20 wiki links, in a generated workspace of about 10,000 files.
// Run: node c1-wiki-links.cjs <worktree> <Code.exe> [runs]   (after `npm run compile` and `npm run bundle`).
// The same file is the launcher and, in the extension host, the test suite (`run`).
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");

const FOLDERS = 100;
const PER_FOLDER = 100;
/** 20 names, one link each: 14 notes that exist, spread over the folders, and 6 that do not. */
const LINKS = [
  ...Array.from({ length: 14 }, (_, index) => `Note-${index * 7}-${(index * 2) % 60}`),
  ...Array.from({ length: 6 }, (_, index) => `Missing-${index}`),
];

const median = (values) => {
  const sorted = [...values].sort((a, b) => a - b);
  const half = Math.floor(sorted.length / 2);
  return sorted.length % 2 ? sorted[half] : (sorted[half - 1] + sorted[half]) / 2;
};

function generate(root) {
  let count = 0;
  for (let folder = 0; folder < FOLDERS; folder += 1) {
    const directory = path.join(root, `area-${Math.floor(folder / 10)}`, `folder-${folder}`);
    fs.mkdirSync(directory, { recursive: true });
    for (let file = 0; file < PER_FOLDER; file += 1) {
      // 60 Markdown notes and 40 other files in each folder.
      const name = file < 60 ? `Note-${folder}-${file}.md` : `data-${folder}-${file}.${["ts", "json", "txt", "yaml"][file % 4]}`;
      fs.writeFileSync(path.join(directory, name), `# ${name}\n`);
      count += 1;
    }
  }
  fs.writeFileSync(path.join(root, "doc.md"), `# Links\n\n${LINKS.map((name) => `[[${name}]]`).join(" ")}\n`);
  return count + 1;
}

/** The test suite, in the extension host. */
async function run() {
  const vscode = require("vscode");
  const { chromium } = require(path.join(process.env.CR725_WORKTREE, "node_modules", "playwright-core"));
  const workspace = process.env.CR725_WORKSPACE;
  const runs = Number(process.env.CR725_RUNS);
  const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

  const document = await vscode.workspace.openTextDocument(path.join(workspace, "doc.md"));
  await vscode.window.showTextDocument(document);
  await vscode.commands.executeCommand("markdown-okf-schema-studio.openPreview");

  const browser = await chromium.connectOverCDP(`http://127.0.0.1:${process.env.CR725_CDP_PORT}`);
  let frame;
  for (let attempt = 0; attempt < 400 && !frame; attempt += 1) {
    for (const page of browser.contexts().flatMap((context) => context.pages())) {
      for (const candidate of page.frames()) {
        try {
          if (await candidate.locator("#sphinx-myst-preview-content").count() > 0) frame = candidate;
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
    return links.length === 20 && links.every((link) => link.hasAttribute("data-sphinx-preview-link-state"));
  }, undefined, { timeout: 60_000 });
  await sleep(5000);

  const samples = [];
  let states;
  for (let index = 0; index < runs; index += 1) {
    const sample = await frame.evaluate(() => new Promise((resolve, reject) => {
      const wanted = new Set([...window.document.querySelectorAll("a[data-sphinx-preview-navigation]")]
        .map((link) => link.getAttribute("data-sphinx-preview-navigation")));
      const total = wanted.size;
      const kinds = {};
      let start = 0;
      const listener = (event) => {
        if (event.data?.type !== "previewLinkTargets") return;
        for (const target of event.data.targets) {
          if (wanted.delete(target.request)) kinds[target.kind] = (kinds[target.kind] ?? 0) + 1;
        }
        if (wanted.size > 0) return;
        window.removeEventListener("message", listener);
        resolve({ ms: performance.now() - start, total, kinds });
      };
      window.addEventListener("message", listener);
      setTimeout(() => reject(new Error(`no answer for ${wanted.size} links`)), 60_000);
      start = performance.now();
      // The event the preview gets when the reader comes back to it: the links forget their target.
      window.dispatchEvent(new Event("focus"));
    }));
    samples.push(Number(sample.ms.toFixed(1)));
    states = { total: sample.total, kinds: sample.kinds };
    await sleep(1500);
  }
  const result = { runs, median: median(samples), min: Math.min(...samples), max: Math.max(...samples), samples, links: states };
  fs.writeFileSync(process.env.CR725_RESULT, JSON.stringify(result, null, 2));
  await browser.close();
}

/** The launcher. */
async function main() {
  const worktree = path.resolve(process.argv[2]);
  const executable = path.resolve(process.argv[3]);
  const runs = Number(process.argv[4] ?? 7);
  const shared = (name) => require(path.join(worktree, "out", "test", "shared", name));
  const { runTests } = require(path.join(worktree, "node_modules", "@vscode", "test-electron"));
  const { testProfileLaunchArgs, writeTestProfileSettings } = shared("testProfile.js");
  const { createRunDirectories, freePort, newInstanceId } = shared("runIsolation.js");

  const workspace = fs.mkdtempSync(path.join(os.tmpdir(), "cr725-ws-"));
  const directories = createRunDirectories(newInstanceId());
  const resultFile = path.join(directories.userDataDirectory, "cr725-result.json");
  try {
    console.log("files", generate(workspace));
    writeTestProfileSettings(directories.userDataDirectory);
    const port = await freePort();
    await runTests({
      vscodeExecutablePath: executable,
      extensionDevelopmentPath: worktree,
      extensionTestsPath: __filename,
      extensionTestsEnv: {
        CR725_WORKTREE: worktree, CR725_WORKSPACE: workspace, CR725_RUNS: String(runs),
        CR725_CDP_PORT: String(port), CR725_RESULT: resultFile,
      },
      launchArgs: [workspace, "--user-data-dir", directories.userDataDirectory, "--extensions-dir", directories.extensionsDirectory,
        `--remote-debugging-port=${port}`, "--remote-debugging-address=127.0.0.1", ...testProfileLaunchArgs()],
    });
    console.log("result", fs.readFileSync(resultFile, "utf8"));
  } finally {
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
