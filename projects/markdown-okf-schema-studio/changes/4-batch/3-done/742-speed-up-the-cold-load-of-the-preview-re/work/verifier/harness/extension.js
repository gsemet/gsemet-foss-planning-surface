// Times one cold "first preview": records the opening request and the render worker's ready message.
const vscode = require("vscode");
const fs = require("node:fs");
const path = require("node:path");
const threads = require("node:worker_threads");

exports.activate = () => {
  const out = process.env.COLD_OUT;
  if (!out) return;
  const events = { harnessActive: Date.now(), workers: [], readies: [] };
  const save = () => fs.writeFileSync(path.join(out, "host.json"), JSON.stringify(events));
  const Original = threads.Worker;
  threads.Worker = class extends Original {
    constructor(script, options) {
      super(script, options);
      if (!String(script).endsWith("renderWorker.js")) return;
      events.workers.push(Date.now());
      super.on("message", (m) => { if (m && m.type === "ready") { events.readies.push(Date.now()); save(); } });
    }
  };
  const wait = (ms) => new Promise((r) => setTimeout(r, ms));
  (async () => {
    const uri = vscode.Uri.joinPath(vscode.workspace.workspaceFolders[0].uri, "CONTRIBUTING.md");
    const side = process.env.COLD_CASE === "side";
    // "early": ask as soon as an extension can; "settled": ten seconds after the window started.
    const settled = process.env.COLD_WHEN === "settled";
    if (settled) await wait(3000);
    if (side) await vscode.window.showTextDocument(uri);
    if (settled) await wait(7000);
    events.workersBeforeRequest = events.workers.length;
    events.request = Date.now();
    if (side) await vscode.commands.executeCommand("markdown-okf-schema-studio.openPreview");
    else await vscode.commands.executeCommand("vscode.openWith", uri, "markdown-okf-schema-studio.editor");
    events.commandDone = Date.now();
    save();
    for (let i = 0; i < 600 && !fs.existsSync(path.join(out, "quit")); i++) await wait(200);
    await vscode.commands.executeCommand("workbench.action.quit");
  })().catch((e) => { events.error = String((e && e.stack) || e); save(); });
};
