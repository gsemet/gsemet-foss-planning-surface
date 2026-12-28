// Runs inside the window probe-vscode-launch.cjs starts, once on the base and once on the head (C17):
// the same document with the same user settings, the preview captured.
const vscode = require("vscode");
const fs = require("node:fs");
const path = require("node:path");

const { chromium } = require(path.join(process.env.VF_ROOT, "node_modules/playwright-core"));
const pause = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
const say = (text) => fs.appendFileSync(process.env.VF_LOG, `${text}\n`);
const DOC = [
  "# Release report", "", "<!-- markspec:begin table -->", "", "| Part | State |", "| --- | --- |", "| Parser | done |", "",
  "<!-- markspec:end -->", "", "The list of open points:", "", "- one point", "- another point", "",
  "<!-- markspec:end-list -->", "", "<!-- a note for the reviewer -->", "", "The last paragraph.", "",
].join("\r\n");

exports.run = async () => {
  let workbench;
  try {
    const shot = path.join(process.env.VF_DIR, "evidence", `${path.basename(process.env.VF_LOG, ".log")}.png`);
    const file = path.join(vscode.workspace.workspaceFolders[0].uri.fsPath, "report.md");
    fs.writeFileSync(file, DOC);
    const browser = await chromium.connectOverCDP(`http://127.0.0.1:${process.env.STUDIO_CDP_PORT}`);
    workbench = browser.contexts()[0].pages().find((page) => page.url().includes("workbench"));
    await vscode.window.showTextDocument(await vscode.workspace.openTextDocument(file), { viewColumn: vscode.ViewColumn.One });
    await vscode.commands.executeCommand("markdown-okf-schema-studio.openPreview");
    let frame;
    for (let turn = 0; turn < 150 && !frame; turn += 1) {
      for (const candidate of workbench.frames()) {
        if (!candidate.url().startsWith("vscode-webview://")) continue;
        try { if (await candidate.locator("#sphinx-myst-preview-content h1").count() === 1) frame = candidate; } catch { /* replaced */ }
      }
      await pause(200);
    }
    await pause(2500);
    say(`chips ${JSON.stringify(await frame.evaluate(() => [...document.querySelectorAll(".okf-comment .okf-chip")].map((chip) => chip.title)))}`);
    say(`file unchanged ${fs.readFileSync(file, "utf8") === DOC}`);
    await workbench.screenshot({ path: shot });
  } catch (error) {
    say(`!! ${String(error.stack || error).split(process.env.VF_ROOT).join("<worktree>")}`);
  }
};
