// Runs inside the extension host of the window probe-vscode-launch.cjs starts (C1, C2, C8, C10-C13,
// C24 by the setting). The settings are really written, the page is read over CDP.
const vscode = require("vscode");
const fs = require("node:fs");
const path = require("node:path");

const { chromium } = require(path.join(process.env.VF_ROOT, "node_modules/playwright-core"));
const LOG = process.env.VF_LOG;
const EVIDENCE = path.join(process.env.VF_DIR, "evidence");
const TEXTBOX = "textarea[aria-label='Raw Markdown block']";
const SECTION = "markdownOkfSchemaStudio.preview";
const pause = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
const report = (label, value) => fs.appendFileSync(LOG, `${label.padEnd(64)} ${typeof value === "string" ? value : JSON.stringify(value)}\n`);

let workbench;
// The bundle the window loaded: the very module instance in the cache of the extension host.
const api = () => {
  const keys = Object.keys(require.cache).filter((key) => /batch-16-CR-720[\\/]out[\\/]bundle[\\/]extension\.js$/i.test(key));
  if (keys.length !== 1) throw new Error(`${keys.length} loaded extension bundles`);
  return require.cache[keys[0]].exports;
};
const counters = () => {
  const now = api().getActivePreviewForTests();
  if (!now) throw new Error("no active preview in the extension");
  return { renderRequest: now.requestId, shownRequest: now.shownRequestId, stages: now.renderedStages };
};

async function frame(timeout = 30000) {
  const end = Date.now() + timeout;
  while (Date.now() < end) {
    for (const candidate of workbench.frames()) {
      if (!candidate.url().startsWith("vscode-webview://")) continue;
      try { if (await candidate.locator("#sphinx-myst-preview-content").count() === 1) return candidate; } catch { /* replaced */ }
    }
    await pause(200);
  }
  throw new Error("no preview frame");
}
const chips = async () => (await frame()).evaluate(() => [...document.querySelectorAll("#sphinx-myst-preview-content .okf-comment .okf-chip")]
  .filter((chip) => chip.getClientRects().length > 0).map((chip) => chip.title));
async function until(label, test, timeout = 20000) {
  const end = Date.now() + timeout;
  while (Date.now() < end) {
    try { if (await test()) { await pause(700); return true; } } catch { /* the frame is replaced */ }
    await pause(200);
  }
  report(`!! not reached: ${label}`, await chips().catch((error) => error.message));
  return false;
}
const chipCount = (count) => until(`${count} chips`, async () => (await chips()).length === count);
const set = async (key, value) => vscode.workspace.getConfiguration(SECTION).update(key, value, vscode.ConfigurationTarget.Global);
const shot = (name) => workbench.screenshot({ path: path.join(EVIDENCE, name) });

async function open(file) {
  await vscode.commands.executeCommand("workbench.action.closeAllEditors");
  await pause(800);
  const document = await vscode.workspace.openTextDocument(path.join(vscode.workspace.workspaceFolders[0].uri.fsPath, file));
  await vscode.window.showTextDocument(document, { viewColumn: vscode.ViewColumn.One });
  await vscode.commands.executeCommand("markdown-okf-schema-studio.openPreview");
  await until(`the preview of ${file}`, async () => (await (await frame(1000)).locator("h1").count()) === 1, 60000);
  return document;
}

/** The user edits settings.json in an editor and saves it: that file stays the active editor. */
async function editSettingsJson(change) {
  await vscode.commands.executeCommand("workbench.action.focusFirstEditorGroup");
  await vscode.commands.executeCommand("workbench.action.openSettingsJson");
  await until("settings.json as active editor", async () => /settings\.json$/.test(vscode.window.activeTextEditor?.document.fileName ?? ""));
  const document = vscode.window.activeTextEditor.document;
  const settings = JSON.parse(document.getText());
  change(settings);
  const edit = new vscode.WorkspaceEdit();
  edit.replace(document.uri, new vscode.Range(0, 0, document.lineCount, 0), JSON.stringify(settings, null, 2));
  await vscode.workspace.applyEdit(edit);
  await document.save();
  return path.basename(vscode.window.activeTextEditor.document.fileName);
}

async function editMode() {
  const page = await frame();
  if (await page.locator("[data-sphinx-preview-edit-toggle][data-edit-mode='on']").count() === 0) {
    await page.locator("[data-sphinx-preview-edit-toggle]").click();
  }
  await until("edit mode", async () => (await (await frame()).locator("[data-sphinx-preview-edit-toggle][data-edit-mode='on']").count()) === 1);
}
async function openEditor(text, typed) {
  const page = await frame();
  await page.locator("p", { hasText: text }).first().click();
  await page.locator(TEXTBOX).waitFor({ timeout: 15000 });
  await page.locator(TEXTBOX).click();
  if (typed !== undefined) {
    await page.locator(TEXTBOX).selectText();
    await workbench.keyboard.type(typed);
  }
}
const editorState = async () => {
  const page = await frame();
  const boxes = await page.locator(TEXTBOX).count();
  return { boxes, text: boxes ? await page.locator(TEXTBOX).inputValue() : "-", chips: (await chips()).length };
};
const closeEditor = async (key) => {
  const page = await frame();
  await page.locator(TEXTBOX).click();
  await workbench.keyboard.press(key);
  await until("the editor closed", async () => (await (await frame()).locator(TEXTBOX).count()) === 0);
};

async function steps() {
  report("VS Code", vscode.version);
  const browser = await chromium.connectOverCDP(`http://127.0.0.1:${process.env.STUDIO_CDP_PORT}`);
  workbench = browser.contexts()[0].pages().find((page) => page.url().includes("workbench"));
  await vscode.extensions.getExtension("GaetanSemet.markdown-okf-schema-studio").activate();

  report("== C1 setting not set", "");
  let document = await open("notes.md");
  await chipCount(6);
  report("setting value (default)", vscode.workspace.getConfiguration(SECTION).get("hiddenComments"));
  report("chips", await chips());
  await shot("vscode-1-not-set.png");

  report("== C2, C10 list set, the document is the active editor", "");
  await vscode.commands.executeCommand("workbench.action.focusFirstEditorGroup");
  await until("the document as active editor", async () => vscode.window.activeTextEditor?.document.fileName.endsWith("notes.md"));
  report("active editor", path.basename(vscode.window.activeTextEditor.document.fileName));
  await set("hiddenComments", ["markspec:"]);
  await chipCount(2);
  report("chips", await chips());
  report("'markspec' in the preview's visible text", await (await frame()).evaluate(() => /markspec/i.test(document.getElementById("sphinx-myst-preview-content").innerText)));
  report("document dirty, file unchanged", [document.isDirty, fs.readFileSync(document.uri.fsPath, "utf8") === document.getText()]);
  await shot("vscode-2-markspec.png");

  report("== C11 same normalized list, showComments", "");
  await pause(1500);
  let before = counters();
  await set("hiddenComments", [" markspec: ", ""]);
  await pause(2500);
  report("same list once normalized: counters before / after", [before, counters()]);
  await set("showComments", false);
  await pause(2500);
  report("showComments off: visible chips, counters", [(await chips()).length, counters()]);
  await set("showComments", true);
  await pause(2500);
  report("showComments on: visible chips, counters", [(await chips()).length, counters()]);
  await set("maxContentWidth", 900);
  await pause(2500);
  report("another preview setting: counters", counters());
  await set("maxContentWidth", undefined);

  report("== C10 settings.json as the active editor", "");
  report("active editor at the change", await editSettingsJson((s) => { s[`${SECTION}.hiddenComments`] = []; }));
  await chipCount(6);
  report("list [] : chips", (await chips()).length);
  report("active editor at the change", await editSettingsJson((s) => { s[`${SECTION}.hiddenComments`] = ["markspec:"]; }));
  await chipCount(2);
  report("list markspec: : chips", await chips());
  await shot("vscode-3-settings-json-active.png");

  report("== C8 wrong type", "");
  for (const value of ["markspec:", [1, ""], { a: 1 }]) {
    await set("hiddenComments", ["markspec:"]);
    await chipCount(2);
    await editSettingsJson((s) => { s[`${SECTION}.hiddenComments`] = value; });
    await chipCount(6);
    report(`hiddenComments = ${JSON.stringify(value)}: chips`, (await chips()).length);
  }

  report("== C10 hidden preview", "");
  await set("hiddenComments", []);
  document = await open("notes.md");
  await chipCount(6);
  const other = await vscode.workspace.openTextDocument(path.join(vscode.workspace.workspaceFolders[0].uri.fsPath, "other.txt"));
  await vscode.window.showTextDocument(other, { viewColumn: vscode.ViewColumn.Two });
  await pause(1500);
  before = counters();
  await set("hiddenComments", ["markspec:"]);
  await pause(3000);
  report("preview hidden behind other.txt: counters before / after", [before, counters()]);
  await vscode.commands.executeCommand("workbench.action.previousEditorInGroup");
  await chipCount(2);
  report("preview shown again: chips, counters", [(await chips()).length, counters()]);

  report("== C24 block editor open, change by the setting", "");
  await editMode();
  await openEditor("A paragraph between", "Typed and kept.");
  before = counters();
  await set("hiddenComments", []);
  await pause(3000);
  report("after the change: editor, text, chips", await editorState());
  report("counters before / after", [before, counters()]);
  await shot("vscode-4-editor-open.png");
  await closeEditor("Control+Enter");
  await chipCount(6);
  report("closed with a change: chips", (await chips()).length);
  await openEditor("Typed and kept.");
  await set("hiddenComments", ["markspec:"]);
  await pause(3000);
  report("unchanged editor, after the change: editor, text, chips", await editorState());
  await closeEditor("Escape");
  await chipCount(2);
  report("closed without a change: chips", (await chips()).length);

  report("== C13 the file after the edit", "");
  await pause(1000);
  await document.save();
  const original = [
    "# Comments of a tool", "", "<!-- markspec:begin table -->", "", "A paragraph between the markers.", "",
    "<!-- markspec:end -->", "", "<!-- markspec:end-list -->", "", "<!-- a note for the reviewer -->", "",
    "<!-- TODO: cite the source -->", "", "The last paragraph <!-- markspec:inline --> ends here.", "",
  ].join("\r\n");
  const edited = original.replace("A paragraph between the markers.", "Typed and kept.");
  report("saved file = original with only the edited block (CRLF)", fs.readFileSync(document.uri.fsPath, "utf8") === edited);
  await openEditor("The last paragraph", "The last paragraph <!-- markspec:inline --> really ends here.");
  await closeEditor("Control+Enter");
  await pause(1500);
  await document.save();
  const twice = edited.replace("ends here.", "really ends here.");
  report("block that holds a hidden marker: only the typed words differ", fs.readFileSync(document.uri.fsPath, "utf8") === twice);
  report("chips", (await chips()).length);

  report("== C12 side-by-side comparison with the last commit", "");
  let page = await frame();
  if (await page.locator("[data-sphinx-preview-toolbar-collapse][aria-expanded='false']").count()) {
    await page.locator("[data-sphinx-preview-toolbar-collapse]").click();
    await pause(600);
  }
  await set("hiddenComments", ["markspec:"]);
  await pause(1500);
  page = await frame();
  if (await page.locator("[data-sphinx-preview-edit-toggle][data-edit-mode='on']").count()) {
    await page.locator("[data-sphinx-preview-edit-toggle]").click();
    await pause(1500);
  }
  page = await frame();
  await page.locator("[data-sphinx-preview-sbs-toggle]").first().click();
  await pause(5000);
  const comparison = async () => (await frame()).evaluate(() => {
    const text = document.body.innerText;
    return {
      committedTextShown: text.includes("A paragraph between the markers."),
      currentTextShown: text.includes("Typed and kept."),
      visibleChips: [...document.querySelectorAll(".okf-comment .okf-chip")].filter((chip) => chip.getClientRects().length > 0).map((chip) => chip.title),
      markspecInVisibleText: /markspec/i.test(text),
    };
  });
  report("list markspec:, side by side", await comparison());
  await shot("vscode-5-comparison.png");
  await set("hiddenComments", []);
  await pause(5000);
  report("list [] while side by side", await comparison());
  await set("hiddenComments", ["markspec:"]);
  await pause(5000);
  report("list markspec: again", await comparison());
  await (await frame()).locator("[data-sphinx-preview-sbs-toggle]").first().click().catch((error) => report("leave side by side", error.message.split("\n")[0]));
  await pause(1500);

  report("== C12 a review comment beside a hidden marker, then beside a tool comment", "");
  const inserted = {};
  for (const file of ["notes.md", "tools.md"]) {
    document = await open(file);
    await pause(1500);
    const start = fs.readFileSync(document.uri.fsPath, "utf8");
    page = await frame();
    await page.locator("p", { hasText: "ends here" }).first().evaluate((paragraph) => {
      const walker = document.createTreeWalker(paragraph, NodeFilter.SHOW_TEXT);
      for (let node = walker.nextNode(); node; node = walker.nextNode()) {
        const at = node.textContent.indexOf("ends here");
        if (at < 0) continue;
        const range = document.createRange();
        range.setStart(node, at);
        range.setEnd(node, at + "ends here".length);
        getSelection().removeAllRanges();
        getSelection().addRange(range);
        return;
      }
      throw new Error("no text node");
    });
    await page.locator("[data-okf-comment-create]").first().click();
    await page.locator("[data-okf-comment-compose]").waitFor({ timeout: 15000 });
    await workbench.keyboard.type("Check this end.");
    await page.locator("[data-okf-comment-compose-save]").click();
    await pause(3000);
    await document.save();
    const now = fs.readFileSync(document.uri.fsPath, "utf8");
    const beforeLines = start.split("\r\n");
    const added = now.split("\r\n").filter((line) => !beforeLines.includes(line));
    inserted[file] = { changed: now !== start, added, lostLines: beforeLines.filter((line) => !now.split("\r\n").includes(line)) };
    report(`${file}: added lines`, added);
    report(`${file}: original lines that changed`, inserted[file].lostLines);
    report(`${file}: chips after the comment`, await chips());
    if (file === "notes.md") await shot("vscode-6-review-comment.png");
  }
  report("error notifications", await workbench.locator(".notification-list-item-message").allTextContents());
  await set("hiddenComments", undefined);
}

exports.run = async () => {
  try {
    await steps();
    report("done", "");
  } catch (error) {
    report("!! error", String(error.stack || error).split(process.env.VF_ROOT).join("<worktree>"));
    await workbench?.screenshot({ path: path.join(EVIDENCE, "vscode-error.png") }).catch(() => {});
  }
};
