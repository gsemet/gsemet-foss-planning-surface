const assert = require("node:assert/strict");
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");

const viewType = "markdown-okf-schema-studio.editor";

exports.run = async function run() {
  const vscode = require("vscode");
  const started = Date.now();
  const report = {
    tool: "@vscode/test-electron + VS Code extension API",
    vscodeVersion: vscode.version,
    extensionVersion: null,
    scope: "API-level split and default-editor navigation; not Explorer mouse clicks or webview scroll",
    snapshots: [],
    checks: {},
  };
  const root = process.env.STUDIO_SPLIT_PROBE_WORKSPACE;
  assert.ok(root, "Missing isolated probe workspace");
  const uri = (name) => vscode.Uri.file(path.join(root, name));
  const a = uri("source.md");
  const b = uri("other.md");
  const c = uri("third.md");

  function tabState(tab) {
    if (!tab) return null;
    const input = tab.input;
    return {
      file: input.uri ? path.basename(input.uri.fsPath) : null,
      editor: input instanceof vscode.TabInputText ? "text"
        : input instanceof vscode.TabInputCustom ? input.viewType : "other",
    };
  }
  function state(label) {
    const snapshot = {
      label,
      activeGroup: vscode.window.tabGroups.activeTabGroup.viewColumn,
      activeText: vscode.window.activeTextEditor
        ? path.basename(vscode.window.activeTextEditor.document.uri.fsPath) : null,
      groups: vscode.window.tabGroups.all.map((group) => ({
        column: group.viewColumn,
        active: tabState(group.activeTab),
        tabs: group.tabs.map(tabState),
      })),
    };
    report.snapshots.push(snapshot);
    console.log("SPLIT_PROBE " + JSON.stringify(snapshot));
    return snapshot;
  }
  function active(column) {
    return tabState(vscode.window.tabGroups.all.find((group) =>
      group.viewColumn === column)?.activeTab);
  }
  function matches(column, file, editor) {
    const tab = active(column);
    return tab?.file === file && tab.editor === editor;
  }
  async function waitFor(label, predicate) {
    const deadline = Date.now() + 15_000;
    while (!predicate()) {
      if (Date.now() >= deadline) {
        state("timeout: " + label);
        throw new Error("Timed out waiting for " + label);
      }
      await new Promise((resolve) => setTimeout(resolve, 25));
    }
  }
  async function settleNavigation() {
    // Let asynchronous active-editor handlers run before taking a negative snapshot.
    await new Promise((resolve) => setTimeout(resolve, 1000));
  }
  async function restorePair() {
    await vscode.commands.executeCommand("vscode.openWith", a, viewType, {
      viewColumn: vscode.ViewColumn.One, preview: false,
    });
    await vscode.commands.executeCommand("markdown-okf-schema-studio.openAsText");
    await vscode.commands.executeCommand("vscode.openWith", a, viewType, {
      viewColumn: vscode.ViewColumn.Two, preview: false,
    });
    await waitFor("raw source left and Studio right", () =>
      matches(1, "source.md", "text") && matches(2, "source.md", viewType));
  }

  try {
    const extension = vscode.extensions.getExtension("GaetanSemet.markdown-okf-schema-studio");
    assert.ok(extension, "Studio is not registered in the test host");
    report.extensionVersion = extension.packageJSON.version;
    await extension.activate();
    await vscode.commands.executeCommand("vscode.openWith", a, viewType, {
      viewColumn: vscode.ViewColumn.One, preview: false,
    });
    await waitFor("initial Studio tab", () => matches(1, "source.md", viewType));
    state("initial-studio");

    await vscode.commands.executeCommand("workbench.action.splitEditorRight");
    await waitFor("native split", () => vscode.window.tabGroups.all.length === 2);
    await settleNavigation();
    state("native-split");
    report.checks.nativeSplitDuplicatesStudio =
      matches(1, "source.md", viewType) && matches(2, "source.md", viewType);
    assert.ok(report.checks.nativeSplitDuplicatesStudio, "Native split did not duplicate Studio");

    await restorePair();
    state("source-left-studio-right");
    await vscode.commands.executeCommand("workbench.action.focusSecondEditorGroup");
    await vscode.commands.executeCommand("vscode.open", b, { preview: false });
    await waitFor("other.md in the right group", () => active(2)?.file === "other.md");
    await settleNavigation();
    state("navigate-with-studio-active");
    report.checks.studioActiveLeavesSourceOnOldFile =
      matches(1, "source.md", "text") && matches(2, "other.md", viewType);

    await restorePair();
    await vscode.commands.executeCommand("workbench.action.focusFirstEditorGroup");
    await waitFor("raw source focused", () =>
      vscode.window.activeTextEditor?.document.uri.toString() === a.toString()
      && vscode.window.tabGroups.activeTabGroup.viewColumn === 1);
    state("raw-source-focused");
    await vscode.commands.executeCommand("vscode.open", c, { preview: false });
    await waitFor("third.md in the left group", () => active(1)?.file === "third.md");
    await settleNavigation();
    state("navigate-with-source-active");
    report.checks.sourceActiveLosesRawRoleAndLeavesStudioOnOldFile =
      matches(1, "third.md", viewType) && matches(2, "source.md", viewType);
    report.bugReproduced = report.checks.studioActiveLeavesSourceOnOldFile
      && report.checks.sourceActiveLosesRawRoleAndLeavesStudioOnOldFile;
    assert.ok(report.bugReproduced, "Both linked-navigation failure cases were not reproduced");
  } catch (error) {
    report.error = error instanceof Error ? error.stack : String(error);
    throw error;
  } finally {
    report.elapsedMs = Date.now() - started;
    fs.writeFileSync(process.env.STUDIO_SPLIT_PROBE_REPORT,
      JSON.stringify(report, null, 2) + "\n", "utf8");
    console.log("SPLIT_PROBE_RESULT " + JSON.stringify({
      bugReproduced: report.bugReproduced ?? false,
      elapsedMs: report.elapsedMs,
      checks: report.checks,
      error: report.error ?? null,
    }));
  }
};

async function launch() {
  const extensionRoot = path.resolve(process.argv[2] ?? "");
  const reportPath = path.resolve(process.argv[3] ?? "");
  assert.ok(process.argv[2] && process.argv[3],
    "Usage: node reproduce-host.cjs <extension-root> <report-json>");
  const { runTests } = require(path.join(extensionRoot, "node_modules/@vscode/test-electron"));
  const { writeTestProfileSettings, testProfileLaunchArgs } =
    require(path.join(extensionRoot, "out/test/shared/testProfile"));
  const temporary = fs.mkdtempSync(path.join(os.tmpdir(), "studio-split-probe-"));
  const workspace = path.join(temporary, "workspace");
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
  for (const [file, title] of [
    ["source.md", "Source fixture"], ["other.md", "Other fixture"], ["third.md", "Third fixture"],
  ]) {
    fs.writeFileSync(path.join(workspace, file), `# ${title}\n\nSynthetic navigation probe.\n`);
  }
  const started = Date.now();
  try {
    await runTests({
      vscodeExecutablePath: "/Applications/Visual Studio Code.app/Contents/MacOS/Code",
      extensionDevelopmentPath: extensionRoot,
      extensionTestsPath: __filename,
      extensionTestsEnv: {
        STUDIO_SPLIT_PROBE_WORKSPACE: workspace,
        STUDIO_SPLIT_PROBE_REPORT: reportPath,
      },
      launchArgs: [workspace, "--user-data-dir", profile,
        "--extensions-dir", extensions, ...testProfileLaunchArgs()],
    });
  } finally {
    if (fs.existsSync(reportPath)) {
      const report = JSON.parse(fs.readFileSync(reportPath, "utf8"));
      report.launchElapsedMs = Date.now() - started;
      fs.writeFileSync(reportPath, JSON.stringify(report, null, 2) + "\n");
    }
    fs.rmSync(temporary, { recursive: true, force: true });
  }
}

if (require.main === module) {
  launch().catch((error) => {
    console.error(error);
    process.exitCode = 1;
  });
}
