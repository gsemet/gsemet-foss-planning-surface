// C4: break one path in the compiled output (never in src/), run its walk alone, restore.
// usage: node c4.js <worktree>
const fs = require("fs");
const path = require("path");
const { spawnSync } = require("child_process");
const root = process.argv[2];
const H = "out/src/host-vscode/", S = "out/src/session/";
const breaks = [
  ["001 S1", H + "groupLock.js", 'await vscode.commands.executeCommand("workbench.action.lockEditorGroup");', ";"],
  ["001 S2", H + "activation.js", "createSession(panel, document, workspaceFolder, undefined, false)", "createSession(panel, document, workspaceFolder, undefined, true)"],
  ["002 S1", S + "hostEvents.js", "onActiveEditorChanged(editor) {", "onActiveEditorChanged(editor) { return;"],
  ["002 S2", H + "activation.js", "await manager.refreshActive(active ? host.documents.of(active) : undefined);", ""],
  ["003 S1", H + "activation.js", "manager.events.onDocumentChanged(event))", "void 0)"],
  ["003 S2", H + "activation.js", "manager.events.onSettingsChanged(event))", "void 0)"],
  ["004 S1", S + "features/pageLoadState.js", "PENDING_OVERLAY_DELAY_MS = 1_500", "PENDING_OVERLAY_DELAY_MS = 600_000"],
  ["004 S2", S + "dependencyWatch.js", 'manager.rendering.setMissingSource(session, "The active Markdown source was deleted.");', ";"],
  ["005 S1", H + "activation.js", "manager.events.onVisibleRangesChanged(host.editorOf(event.textEditor))", "void 0"],
  ["005 S2", "out/bundle/preview.js", /function H\(de\)\{h=\{top:de,/, "function H(de){return;h={top:de,"],
  ["006 S1", H + "activation.js", "deserializePreviewPanel(panel, state),", "Promise.resolve(),"],
  ["006 S1", H + "activation.js", "preview.scroll.restoredLine = restoredState.sourceLine;", "", "(the CR's fix removed)"],
  ["006 S2", S + "workspaceChoices.js", /this\.storage\?\.update\(/g, "((..._a) => undefined)("],
  ["006 S2", S + "workspaceChoices.js", "setViewPreference(key, value) {", "setViewPreference(key, value) { return;", "(host keeps nothing)"],
  ["008 S1", S + "previewManager.js", /this\.diagnostics\.clear\(/g, "((..._a) => undefined)("],
  ["008 S2", H + "activation.js", "manager.events.onFoldersChanged(event.added.map(info), event.removed.map(info));", ""],
  ["009 S1", H + "openInStudioAtLine.js", "editor.selection.active.line + 1", "editor.selection.active.line + 9"],
  ["009 S2", H + "studioAsText.js", "new vscode.Position(line === undefined ? 0 : line - 1, 0)", "new vscode.Position(0, 0)"],
  ["009 S3", H + "editorJumps.js", "emitter.fire({ uri: jumpUri", "void ({ uri: jumpUri"],
  ["009 S4", H + "activation.js", "(0, associationMigration_1.restoreEditorAssociation)(", "Promise.resolve("],
  ["010 S1", H + "sourceStudioPair.js", "(previous.viewColumn, created.viewColumn) ? previous : created", "(previous.viewColumn, created.viewColumn) ? created : previous"],
  ["010 S2", H + "sourceStudioPair.js", "anchorModeChanged(column, linked) {", "anchorModeChanged(column, linked) { return;"],
];
const only = process.argv[3];
for (const [walk, file, find, replace, note] of breaks) {
  if (only && walk !== only) continue;
  const target = path.join(root, file);
  const original = fs.readFileSync(target, "utf8");
  const broken = original.replace(find, replace);
  if (broken === original) { console.log(`${walk} | ${file} | BREAK NOT APPLIED`); continue; }
  try {
    fs.writeFileSync(target, broken);
    const run = spawnSync(process.execPath, ["--import", "./scripts/register-myst-patches.mjs", "--test", "--test-reporter=tap",
      "--test-name-pattern", `walk WORK-${walk}:`, "out/test/walks/workspace.test.js"],
    { cwd: root, encoding: "utf8", timeout: 240000, env: { ...process.env, STUDIO_REQUIRE_CHROMIUM: "1" } });
    const out = run.stdout + run.stderr;
    const count = (name) => (out.match(new RegExp(`^# ${name} (\\d+)`, "m")) || [])[1];
    const at = out.indexOf("error:");
    const message = at < 0 ? "" : out.slice(at, at + 260).replace(/\s+/g, " ");
    console.log(`${walk} | ${file.split("/").pop()} ${note || ""} | exit ${run.status} pass ${count("pass")} fail ${count("fail")} skipped ${count("skipped")} | ${message}`);
  } finally {
    fs.writeFileSync(target, original);
  }
}
