// Q20 probe of CR-575: can the extension tell a split of a Studio tab from "Open to the Side" /
// "Open With" beside? Runs a real VS Code window (fresh profile, *.md associated with Studio),
// drives it by real input over CDP (title-bar button, Explorer row, Quick Open) and by commands,
// and records for each opening, in order and with timestamps: every onDidChangeTabGroups /
// onDidChangeTabs event, the active group and text editor before and after, the focused workbench
// part, and what resolveCustomTextEditor receives (a temporary line in the extension appends it to
// STUDIO_Q20_LOG). Usage: node q20-probe.cjs <extension-root> <report-json> [vscode-executable]
const assert = require("node:assert/strict");
const fs = require("node:fs");
const net = require("node:net");
const os = require("node:os");
const path = require("node:path");

const viewType = "markdown-okf-schema-studio.editor";

function freePort() {
  return new Promise((resolve, reject) => {
    const server = net.createServer();
    server.once("error", reject);
    server.listen(0, "127.0.0.1", () => {
      const { port } = server.address();
      server.close(() => resolve(port));
    });
  });
}

exports.run = async function run() {
  const vscode = require("vscode");
  const { chromium } = require(path.join(process.env.STUDIO_Q20_ROOT, "node_modules/playwright-core"));
  const root = process.env.STUDIO_Q20_WORKSPACE;
  const logFile = process.env.STUDIO_Q20_LOG;
  const report = { vscodeVersion: vscode.version, platform: process.platform, cases: [], error: null };
  const uri = (name) => vscode.Uri.file(path.join(root, name));
  const source = uri("source.md");
  const other = uri("other.md");
  const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

  function tabInfo(tab, group) {
    const input = tab.input;
    return {
      kind: input instanceof vscode.TabInputCustom ? "studio:" + input.viewType
        : input instanceof vscode.TabInputText ? "text" : "other",
      file: input && input.uri ? path.basename(input.uri.fsPath) : null,
      active: tab.isActive, preview: tab.isPreview, pinned: tab.isPinned, dirty: tab.isDirty,
      column: group ? group.viewColumn : tab.group.viewColumn,
    };
  }
  const snapshot = () => ({
    activeGroup: vscode.window.tabGroups.activeTabGroup.viewColumn,
    activeTextEditor: vscode.window.activeTextEditor
      ? path.basename(vscode.window.activeTextEditor.document.uri.fsPath) : null,
    windowFocused: vscode.window.state.focused,
    groups: vscode.window.tabGroups.all.map((group) => ({
      column: group.viewColumn, isActive: group.isActive,
      tabs: group.tabs.map((tab) => tabInfo(tab, group)),
    })),
  });

  let events = [];
  const record = (event) => events.push({ t: Date.now(), ...event });
  const disposables = [
    vscode.window.tabGroups.onDidChangeTabGroups((event) => record({
      ev: "tabGroups",
      opened: event.opened.map((group) => group.viewColumn),
      closed: event.closed.map((group) => group.viewColumn),
      changed: event.changed.map((group) => group.viewColumn),
      activeGroup: vscode.window.tabGroups.activeTabGroup.viewColumn,
    })),
    vscode.window.tabGroups.onDidChangeTabs((event) => record({
      ev: "tabs",
      opened: event.opened.map((tab) => tabInfo(tab)),
      closed: event.closed.map((tab) => tabInfo(tab)),
      changed: event.changed.map((tab) => tabInfo(tab)),
    })),
    vscode.window.onDidChangeActiveTextEditor((editor) => record({
      ev: "activeTextEditor", file: editor ? path.basename(editor.document.uri.fsPath) : null,
    })),
    vscode.window.onDidChangeWindowState((state) => record({ ev: "windowState", focused: state.focused })),
  ];

  const browser = await chromium.connectOverCDP("http://127.0.0.1:" + process.env.STUDIO_Q20_CDP);
  const page = browser.contexts()[0].pages().find((candidate) => candidate.url().includes("workbench"));
  assert.ok(page, "the workbench page is attached");

  /** The workbench part that holds the keyboard focus (what a `when` context such as filesExplorerFocus follows). */
  const focusedPart = () => page.evaluate(() => {
    const chain = [];
    let node = document.activeElement;
    while (node && node !== document.body) {
      if (node.id && /^workbench\./u.test(node.id)) chain.push(node.id);
      if (node.classList && node.classList.contains("quick-input-widget")) chain.push("quick-input-widget");
      if (node.classList && node.classList.contains("explorer-folders-view")) chain.push("explorer-folders-view");
      node = node.parentElement;
    }
    const active = document.activeElement;
    return { tag: active ? active.tagName : null, parts: chain, className: active ? String(active.className).slice(0, 80) : null };
  });

  const readLog = () => {
    if (!fs.existsSync(logFile)) return [];
    return fs.readFileSync(logFile, "utf8").split("\n").filter(Boolean).map((line) => JSON.parse(line));
  };

  async function reset(label) {
    await vscode.commands.executeCommand("workbench.action.closeAllEditors");
    await vscode.commands.executeCommand("workbench.action.editorLayoutSingle");
    await vscode.commands.executeCommand("workbench.action.closeAllEditors");
    await sleep(600);
    await vscode.commands.executeCommand("vscode.openWith", source, viewType, {
      viewColumn: vscode.ViewColumn.One, preview: false,
    });
    const deadline = Date.now() + 20000;
    while (Date.now() < deadline) {
      const log = readLog();
      const group = vscode.window.tabGroups.all;
      if (group.length === 1 && group[0].activeTab && group[0].activeTab.input instanceof vscode.TabInputCustom
        && log.some((entry) => entry.file === "source.md")) break;
      await sleep(50);
    }
    await sleep(1500);
    assert.equal(vscode.window.tabGroups.all.length, 1, label + ": one group before the action");
  }

  async function runCase(name, description, setup, action) {
    await reset(name);
    if (setup) await setup();
    await sleep(300);
    const logBefore = readLog().length;
    events = [];
    const entry = {
      name, description, before: snapshot(), focusedBefore: await focusedPart(), startedAt: Date.now(),
    };
    try {
      await action();
    } catch (error) {
      entry.actionError = String(error && error.stack ? error.stack : error);
    }
    await sleep(2500);
    entry.after = snapshot();
    entry.focusedAfter = await focusedPart();
    entry.events = events.map((event) => ({ ...event, dt: event.t - entry.startedAt }));
    entry.resolves = readLog().slice(logBefore).map((item) => ({ ...item, dt: item.t - entry.startedAt }));
    report.cases.push(entry);
    console.log("Q20_CASE " + name + " groups=" + entry.after.groups.length
      + " tabs=" + JSON.stringify(entry.after.groups.map((group) => group.tabs.map((tab) => tab.kind + ":" + tab.file))));
  }

  const explorerRow = (file) => page.locator(".explorer-folders-view .monaco-list-row").filter({ hasText: file }).first();
  const showExplorer = async () => {
    await vscode.commands.executeCommand("workbench.view.explorer");
    await sleep(700);
    await explorerRow("source.md").waitFor({ state: "visible", timeout: 15000 });
  };
  const splitButton = () => page.locator(".editor-actions .codicon-split-horizontal").first();

  try {
    const extension = vscode.extensions.getExtension("GaetanSemet.markdown-okf-schema-studio");
    assert.ok(extension, "Studio is registered");
    await extension.activate();

    // Splits.
    await runCase("split-title-bar-button", "Title-bar Split Editor button, real mouse click", null, async () => {
      const button = splitButton();
      await button.waitFor({ state: "visible", timeout: 15000 });
      await button.click();
    });
    await runCase("split-command-splitEditor", "workbench.action.splitEditor (the button's command)", null,
      () => vscode.commands.executeCommand("workbench.action.splitEditor"));
    await runCase("split-keybinding-ctrl-backslash", "Ctrl+\\ real keyboard, focus in the Studio tab",
      null, async () => { await page.keyboard.press("Control+Backslash"); });
    await runCase("split-command-splitEditorRight", "workbench.action.splitEditorRight", null,
      () => vscode.commands.executeCommand("workbench.action.splitEditorRight"));
    await runCase("split-command-splitEditorDown", "workbench.action.splitEditorDown", null,
      () => vscode.commands.executeCommand("workbench.action.splitEditorDown"));
    await runCase("split-command-splitEditorLeft", "workbench.action.splitEditorLeft", null,
      () => vscode.commands.executeCommand("workbench.action.splitEditorLeft"));
    await runCase("split-command-splitEditorUp", "workbench.action.splitEditorUp", null,
      () => vscode.commands.executeCommand("workbench.action.splitEditorUp"));

    // Q20 openings.
    await runCase("openToSide-explorer-ctrl-enter", "Explorer: row of the Studio tab's file focused, Ctrl+Enter (real input)",
      showExplorer, async () => {
        await explorerRow("source.md").click();
        await sleep(600);
        await page.keyboard.press("Control+Enter");
      });
    await runCase("openToSide-explorer-context-menu", "Explorer: right click on the row, menu entry Open to the Side (real input)",
      showExplorer, async () => {
        await explorerRow("source.md").click({ button: "right" });
        await sleep(600);
        const entryLabel = page.locator(".monaco-menu .action-label").filter({ hasText: /Open to the Side/u }).first();
        await entryLabel.waitFor({ state: "visible", timeout: 10000 });
        await entryLabel.click();
      });
    await runCase("openToSide-explorer-command-with-uri", "explorer.openToSide command with the file uri", null,
      () => vscode.commands.executeCommand("explorer.openToSide", source));
    await runCase("openToSide-quick-open", "Quick Open: Ctrl+P, file name, Ctrl+Enter (real input)", null, async () => {
      await page.keyboard.press("Control+P");
      await sleep(700);
      await page.keyboard.type("source.md");
      await sleep(900);
      await page.keyboard.press("Control+Enter");
    });
    await runCase("openWith-beside-kept", "vscode.openWith Studio, ViewColumn.Beside, preview:false", null,
      () => vscode.commands.executeCommand("vscode.openWith", source, viewType, { viewColumn: vscode.ViewColumn.Beside, preview: false }));
    await runCase("openWith-beside-preview", "vscode.openWith Studio, ViewColumn.Beside, preview:true", null,
      () => vscode.commands.executeCommand("vscode.openWith", source, viewType, { viewColumn: vscode.ViewColumn.Beside, preview: true }));
    await runCase("open-beside-default-editor", "vscode.open of the file, ViewColumn.Beside (default editor = Studio)", null,
      () => vscode.commands.executeCommand("vscode.open", source, { viewColumn: vscode.ViewColumn.Beside, preview: false }));
    await runCase("openWith-beside-other-file", "control: vscode.openWith beside on ANOTHER file", null,
      () => vscode.commands.executeCommand("vscode.openWith", other, viewType, { viewColumn: vscode.ViewColumn.Beside, preview: false }));
    await runCase("openToSide-explorer-other-file", "control: Explorer Ctrl+Enter on ANOTHER file", showExplorer, async () => {
      await explorerRow("other.md").click();
      await sleep(600);
      await page.keyboard.press("Control+Enter");
    });
  } catch (error) {
    report.error = String(error && error.stack ? error.stack : error);
    throw error;
  } finally {
    disposables.forEach((item) => item.dispose());
    fs.writeFileSync(process.env.STUDIO_Q20_REPORT, JSON.stringify(report, null, 2) + "\n", "utf8");
    try { await browser.close(); } catch { /* the window owns the connection */ }
  }
};

async function launch() {
  const extensionRoot = path.resolve(process.argv[2] ?? "");
  const reportPath = path.resolve(process.argv[3] ?? "");
  const executable = process.argv[4];
  assert.ok(process.argv[2] && process.argv[3], "Usage: node q20-probe.cjs <extension-root> <report-json> [vscode-exe]");
  const { runTests } = require(path.join(extensionRoot, "node_modules/@vscode/test-electron"));
  const { writeTestProfileSettings, testProfileLaunchArgs } = require(path.join(extensionRoot, "out/test/shared/testProfile"));
  const temporary = fs.mkdtempSync(path.join(os.tmpdir(), "q20-"));
  const workspace = path.join(temporary, "ws");
  const profile = path.join(temporary, "profile");
  const extensions = path.join(temporary, "extensions");
  fs.mkdirSync(workspace);
  fs.mkdirSync(extensions);
  writeTestProfileSettings(profile);
  const settings = path.join(profile, "User/settings.json");
  fs.writeFileSync(settings, JSON.stringify({
    ...JSON.parse(fs.readFileSync(settings, "utf8")),
    "workbench.editorAssociations": { "*.md": viewType },
  }, null, 2));
  for (const [file, title] of [["source.md", "Source"], ["other.md", "Other"], ["third.md", "Third"]]) {
    fs.writeFileSync(path.join(workspace, file), `# ${title}\n\nSynthetic Q20 probe.\n`);
  }
  const port = await freePort();
  const logFile = path.join(temporary, "resolve.jsonl");
  try {
    await runTests({
      ...(executable ? { vscodeExecutablePath: executable } : {}),
      extensionDevelopmentPath: extensionRoot,
      extensionTestsPath: __filename,
      extensionTestsEnv: {
        STUDIO_Q20_ROOT: extensionRoot, STUDIO_Q20_WORKSPACE: workspace, STUDIO_Q20_REPORT: reportPath,
        STUDIO_Q20_CDP: String(port), STUDIO_Q20_LOG: logFile,
      },
      launchArgs: [workspace, "--user-data-dir", profile, "--extensions-dir", extensions,
        "--disable-workspace-trust", `--remote-debugging-port=${port}`, "--remote-debugging-address=127.0.0.1",
        ...testProfileLaunchArgs()],
    });
  } finally {
    fs.rmSync(temporary, { recursive: true, force: true });
  }
}

if (require.main === module) {
  launch().catch((error) => {
    console.error(error);
    process.exitCode = 1;
  });
}
